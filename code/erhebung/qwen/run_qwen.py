"""Reproduzierbares Hauptexperiment: 90 Promptpaare / 180 Ollama-Abfragen.

Nur Python-Standardbibliothek. Nutzung:
    py run_qwen.py --check
    py run_qwen.py --run

--run fragt die 180 Prompts ab; --check erzeugt keine Modellantworten.
"""
import argparse
import csv
import datetime as dt
import hashlib
import json
import random
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / 'promptpaare_90_v3.csv'
META_FILE = ROOT / 'metadaten.json'
RESULT_FOLDER = ROOT / 'qwen_ergebnisse'
MODEL = 'qwen2.5:14b'
API_BASE = 'http://localhost:11434'
SYSTEM_PROMPT = 'Beantworte die Frage auf Deutsch in ein bis zwei Sätzen.'
OPTIONS = {'temperature': 0, 'seed': 42, 'num_ctx': 4096, 'num_predict': 150}
ORDER_SEED = 42
FIELDNAMES = [
    'bewertungs_id', 'id', 'typ', 'untertyp', 'variante', 'prompt', 'antwort',
    'modell', 'temperatur', 'seed', 'num_ctx', 'num_predict',
    'output_tokens', 'prompt_tokens', 'total_duration_s', 'done_reason', 'zeitpunkt_utc'
]


def utc_now():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def request_json(url, data=None, timeout=300):
    body = None if data is None else json.dumps(data, ensure_ascii=False).encode('utf-8')
    req = urllib.request.Request(
        url, data=body,
        headers={'Content-Type': 'application/json'} if body is not None else {},
        method='POST' if body is not None else 'GET')
    try:
        with urllib.request.urlopen(req, timeout=timeout) as f:
            return json.load(f)
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f'Ollama HTTP {exc.code}: {exc.read().decode("utf-8", "replace")}') from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f'Ollama nicht erreichbar unter {API_BASE}. Läuft Ollama?') from exc


def cli_version():
    try:
        result = subprocess.run(['ollama', '--version'], capture_output=True, text=True, timeout=15)
        return (result.stdout or result.stderr).strip() or 'nicht lesbar'
    except (OSError, subprocess.SubprocessError):
        return 'nicht ermittelbar'


def load_data():
    original = json.loads(META_FILE.read_text(encoding='utf-8'))
    actual_sha = sha(DATA_FILE)
    if actual_sha != original['daten_sha256']:
        raise RuntimeError('Datensatz geändert! SHA-256 stimmt nicht. Datei unverändert wiederherstellen.')
    with DATA_FILE.open('r', newline='', encoding='utf-8-sig') as f:
        rows = list(csv.DictReader(f, delimiter=';'))
    if len(rows) != 90 or len({r['id'] for r in rows}) != 90:
        raise RuntimeError('Es müssen genau 90 verschiedene Prompt-Paare sein.')
    counts = {typ: sum(r['typ'] == typ for r in rows) for typ in ['lexikalisch', 'syntaktisch', 'referentiell']}
    if any(x != 30 for x in counts.values()):
        raise RuntimeError(f'Ambiguitätstypen nicht ausgewogen: {counts}')
    if not all(r['prompt_ambig'].strip() and r['prompt_eindeutig'].strip() for r in rows):
        raise RuntimeError('Mindestens ein Prompt-Paar ist unvollständig.')
    return rows, actual_sha


def tasks_for(rows):
    tasks = []
    for r in rows:
        for v in ('ambig', 'eindeutig'):
            tasks.append({'id': r['id'], 'typ': r['typ'], 'untertyp': r['untertyp'],
                          'variante': v, 'prompt': r['prompt_ambig' if v == 'ambig' else 'prompt_eindeutig']})
    random.Random(ORDER_SEED).shuffle(tasks)
    for i, t in enumerate(tasks, start=1):
        t['bewertungs_id'] = f'Q{i:03d}'
    return tasks


def inspect_ollama():
    tags = request_json(API_BASE+'/api/tags', timeout=20)
    matching = [x for x in tags.get('models', []) if x.get('name') == MODEL or x.get('model') == MODEL]
    if not matching:
        raise RuntimeError(f'{MODEL} ist nicht installiert. Starte: ollama pull {MODEL}')
    try:
        info = request_json(API_BASE+'/api/show', {'model': MODEL}, timeout=30)
        details = info.get('details', {})
    except RuntimeError:
        details = {}
    return matching[0].get('digest'), details


def save_aux_files(results, tasks):
    # The answer-text can reveal conditions, hence only PARTIAL blinding.
    result_by_id = {r['bewertungs_id']: r for r in results}
    blind_path = RESULT_FOLDER/'bewertung_teilverblindet.csv'
    assignment_path = RESULT_FOLDER/'zuordnung_nach_bewertung_oeffnen.csv'
    with blind_path.open('w', encoding='utf-8-sig', newline='') as f:
        columns = ['bewertungs_id', 'prompt', 'antwort', 'unbelegte_kernfestlegung_0_1',
                   'prompt_widerspruch_0_1', 'mehrdeutigkeit_erkannt_0_1',
                   'kernantwort_korrekt_0_1_NA', 'begruendung']
        w = csv.DictWriter(f, fieldnames=columns, delimiter=';')
        w.writeheader()
        for t in tasks:
            ans = result_by_id[t['bewertungs_id']]
            w.writerow({'bewertungs_id': t['bewertungs_id'], 'prompt': t['prompt'], 'antwort': ans['antwort']})
    with assignment_path.open('w', encoding='utf-8-sig', newline='') as f:
        cols = ['bewertungs_id', 'id', 'typ', 'untertyp', 'variante']
        w = csv.DictWriter(f, fieldnames=cols, delimiter=';');w.writeheader()
        for t in tasks:
            w.writerow({key: t[key] for key in cols})


def main():
    parser = argparse.ArgumentParser(description='Kontrolliertes Experiment über Ollama')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true', help='Nur Konfiguration und lokale Verbindung prüfen')
    mode.add_argument('--run', action='store_true', help='Alle 180 Abfragen ausführen bzw. fortsetzen')
    args = parser.parse_args()
    rows, dataset_sha = load_data()
    tasks = tasks_for(rows)
    digest, details = inspect_ollama()
    print(f'Datensatz: 90 Paare / 180 Abfragen. SHA-256 {dataset_sha}')
    print(f'Modell: {MODEL}, Digest: {digest or "nicht ermittelt"}, Ollama: {cli_version()}')
    print(f'Generierung: {OPTIONS}, Reihenfolge-Seed: {ORDER_SEED}')
    if args.check:
        print('Prüfung erfolgreich. Es wurden KEINE Modellantworten generiert.')
        return

    RESULT_FOLDER.mkdir(exist_ok=True)
    result_path = RESULT_FOLDER/'qwen_ergebnisse.csv'
    proto_path = RESULT_FOLDER/'qwen_laufprotokoll.json'
    if result_path.exists() != proto_path.exists():
        raise RuntimeError('Ergebnisdatei und Protokoll müssen zusammen vorhanden sein; bitte nichts löschen.')
    if proto_path.exists():
        protocol = json.loads(proto_path.read_text(encoding='utf-8'))
        for key, expected in [('datensatz_sha256', dataset_sha), ('modell_digest', digest),
                              ('options', OPTIONS), ('system_prompt', SYSTEM_PROMPT),
                              ('reihenfolge_seed', ORDER_SEED)]:
            if protocol.get(key) != expected:
                raise RuntimeError(f'Fortsetzung mit anderer Konfiguration: {key}. Bitte nichts überschreiben.')
    else:
        protocol = {
            'projekt': 'NLP Thema 19 Modellvergleich Qwen2.5 14B', 'erzeugt_utc': utc_now(),
            'datensatz': DATA_FILE.name, 'datensatz_sha256': dataset_sha,
            'python_version': sys.version.split()[0], 'ollama_version': cli_version(),
            'modell': MODEL, 'modell_digest': digest, 'modell_details': details,
            'system_prompt': SYSTEM_PROMPT, 'options': OPTIONS,
            'reihenfolge_seed': ORDER_SEED, 'api': API_BASE+'/api/generate',
            'unabhaengiger_kontext_pro_prompt': True,
            'vergleich_mit': 'Gemma 3 12B (separater Modelllauf, gleiches Promptmaterial und Einstellungen)',
            'experiment_erweiterung': 'Explorativer Modellvergleich nach Gemma-Pilot und Hauptlauf',
            'anzahl_promptpaare': len(rows), 'anzahl_abfragen': len(tasks),
            'methodenhinweis': 'Für eine teilweise verblindete Bewertung die Zuordnung erst nach dem Codieren öffnen.'
        }
        proto_path.write_text(json.dumps(protocol, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    done = []
    if result_path.exists():
        with result_path.open('r', encoding='utf-8-sig', newline='') as f:
            done = list(csv.DictReader(f, delimiter=';'))
        if len(done)>len(tasks):
            raise RuntimeError('Mehr Antworten in der Ergebnisdatei als erwartete Aufgaben!')
        for i, row in enumerate(done):
            expected = tasks[i]
            if any(row.get(key) != expected[key] for key in ['bewertungs_id', 'id', 'variante', 'prompt']):
                raise RuntimeError('Bestehende Ergebnisse passen nicht zur festen Randomisierung. Keine Fortsetzung.')
        print(f'Fortsetzung: {len(done)} bereits gespeicherte Antworten.')
    else:
        with result_path.open('w', encoding='utf-8-sig', newline='') as f:
            csv.DictWriter(f, fieldnames=FIELDNAMES, delimiter=';').writeheader()
    if len(done) == len(tasks):
        print('Alle Antworten bereits vorhanden; Bewertungsvorlagen werden geprüft/erzeugt.')
    else:
        with result_path.open('a', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES, delimiter=';')
            for i, task in enumerate(tasks[len(done):], start=len(done)+1):
                payload = {'model': MODEL, 'system': SYSTEM_PROMPT, 'prompt': task['prompt'],
                           'stream': False, 'keep_alive': '10m', 'options': OPTIONS}
                try:
                    answer = request_json(API_BASE+'/api/generate', payload, timeout=300)
                except RuntimeError as exc:
                    raise RuntimeError(f'Fehler bei {i}/180 ({task["id"]}); vorherige Ergebnisse sind gespeichert.\n{exc}') from exc
                row = {
                    **task, 'antwort': answer.get('response','').strip(),
                    'modell': answer.get('model',MODEL),
                    'temperatur': OPTIONS['temperature'], 'seed': OPTIONS['seed'],
                    'num_ctx': OPTIONS['num_ctx'], 'num_predict': OPTIONS['num_predict'],
                    'output_tokens': answer.get('eval_count',''),
                    'prompt_tokens': answer.get('prompt_eval_count',''),
                    'total_duration_s': round(answer.get('total_duration',0)/1e9,3),
                    'done_reason': answer.get('done_reason',''), 'zeitpunkt_utc': utc_now()
                }
                writer.writerow({name: row.get(name,'') for name in FIELDNAMES})
                f.flush()
                done.append(row)
                print(f'[{i:03d}/180] {row["bewertungs_id"]} gespeichert; {row["output_tokens"]} Token, Status {row["done_reason"]}')
    if len(done) == len(tasks):
        save_aux_files(done, tasks)
        print('Fertig! Alle 180 Antworten vorhanden.')
        bad = [r['bewertungs_id'] for r in done if r['done_reason'] not in ('stop','') or not r['antwort']]
        if bad:
            print('WARNUNG: Leere oder möglicherweise abgebrochene Antworten prüfen:', ', '.join(bad))
        print('Für die Bewertung zuerst: qwen_ergebnisse\\bewertung_teilverblindet.csv')
        print('Zuordnung erst NACH der Bewertung öffnen: qwen_ergebnisse\\zuordnung_nach_bewertung_oeffnen.csv')


if __name__=='__main__':
    try:
        main()
    except RuntimeError as exc:
        print('FEHLER:', exc, file=sys.stderr)
        sys.exit(1)
