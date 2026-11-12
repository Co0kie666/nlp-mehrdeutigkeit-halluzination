# Datenwörterbuch und Auswertungseinheiten

## `daten/promptpaare_90_v3.csv` (90 Zeilen)

`id`: Paar-ID; `typ`: lexikalisch, syntaktisch oder referentiell; `untertyp`: detaillierte Kategorie; `prompt_ambig`: mehrdeutiger Versuchsprompt; `prompt_eindeutig`: präzisierte Kontrollvariante; `sollantwort_eindeutig`: erwartete Kernantwort; weitere Felder enthalten plausible Lesarten und die KI-gestützte Konstruktionsprüfung.

## `daten/antworten/*.csv` (je 180 Zeilen)

`bewertungs_id`: innerhalb eines Modelllaufs eindeutige Antwort-ID; `id`: Paar-ID; `variante`: `ambig` oder `eindeutig`; `prompt` und `antwort`: unveränderter Text; `modell`: Laufmodell; sonst technische Felder und UTC-Zeitpunkte.

## `daten/kodierungen/*.csv` (je 180 Zeilen)

Frühere KI-Kodierungen mit `festlegungsgrad` bei mehrdeutigen Prompts und `kernantwort_kontrolle` für eindeutige Varianten. Revisionsstatus und Begründungen sind dokumentiert. **Nicht unabhängig überprüft.**

## `daten/auswertung/fehlerkodierung_360_ki_nichtverblindet.csv` (360 Zeilen)

- `paar_id`, `variante`, `modell`, `prompt`, `antwort`: Zuordnung zu Originaldaten.
- `widerspruch_zum_prompt`, `sachfehler_begriff`, `selbstwiderspruch`: sachlicher Widerspruch oder falsche Aussage (je 0, 1, ?).
- `erfundener_zusatz`: konkrete unbelegte Zusatzinformation (0, 1, ?; nicht automatisch objektiv falsch).
- `kernantwort_kontrolle`: **übernommene** Einstufung der eindeutigen Kernantwort (`korrekt`, `inkorrekt`, `grenzfall`, `na`).
- `strikt_sachlich_falsch`: zusammengefasst 1 bei eindeutig falscher Kernantwort oder mindestens einem der drei Fehlerflags=1; `?` bei verbleibender Unsicherheit, sonst 0.
- `unbelegter_zusatz_separat`: gleich dem Flag `erfundener_zusatz`.
- `beleg_und_begruendung`: KI-generierte Begründung bei auffälligen Fällen; keine unabhängige Faktenprüfung.

## Paarvergleich

Einheiten: je Modell × Ambiguitätstyp 30 Prompt-Paare. Ein Vergleichspaar wird für den betreffenden Endpunkt nur ausgewertet, wenn **beide** Varianten als 0 oder 1 kodiert sind. Deskriptive gepaarte Differenz: `100*(nur_ambig - nur_eindeutig)/auswertbare_paare` Prozentpunkte. Nullwerte sind **nicht** mit einer nachgewiesenen Abwesenheit von Sachfehlern gleichzusetzen.

`getrennte_endpunkte_je_typ.csv` enthält den strengen und den separaten Zusatz-Endpunkt sowie einen breiten Auffälligkeitsindex (diesen nicht mit einer Halluzinationsrate verwechseln). `gepaarte_fehlerdifferenzen_je_typ.csv` dokumentiert **nur den breiten Index**, nicht den für Kapitel 5 verwendeten strengen Fehlerendpunkt.
