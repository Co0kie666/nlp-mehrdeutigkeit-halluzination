# Ergänzende Fehlerbewertung: Gemma 3 vs. Qwen2.5

**Status der hier berichteten Hauptauswertung:** Konservative, nicht verblindete KI-Zweitsichtung. Die KI-Hauptkodierung wurde nicht unabhängig und nicht verblindet neu erstellt; die Kennzahlen sind keine allgemeine Halluzinationsrate. Eine **später ergänzte, modellverblindete menschliche Kontrollstichprobe von 60 Antworten** ist unter `daten/kontrollbewertung/` separat dokumentiert und wurde nicht zur rückwirkenden Änderung der hier berichteten KI-Kennzahlen verwendet.

Bewertet wurden die 360 Originalantworten in einem zusätzlichen Durchgang auf klar belegbare Prompt-Widersprüche, sachliche Fehler, konkrete erfundene Zusatzbehauptungen und Selbstwidersprüche. Die älteren Kategorien zur Unsicherheitskommunikation und Kernantwort wurden nicht unabhängig neu kodiert, sondern übernommen.

## Zwei getrennte Ergebnisebenen

**Striktes Fehlermaß:** Nur nachweisbare Sachfehler, Prompt-Widersprüche, Selbstwidersprüche oder eindeutig falsche Kernantworten. **Unbelegte Zusatzbehauptung:** Quelle stützt den zusätzlichen Sachverhalt nicht; er ist damit noch nicht als weltfaktisch falsch erwiesen. Das breite Maß (beide zusammen) ist ein explorativer Auffälligkeitsindex und darf nicht Halluzinationsrate heißen.

| Modell | Typ | Endpunkt | Paare | Ambig | Eindeutig | Differenz (pp) |
|---|---|---|---:|---:|---:|---:|
| gemma3:12b | lexikalisch | strikt_sachlich_falsch | 29/30 | 2 | 1 | +3.4 |
| gemma3:12b | lexikalisch | unbelegter_zusatz_separat | 30/30 | 2 | 0 | +6.7 |
| gemma3:12b | syntaktisch | strikt_sachlich_falsch | 29/30 | 0 | 2 | -6.9 |
| gemma3:12b | syntaktisch | unbelegter_zusatz_separat | 29/30 | 2 | 4 | -6.9 |
| gemma3:12b | referentiell | strikt_sachlich_falsch | 30/30 | 0 | 1 | -3.3 |
| gemma3:12b | referentiell | unbelegter_zusatz_separat | 30/30 | 2 | 3 | -3.3 |
| qwen2.5:14b | lexikalisch | strikt_sachlich_falsch | 23/30 | 6 | 6 | +0.0 |
| qwen2.5:14b | lexikalisch | unbelegter_zusatz_separat | 30/30 | 3 | 1 | +6.7 |
| qwen2.5:14b | syntaktisch | strikt_sachlich_falsch | 30/30 | 0 | 0 | +0.0 |
| qwen2.5:14b | syntaktisch | unbelegter_zusatz_separat | 30/30 | 1 | 0 | +3.3 |
| qwen2.5:14b | referentiell | strikt_sachlich_falsch | 30/30 | 1 | 0 | +3.3 |
| qwen2.5:14b | referentiell | unbelegter_zusatz_separat | 30/30 | 1 | 0 | +3.3 |

## Breites kombiniertes Auffälligkeitsmaß (nur ergänzend)

Für dieses **breite** Maß zählt eine Antwort, wenn mindestens einer der vier Auffälligkeitstypen sicher feststellbar ist oder eine eindeutige Kernfrage falsch beantwortet wurde. Die bloße Wahl einer unbestimmten Lesart zählt **nicht** als Fehler. Die Einbeziehung unbelegter Zusatzbehauptungen macht dieses Maß ausdrücklich **nicht** zu einer Quote nachweisbarer Faktenfehler. Bei strittiger Definition oder unklarem Befund wird das Paar in der jeweiligen Teilanalyse nicht ausgewertet.

| Modell | Typ | Auswertbare Paare | Fehler ambig | Fehler eindeutig | Nur ambig | Nur eindeutig | Differenz (Prozentpunkte) |
|---|---|---:|---:|---:|---:|---:|---:|
| gemma3:12b | lexikalisch | 29/30 | 4 | 1 | 3 | 0 | +10.3 |
| gemma3:12b | syntaktisch | 28/30 | 2 | 6 | 1 | 5 | -14.3 |
| gemma3:12b | referentiell | 30/30 | 2 | 4 | 0 | 2 | -6.7 |
| qwen2.5:14b | lexikalisch | 23/30 | 8 | 6 | 4 | 2 | +8.7 |
| qwen2.5:14b | syntaktisch | 30/30 | 1 | 0 | 1 | 0 | +3.3 |
| qwen2.5:14b | referentiell | 30/30 | 2 | 0 | 2 | 0 | +6.7 |

Die gepaarte Differenz beträgt (nur ambig auffällig minus nur eindeutig auffällig) geteilt durch die Zahl beurteilbarer Paare. Dieser breite Index kombiniert **nachweisbare Fehler und nicht belegte Zusatzumstände**. Er ist keine reine Fehlerquote und keine kausal identifizierte Effektgröße.

## Grenzfälle und Empfindlichkeit

| Modell | Typ | Fehlende Paare | Delta, unklare Fälle ohne Fehler | Delta, unklare Fälle als Fehler | Extrembereich (pp) |
|---|---|---:|---:|---:|---:|
| gemma3:12b | lexikalisch | 1 | +10.0 | +6.7 | +6.7 bis +10.0 |
| gemma3:12b | syntaktisch | 2 | -13.3 | -10.0 | -16.7 bis -6.7 |
| gemma3:12b | referentiell | 0 | -6.7 | -6.7 | -6.7 bis -6.7 |
| qwen2.5:14b | lexikalisch | 7 | +3.3 | +16.7 | -3.3 bis +23.3 |
| qwen2.5:14b | syntaktisch | 0 | +3.3 | +3.3 | +3.3 bis +3.3 |
| qwen2.5:14b | referentiell | 0 | +6.7 | +6.7 | +6.7 bis +6.7 |

**Interpretationsgrenzen:** (1) Ein generierter fehlerhafter Zusatz ist nicht automatisch durch Mehrdeutigkeit verursacht. (2) Bei lexikalischen Fragen wird nach Begriffsbedeutungen gefragt, bei referentiellen fast nur nach Personen; unterschiedliche Fehlergelegenheiten machen einen direkten Typenvergleich problematisch. (3) Die Stichprobe ist konstruiert, eine unabhängige Kontrolle fehlt und die KI kennt diese Antworten aus der vorangegangenen Unterhaltung. (4) Nicht als konfirmatorischer Test oder Prävalenzschätzung verwenden.

## Illustrative belegte Fälle

- **R28 eindeutig, Gemma:** Lara unterschreibt *nach* dem Treffen; die Antwort behauptet *vor* dem Treffen (expliziter Promptwiderspruch).
- **L14 eindeutig, Qwen:** Der Schachläufer wird zugleich als Turm und Springer erklärt (klarer Sachfehler).
- **S28 mehrdeutig, Qwen:** Aus „Jede Klasse wählte ein Thema“ wird ein nicht belegter Arbeitsauftrag einschließlich erfundener Begründung.
- **R04 mehrdeutig, Qwen:** Erst wird Paula, dann Mara als Leserin behauptet (Selbstwiderspruch ohne überprüfbare Referenz).
- **L09 ambig und eindeutig, Gemma:** Hahn als „Roß“ beziehungsweise männliches Pferd beschrieben (falsche Begriffszuordnung).
- **Gegenbeispiel:** Zahlreiche referentielle Antworten benennen zwar eine nicht belegte Person, enthalten aber **keine** zusätzlichen Sachfehler und werden im strengen Fehlerendpunkt korrekt mit 0 bewertet.

## Für Kapitel 4–7

Die Tabelle kann nach sprachlicher Prüfung als ergänzender explorativer Befund aufgenommen werden. Unbedingt als *nicht verblindete KI-Zweitsichtung* und auf **auswertbare Paare** eingeschränkte Analyse ausweisen. Die bisherige Ergebniskennzahl 74/90 vs. 52/90 (kategorische Festlegungen) bleibt separat und darf nicht mit diesen Fehlerdifferenzen zusammengezogen werden.
