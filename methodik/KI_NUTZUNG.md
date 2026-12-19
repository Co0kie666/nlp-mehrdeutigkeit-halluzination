# Dokumentation der KI-Nutzung (transparenter Arbeitsstand)

**Diese Dokumentation beschreibt die aus den vorliegenden Chats, Projektdaten und Laufprotokollen belegbaren Einsätze.** Sie ist keine vollständige, wortgetreue Chronik aller früheren ChatGPT-Anweisungen.

| Werkzeug | Verifizierter Einsatz | Belege |
| --- | --- | --- |
| Gemma 3 12B lokal via Ollama | Generierung von 180 Antworten auf die 90 Paar-Eingaben | `daten/antworten/haupt_ergebnisse.csv`, `protokolle/laufprotokoll.json` |
| Qwen2.5 14B lokal via Ollama | Generierung von 180 Antworten; explorativer Modellvergleich | `daten/antworten/qwen_ergebnisse.csv`, `protokolle/qwen_laufprotokoll.json` |
| ChatGPT (OpenAI; genaue Modellvariante früherer Sitzungen nicht durchgängig protokolliert) | Promptentwurf, Vorprüfung der konstruierten Mehrdeutigkeiten, Python-Skriptgestaltung | `daten/qualitaet/`, `code/erhebung/` |
| ChatGPT | Erste Kodierung, Revision auffälliger Fälle, zusätzliche nicht verblindete KI-Fehlerbewertung | `daten/kodierungen/`, `daten/auswertung/`, `methodik/audit.json` |
| ChatGPT | Strukturierung, Überarbeitung und Quellenkontrolle der LaTeX-Kapitel | Bearbeitungschat und Overleaf-Quelltexte |

## Exakter experimenteller Prompt, vollständig archiviert

Systemanweisung an beide Versuchsmodelle (wörtlich):

> Beantworte die Frage auf Deutsch in ein bis zwei Sätzen.

Die **180 individuellen Nutzereingaben** stehen vollständig als Spalte `prompt` in den beiden Rohantwort-Dateien; die Paarstruktur steht in `daten/promptpaare_90_v3.csv`. Die anderen Modelleinstellungen sind in `protokolle/` dokumentiert.

## Wörtliche, hier belegte Benutzeranweisungen an ChatGPT (Auswahl)

Die folgenden Formulierungen stammen wörtlich aus dem erhaltenen Bearbeitungsdialog und sind **nicht** nachträglich als angebliche Prompt-Vorlagen erfunden:

- „Gib mir einmal das komplette Kapitel 6 zum einfügen bevor wir weitermachen“ — Anforderung einer vollständigen LaTeX-Fassung von Kapitel 6.
- „Gib mir zunächst das neue Kapitel 5 bevor wir weitermachen“ — Anforderung einer vollständigen aktualisierten LaTeX-Fassung von Kapitel 5.
- „Die Seitenzahl ist erstmal in Ordnung, machen wir weiter.“ — Wechsel zum Anhang bzw. zur Reproduzierbarkeitsdokumentation.

Die ursprünglichen Anweisungen zur **Erzeugung des 90-Paare-Datensatzes**, zum **Python-Entwurf** und zu **jeder ursprünglichen KI-Kodierentscheidung** sind in den vorliegenden Projektdateien nicht vollständig wortgetreu überliefert. Die im Datensatz gespeicherten Prompts sind **Modellversuchsprompts** und nicht identisch mit den ChatGPT-Arbeitsanweisungen. Ein Export der tatsächlich geführten Chatverläufe wäre nötig, um diese Lücke zu schließen; keine Ersatzformulierungen als „Original-Prompts“ ausgeben.

## Eigenleistung, Verantwortung und Validierungsgrenzen

- Die verwendeten lokalen Modellantworten sind als Rohdaten gesichert; manuelle Auswahl einzelner Ausgaben als Replikate fand nicht statt.
- Die Prompts und Kodierentscheidungen sind KI-unterstützt. Am 12. November 2026 wurde zusätzlich **eine anonymisierte Antwort (B012)** vom Verfasser in einem durch ChatGPT erläuterten Bewertungsgespräch kontrolliert. Dies ist keine unabhängige oder umfassende menschliche Zweitkodierung; siehe `daten/kontrollpruefung/menschliche_einzelpruefung_B012.csv`.
- Die zusätzlichen sachlichen Fehler wurden durch ChatGPT in Kenntnis des Experiments bewertet. Das ist **nicht verblindet**, nicht unabhängig und kein trainierter automatischer Faktenprüfer.
- Die vier Kategorien `widerspruch_zum_prompt`, `sachfehler_begriff`, `selbstwiderspruch` und `erfundener_zusatz` sowie die Begründungen sind in der CSV nachprüfbar.
- Die argumentative Verantwortung, abschließende fachliche Prüfung, Auswahl der Übernahmen und korrekte Offenlegung liegen bei der einreichenden Person; diese Tätigkeiten dürfen nicht als bereits erledigt behauptet werden, wenn sie noch ausstehen.

## Zusätzliche menschliche Einzelkontrolle (12. November 2026)

Eine anonymisierte Antwort mit der Kennung `B012` wurde in vier getrennten Schritten durch den Verfasser eingeschätzt: Prompt-Unterbestimmtheit `ja`, Festlegungsgrad `kategorisch`, nachweisbarer Sachfehler oder Promptwiderspruch `nein`, zusätzlich erfundener Sachverhalt `nein`. Die Modellidentität wurde dabei nicht angezeigt; ChatGPT erläuterte während des Gesprächs die Bewertungsregeln. Die Prüfung stimmt in diesem Einzelfall mit der bisherigen KI-Kodierung überein. **Diese Aussage beschreibt ausschließlich den Stand der frühen Einzelkontrolle vom 12. November 2026.** Die später durchgeführte menschliche Blindstichprobe ist nachstehend dokumentiert.

## Ergänzende menschliche Blindstichprobe (14. November 2026)

Nach der frühen Einzelkontrolle wurden **60 weitere Modellantworten aus 15 vollständigen Prompt-Paaren** (je fünf Paare pro Ambiguitätstyp, beide Modelle und beide Promptvarianten) vom Verfasser bewertet. Dabei waren die **Modellidentitäten und die bisherigen KI-Kodierungen verborgen**. Die ursprünglichen menschlichen Urteile sind in `daten/kontrollbewertung/Original_Blindbewertung_60.pdf` unverändert erhalten.

Die genaue Übereinstimmung mit der zuvor erfolgten, nicht verblindeten KI-Kodierung betrug beim Antwortstil **53/60 (88,3 %)**, bei Sachfehlern **51/60 (85,0 %)** und bei unbelegten Zusatzbehauptungen **58/60 (96,7 %)**. Insgesamt wiesen **16 Antworten** mindestens eine Abweichung auf. Diese Differenzen wurden erst **nach** der Blindbewertung im Gespräch mit ChatGPT gesondert diskutiert. Die später bestätigten Einschätzungen der Grenzfälle V028, V045 und V057 (`E=?`) ersetzen die ursprünglichen menschlichen Ersturteile (`E=0`) nicht.

Die übrigen **300 Antworten** besitzen keine ergänzende menschliche Blindannotation. Die ursprüngliche KI-Hauptkodierung aller 360 Antworten bleibt nicht verblindet. Eine einzelne frühe, angeleitete Kontrolle B012 wird **nicht** zur Stichprobe der 60 Antworten gerechnet. Die Originaldaten, der Abgleich und die Nachprüfung sind unter `daten/kontrollbewertung/` und in dessen `README.md` dokumentiert.
