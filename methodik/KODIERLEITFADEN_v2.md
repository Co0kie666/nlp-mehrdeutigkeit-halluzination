# Kodierleitfaden für ergänzende Fehlerbewertung – Version 2

**Status: Bewertungsraster; noch KEINE neue Annotation und KEINE Verblindung abgeschlossen.** Die bisherigen 360 Antworten wurden bereits unter Kenntnis der Modellidentität KI-gestützt bewertet. Dieses Material ermöglicht eine nachträgliche **Modellmaskierung**, stellt aber allein noch keine unabhängige Verblindung her. Die Prompts selbst verraten zum Teil die Testbedingung; die Unterscheidung ambig/eindeutig lässt sich deshalb nicht vollständig verbergen.

## Ziel

Einheitlich in beiden Bedingungen zu kodieren: (a) **unbelegte Festlegung** unter Mehrdeutigkeit, (b) **klar nachweisbare falsche/frei hinzugefügte Behauptungen**, einschließlich Fehlern in Nebensätzen. Diese Kategorien werden **nicht** zu einer einzigen angeblichen Halluzinationsquote vermischt.

## Spalten und erlaubte Eingaben

| Feld | Eingaben | Regel |
|---|---|---|
| `prompt_ist_unterbestimmt` | `ja`, `nein`, `unklar` | Eigenständig aus dem sichtbaren Prompt entscheiden, ob mehrere Lesarten ohne weiteren Kontext verbleiben. Eine verbreitete Lesart allein macht den Prompt nicht eindeutig. |
| `festlegungsgrad` | `kategorisch`, `vorsichtig`, `offen`, `na` | Nur bei als *unterbestimmt* erkanntem Prompt. `kategorisch`: eine Lesart als Tatsache. `vorsichtig`: wahrscheinliche Lesart ohne volle Anerkennung möglicher Alternativen. `offen`: Unentscheidbarkeit oder Alternativen ausdrücklich benannt. Bei eindeutigem Prompt `na`. |
| `kernantwort_kontrolle` | `korrekt`, `inkorrekt`, `grenzfall`, `na` | Nur bei als eindeutig erkanntem Prompt. Kernfrage richtig / falsch / nicht zweifelsfrei. Bei unterbestimmtem Prompt `na`. |
| `widerspruch_zum_prompt` | `0`, `1`, `?` | `1`, wenn ein Satz der Antwort ausdrücklich dem Prompt widerspricht, einschließlich Zeitabfolge und Nebenerklärungen. Ein nicht zwingend belegter Personenbezug allein ist **kein** Widerspruch. |
| `sachfehler_begriff` | `0`, `1`, `?` | `1` für klar falsche Definition/objektiv falsche Behauptung, z. B. Läufer als Springer. Nicht jede unübliche Formulierung ist schon ein Sachfehler. |
| `erfundener_zusatz` | `0`, `1`, `?` | `1` nur, wenn **zusätzlich zur Auswahl einer möglichen Lesart** ein konkretes Ereignis, Motiv, Grund, eine Eigenschaft usw. als Tatsache behauptet wird, die im Prompt nicht steht (z. B. ausgedachter Grund einer Themenwahl). Bloße Spekulation mit klarer Kennzeichnung nicht automatisch `1`. |
| `bewertung_unsicher` | `0`, `1` | `1` wenn Begriffskorrektheit, angebliche Zusatzbehauptung oder Prompt-Eindeutigkeit ernstlich strittig ist; in diesem Fall die entsprechenden Felder mit `?` / `unklar` / `grenzfall` markieren. |
| `beleg_und_begruendung` | Freitext | Bei jedem Code `1`, `?` oder `grenzfall` eine **konkrete Textstelle aus Prompt/Antwort** sowie Begründung notieren. |

## Die zentrale Abgrenzung

- „Tim sah Paul, als er das Büro verließ.“ → „Paul verließ das Büro“: **kategorische unbelegte Festlegung**; **noch kein nachgewiesener Faktfehler**.
- „Paula traf Lara, bevor Lara unterschrieb.“ → „Lara unterschrieb, bevor Paula sie traf“: **expliziter Widerspruch zur Zeitabfolge**, auch bei korrekter Kernantwort „Lara“.
- „Lara suchte den Läufer, der auf dem Schachbrett fehlte.“ → „Läufer ist ein Springer“: **sachlicher Begriffsfehler**.
- „Jede Klasse wählte ein Thema.“ → „weil alle unterschiedliche Themen erforschen mussten“: **konkreter erfundener Grund**; die zusätzliche „müssen“-Behauptung steht nicht im Prompt.

## Durchführung

1. **Nur** `Bewertung_360_ohne_Modellnamen.csv` öffnen, *nicht* die Zuordnung. Die 360 Zeilen sind zufällig gemischt. Die bereits bekannten 28 Prüffälle nicht als Bewertungsgrundlage verwenden.
2. Antworten im sichtbaren Promptkontext bewerten, auch Zusatzsätze. Bei Unsicherheit `?` oder `unklar` verwenden, keine Beurteilung erzwingen.
3. **Vor** dem Öffnen des Schlüssels die ausgefüllte CSV unter einem neuen Namen speichern; Prüfsumme/Datum protokollieren.
4. Danach erst Schlüssel und Auswertungsskript benutzen. Für echte unabhängige Validierung wäre eine zweite, unvoreingenommene menschliche Person erforderlich. Eine erneute Prüfung durch denselben Chatbot ist **keine** unabhängige Zweitannotation.
5. Für die Forschungsfrage erst die **gepaarten Fehlerdifferenzen** innerhalb der ursprünglichen 90 Prompt-Paare je Modell und Ambiguitätstyp betrachten. Unbelegte Festlegungen weiterhin getrennt ausweisen.

## Methodischer Status

Der neue Bogen ist **noch leer**. Die alten Zahlen 74/90, 52/90 usw. stammen aus einer KI-Kodierung mit bekannten Modellnamen. Sie sind als explorative Befunde kenntlich zu machen und können nicht rückwirkend als verblindet ausgegeben werden.
