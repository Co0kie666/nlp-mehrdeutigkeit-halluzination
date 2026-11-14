# Halluzination durch Mehrdeutigkeit – Experimentdaten und Code

Materialien zur NLP-Hausarbeit **„Halluzination durch Mehrdeutigkeit: ein kontrolliertes Experiment“**. Untersucht wurde, wie lokale Sprachmodelle auf mehrdeutige und präzisierte deutsche Fragen reagieren.

## Experiment auf einen Blick

| Merkmal | Umfang |
| --- | --- |
| Prompt-Datensatz | 90 Paare; jeweils mehrdeutig und disambiguiert |
| Ambiguitätstypen | 30 lexikalische, 30 syntaktische, 30 referentielle Paare |
| Modelle | `gemma3:12b` und `qwen2.5:14b` (lokal via Ollama) |
| Modellantworten | 180 je Modell, 360 insgesamt |
| Generierung | Temperatur 0, Seed 42, Kontextfenster 4096, Ausgabelimit 150 Token |

## Dateien finden

| Pfad | Inhalt |
| --- | --- |
| [`daten/promptpaare_90_v3.csv`](daten/promptpaare_90_v3.csv) | Fixierter Datensatz mit Prompt-Paaren |
| [`daten/antworten/`](daten/antworten/) | Unveränderte Antworten beider Modelle |
| [`daten/kodierungen/`](daten/kodierungen/) | KI-gestützte Erst-/Revisionskodierungen |
| [`daten/auswertung/`](daten/auswertung/) | Ergänzende Fehlerbewertung und Paarvergleiche |
| [`daten/kontrollpruefung/`](daten/kontrollpruefung/) | Eine angeleitete menschliche Einzelkontrolle (B012) |
| [`daten/kontrollbewertung/`](daten/kontrollbewertung/) | Verblindete menschliche Stichprobe von 60 Antworten, Mensch-KI-Abgleich und spätere Fallnachprüfung |
| [`daten/qualitaet/`](daten/qualitaet/) | Qualitätsprüfung und Änderungen des Prompt-Datensatzes |
| [`code/auswertung/`](code/auswertung/) | Nachrechnung und historisches Auswertungsskript |
| [`code/erhebung/`](code/erhebung/) | Originalskripte für die lokalen Modellläufe |
| [`protokolle/`](protokolle/) | Originale Laufprotokolle und Modellmetadaten |
| [`methodik/`](methodik/) | Kodierleitfaden, Datenwörterbuch, Auswertungsbericht und KI-Nutzungsdokumentation |

## Auswertung reproduzieren

Benötigt wird **Python 3.9 oder neuer**. Vom Wurzelverzeichnis des Repositories aus ausführen:

```bash
python code/auswertung/auswertung_reproduzierbar.py
```

Das Skript verwendet nur die Python-Standardbibliothek, prüft die Zuordnung der archivierten Daten und berechnet die gepaarten Differenzen für den strengen Fehlerendpunkt und für unbelegte Zusatzbehauptungen erneut. Es benötigt **kein Ollama** und erzeugt bzw. kontrolliert [`resultate_reproduziert/getrennte_endpunkte_NEU_BERECHNET.csv`](resultate_reproduziert/getrennte_endpunkte_NEU_BERECHNET.csv).

Die Abfrageskripte unter `code/erhebung/` benötigen dagegen eine lokale Ollama-Installation sowie die dokumentierten Modellversionen. Sie sind unverändert archiviert. Die Prompt-CSV liegt dort zusätzlich jeweils als **identische Kopie**, weil die historischen Skripte lokale relative Pfade verwenden. Das Skript `HISTORISCH_kodier_und_auswerteskript.py` verwendet feste `/mnt/data`-Pfade und ist als Provenienzbeleg, nicht als portabler Kodierer enthalten.

## Ergebnisse und Interpretationsgrenzen

Bei den mehrdeutigen Prompts wurden **74/90** kategorische Festlegungen für Gemma 3 und **52/90** für Qwen2.5 kodiert. Das ist **keine Fehlerquote**: Eine unbelegte Festlegung auf eine mögliche Lesart ist nicht automatisch eine sachlich falsche Behauptung. Die ergänzende Paaranalyse zeigt keinen durchgängigen Anstieg nachweisbarer sachlicher Fehler durch Mehrdeutigkeit. Details: [`methodik/BERICHT.md`](methodik/BERICHT.md).

**Bewertungsherkunft:** Alle 360 Antworten wurden ursprünglich KI-gestützt und **nicht verblindet** kodiert. Als ergänzende menschliche Kontrolle wurden **60 anonymisierte Antworten aus 15 vollständigen Prompt-Paaren** vom Verfasser hinsichtlich der Modellidentität und ohne Einsicht in alte KI-Labels bewertet. Die Stichprobe umfasst fünf Paare je Ambiguitätstyp, beide Modelle und beide Promptvarianten. Die zuvor bereits angeleitet bewertete Einzelantwort B012 ist separat archiviert.

**Übereinstimmung der Erstbewertungen:** Antwortstil 53/60 (88,3 %), Sachfehler 51/60 (85,0 %), unbelegte Zusatzbehauptungen 58/60 (96,7 %). Bei 44/60 Antworten stimmten alle drei Urteile überein; 16 Antworten wiesen mindestens eine Abweichung auf. Diese Werte beschreiben die Übereinstimmung mit der **früheren KI-Kodierung**, nicht die inhaltliche Richtigkeit der Labels. Die spätere nicht verblindete Fallnachprüfung ist getrennt dokumentiert; die ursprünglichen menschlichen Bewertungen wurden nicht überschrieben. Die KI-Gesamtkodierung wurde nicht verblindet wiederholt, und die bisherigen Effektschätzungen wurden durch die Stichprobe nicht neu berechnet.

Details und Originalbeleg: [`daten/kontrollbewertung/README.md`](daten/kontrollbewertung/README.md). Weitere Hinweise stehen im [`KODIERLEITFADEN`](methodik/KODIERLEITFADEN_v2.md) und in der [`KI-Nutzungsdokumentation`](methodik/KI_NUTZUNG.md). Die Modellvergleiche und Fehlerdifferenzen sind explorativ.

Die Daten sind konstruiert und nicht als repräsentative Zufallsstichprobe zu verstehen. Strittige Fälle wurden entsprechend den dokumentierten Regeln aus bestimmten gepaarten Vergleichen ausgeschlossen. Die lokal nachgerechneten Kennzahlen bestätigen nur die Rechenpipeline, nicht die inhaltliche Richtigkeit jeder KI-Kodierung.

## Datenintegrität

[`SHA256SUMS.txt`](SHA256SUMS.txt) enthält SHA-256-Prüfsummen der archivierten Repository-Dateien. Zum Prüfen unter Linux/macOS kann `sha256sum -c SHA256SUMS.txt` verwendet werden; unter Windows sind entsprechende SHA-256-Werkzeuge verfügbar. Nach Änderungen an den Dateien müssen die Prüfsummen aktualisiert werden.

Dokumentationsstand: 14. November 2026. Für eine verbindliche Referenz sollte die Hausarbeit zusätzlich eine konkrete Git-Commit-ID nennen.
