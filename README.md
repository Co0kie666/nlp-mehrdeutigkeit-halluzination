# Halluzination durch Mehrdeutigkeit: Daten und Reproduzierbarkeit

**Stand: 12. November 2026.** Begleitmaterial der NLP-Hausarbeit (90 deutsche Prompt-Paare, zwei lokal getestete Sprachmodelle, 360 Antworten).

## Wissenschaftlicher Status

- **Erhobene Antworten:** vollständig, 180 pro Modell, 360 insgesamt; Ollama-Läufe vom 8. und 9. November 2026.
- **Kodierung:** 360 Antworten KI-gestützt und nicht verblindet; zusätzlich eine anonymisierte Antwort (B012) angeleitet durch den Verfasser menschlich überprüft. Diese Einzelprüfung ist **keine unabhängige Validierung der Gesamtkodierung**.
- **Ergebnis:** 74/90 bzw. 52/90 kategorische Festlegungen, aber in der ergänzenden strikten Fehleranalyse kein durchgängiger Anstieg nachweisbarer Sachfehler bei mehrdeutigen Varianten.
- **Qwen-Vergleich:** explorativ erst nach Gemma-Auswertung aufgenommen; gleiche Datengrundlage und Parameter.

## Lokal ohne Ollama die Berechnung prüfen

Voraussetzung ist Python 3.9 oder neuer. Vom Ordner `repository` aus:

```bash
python code/auswertung/auswertung_reproduzierbar.py
```

Das Programm prüft Dateizuordnung, ursprüngliche Antworttexte, Prompt-Hash und gespeicherte Fehlerflags. Es berechnet die **beiden getrennten Endpunkte** neu und vergleicht sie mit der archivierten Ergebnistabelle. Ergebnis: `resultate_reproduziert/getrennte_endpunkte_NEU_BERECHNET.csv`.

**Wichtig:** Das ist eine **Rechenreproduktion**, keine Wiederholung der KI-Kodierung und keine inhaltliche Überprüfung der einzelnen Sachfehler durch Menschen.

## Verzeichnisstruktur

```text
repository/
  daten/
    promptpaare_90_v3.csv
    qualitaet/                       # Originalprüf- und Änderungsdokumente des Datensatzes
    antworten/                       # haupt_ergebnisse.csv, qwen_ergebnisse.csv
    kodierungen/                     # ursprüngliche KI-Revisionsdateien
    auswertung/                      # 360er-Zweitsichtung, Endpunkte, Paarvergleich, Sensitivität
  protokolle/                        # Laufprotokolle inkl. Modell-Digest und Softwareversion
  code/
    erhebung/gemma/                  # ursprüngliche Version von run_hauptexperiment.py
    erhebung/qwen/                   # ursprüngliche Version von run_qwen.py
    auswertung/auswertung_reproduzierbar.py
    auswertung/HISTORISCH_kodier_und_auswerteskript.py
  methodik/                           # Leitfaden, Audit, KI-Offenlegung, Bericht
  daten/kontrollpruefung/              # eine angeleitete menschliche Einzelprüfung B012
  SHA256SUMS.txt
```

CSV-Dateien nutzen Semikolon als Trennzeichen und UTF-8 mit BOM. Sämtliche Beispielfiguren und Sätze im Prompt-Datensatz sind konstruiert.

## Modellläufe erneut ausführen (optional, nicht für die Nachrechnung erforderlich)

Originalskripte und zugehörige Prüfsummendaten liegen jeweils gemeinsam unter `code/erhebung/gemma/` und `code/erhebung/qwen/`. Die Dateien sind bewusst im ursprünglichen Zustand archiviert. Auf dem Rechner, auf dem Ollama mit den angegebenen Modelltags installiert und erreichbar ist:

```bash
cd code/erhebung/gemma
python run_hauptexperiment.py --check
python run_hauptexperiment.py --run
```

Für Qwen analog mit `code/erhebung/qwen` und `run_qwen.py`. **Nicht im Ergebnisordner der Originaldaten ausführen**, da Neuabfragen neue Ergebnisse erzeugen würden. Ein neuer Lauf muss nicht bitidentisch mit dem archivierten Lauf sein. Ollama-Version, Modell-Digests, Quantisierung und Hardware wirken sich auf die Reproduzierbarkeit aus; prüfe sie im jeweiligen Laufprotokoll.

## Welches Skript hat welche Funktion?

- `auswertung_reproduzierbar.py`: neu angelegter **portabler** Rechencheck aus den eingefrorenen vorhandenen Dateien (unabhängig von Ollama, nur Python-Standardbibliothek).
- `HISTORISCH_kodier_und_auswerteskript.py`: Original der KI-Nachkodierung vom 11. November 2026. Enthält explizite KI-Einzelfallentscheidungen und **fest kodierte Pfade nach `/mnt/data`**; zur Dokumentation archiviert und **nicht** als allgemein lauffähiger automatischer Kodierer ausgeben.
- `run_hauptexperiment.py` und `run_qwen.py`: Original-Abfragecode, setzt eine lokale Ollama-Installation und passende Modell-Dateien voraus.
