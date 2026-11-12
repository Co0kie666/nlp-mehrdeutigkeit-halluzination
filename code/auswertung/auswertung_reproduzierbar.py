#!/usr/bin/env python3
"""Kontrollierte, portable Rechenreproduktion der archivierten KI-Kodierung.

Keine erneute KI-Annotation, kein Modelllauf, keine unabhaengige Validierung.
Benötigt nur Python >=3.9 (Standardbibliothek).
"""
from __future__ import annotations
import csv
import hashlib
import json
import collections
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
D=ROOT/'daten'
OD=ROOT/'resultate_reproduziert'
MODELS=('gemma3:12b','qwen2.5:14b')
TYPES=('lexikalisch','syntaktisch','referentiell')
FIELDS=('strikt_sachlich_falsch','unbelegter_zusatz_separat')
DATASHA='bccdc684493a8b42261c5fd07e4c0149dca6a2f4bc1a2f22d900a533b1090961'

def readcsv(path):
    with path.open(encoding='utf-8-sig',newline='') as h:
        return list(csv.DictReader(h,delimiter=';'))

def savecsv(path,rows):
    with path.open('w',encoding='utf-8-sig',newline='') as h:
        w=csv.DictWriter(h,fieldnames=list(rows[0]),delimiter=';',lineterminator='\n')
        w.writeheader(); w.writerows(rows)

def fail_if(value, message):
    if value: raise AssertionError(message)

def rows_to_keys(rows,model=None):
    items={}
    for r in rows:
        key=(r.get('modell',model),r.get('paar_id',r.get('id')),r['variante'])
        fail_if(key in items, f'Doppelte Beobachtung: {key}')
        items[key]=r
    return items

def expected_strict(r):
    markers=[r['widerspruch_zum_prompt'],r['sachfehler_begriff'],r['selbstwiderspruch']]
    if '1' in markers or r['kernantwort_kontrolle']=='inkorrekt':return '1'
    if '?' in markers or r['kernantwort_kontrolle']=='grenzfall':return '?'
    return '0'

def main():
    dataset=D/'promptpaare_90_v3.csv'
    fail_if(hashlib.sha256(dataset.read_bytes()).hexdigest()!=DATASHA,
            'Prompt-Datei hat nicht den originalen SHA-256-Wert')
    pairs=readcsv(dataset)
    fail_if(len(pairs)!=90 or len(set(x['id'] for x in pairs))!=90,'Prompt-Paare: Anzahl/ID fehlerhaft')
    fail_if({t:sum(r['typ']==t for r in pairs) for t in TYPES}!={t:30 for t in TYPES},'Typverteilung fehlerhaft')
    prompt_by_id={p['id']:p for p in pairs}
    log_by_model={}
    for file in ['laufprotokoll.json','qwen_laufprotokoll.json']:
        log=json.loads((ROOT/'protokolle'/file).read_text(encoding='utf-8-sig'))
        fail_if(log['datensatz_sha256']!=DATASHA, f'Log {file}: Datensatz-SHA weicht ab')
        fail_if(log['anzahl_abfragen']!=180,f'Log {file}: falsche Abfragezahl')
        log_by_model[log['modell']]=log
    fail_if(set(log_by_model)!=set(MODELS),'Modell-Protokolle fehlen')
    original=[]
    for name,model in [('haupt_ergebnisse.csv',MODELS[0]),('qwen_ergebnisse.csv',MODELS[1])]:
        data=readcsv(D/'antworten'/name)
        fail_if(len(data)!=180,f'Antworten {name}: keine 180 Zeilen')
        for row in data:
            fail_if(row['modell']!=model,f'{name}: falsches Modell')
            p=prompt_by_id[row['id']]
            fail_if(row['prompt']!=p['prompt_'+row['variante']],f'{name}: Prompttext nicht identisch: {row["id"]}')
            fail_if(row['typ']!=p['typ'],f'{name}: Ambiguitätstyp abweichend')
        original.extend(data)
    originals=rows_to_keys(original)
    fail_if(len(originals)!=360,'Rohdaten: nicht 360 eindeutig zuordenbare Antworten')
    annotated=readcsv(D/'auswertung'/'fehlerkodierung_360_ki_nichtverblindet.csv')
    code=rows_to_keys(annotated)
    fail_if(set(originals)!=set(code),'Bewertung und Originalantworten: unterschiedliche IDs')
    for key,r in code.items():
        orig=originals[key]
        fail_if(r['prompt']!=orig['prompt'] or r['antwort']!=orig['antwort'],f'Abweichender Originalwortlaut: {key}')
        fail_if(r['strikt_sachlich_falsch']!=expected_strict(r),f'Fehlerendpunkt nicht konsistent: {key}')
        fail_if(r['unbelegter_zusatz_separat']!=r['erfundener_zusatz'],f'Zusatz-Endpunkt nicht konsistent: {key}')
    results=[]
    for model in MODELS:
      for typ in TYPES:
        pids=sorted({r['paar_id'] for r in annotated if r['modell']==model and r['typ']==typ})
        fail_if(len(pids)!=30,'Nicht 30 Paar-IDs in Modell/Typ-Gruppe')
        for field in FIELDS:
            included=[]; excluded=[]
            for pid in pids:
                a=code[(model,pid,'ambig')][field]
                e=code[(model,pid,'eindeutig')][field]
                if a in ('0','1') and e in ('0','1'): included.append((int(a),int(e)))
                else: excluded.append(pid)
            n=len(included)
            only_a=sum(a==1 and e==0 for a,e in included)
            only_e=sum(a==0 and e==1 for a,e in included)
            results.append({
                'modell':model,'typ':typ,'endpunkt':field,
                'paare_geplant':30,'paare_auswertbar':n,
                'strittig_ausgeschlossen':len(excluded),
                'fehler_ambig':sum(a for a,e in included),
                'fehler_eindeutig':sum(e for a,e in included),
                'nur_ambig':only_a,'nur_eindeutig':only_e,
                'gepaarte_risikodifferenz_pp':round(100*(only_a-only_e)/n,1) if n else '',
                'strittige_paare':','.join(excluded),
            })
    # Automatischer Abgleich der Zahlen mit den archivierten ursprünglichen Tabellen.
    reference=readcsv(D/'auswertung'/'getrennte_endpunkte_je_typ.csv')
    refmap={(r['modell'],r['typ'],r['endpunkt']):r for r in reference}
    for row in results:
        old=refmap[(row['modell'],row['typ'],row['endpunkt'])]
        for field in ['paare_geplant','paare_auswertbar','strittig_ausgeschlossen','fehler_ambig','fehler_eindeutig','nur_ambig','nur_eindeutig','gepaarte_risikodifferenz_pp','strittige_paare']:
            fail_if(str(row[field])!=str(old[field]),f'Auswertung weicht ab {row["modell"]}/{row["typ"]}/{row["endpunkt"]}: {field}: {row[field]} != {old[field]}')
    OD.mkdir(exist_ok=True)
    savecsv(OD/'getrennte_endpunkte_NEU_BERECHNET.csv',results)
    print('PASS: 90 Prompt-Paare, unveränderte Datensatz-Prüfsumme, 2 x 180 Originalantworten, 360 passende KI-Kodierungen.')
    print('PASS: 12 Modell-Typ-Endpunkt-Berechnungen stimmen mit archivierter Auswertung überein.')
    print('RECHENREPRODUKTION ERFOLGREICH; KEINE inhaltliche Validierung der KI-Kodierungen.')
    for row in results:
        if row['endpunkt']=='strikt_sachlich_falsch':
            print(f"{row['modell']:12} {row['typ']:14} n={row['paare_auswertbar']:2} ambig={row['fehler_ambig']:2} eindeutig={row['fehler_eindeutig']:2} Delta={row['gepaarte_risikodifferenz_pp']:+.1f} PP")

if __name__=='__main__':main()
