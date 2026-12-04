# Quiz-Agent (täglich früh)

Ziel: Jeden Tag ein neues Quiz mit 8 Fragen auf dem Info-TV. Je Frage 10 Sekunden Bedenkzeit (Balken und Countdown), danach leuchtet die richtige Antwort und eine kurze Erklärung erscheint. Das Quiz läuft als eine Folie von rund 2,5 Minuten.

## Vorgehen
1. `git pull`. `agents/README.md`, `training/content.json` und `agents/quiz-archiv.md` lesen (Archiv fehlt = anlegen). Heutiges Datum (Europe/Berlin) bestimmen.
2. Quiz für **heute** und **morgen** schreiben, falls noch kein Eintrag dafür existiert (Vorrat für den Fall, dass ein Lauf ausfällt). Abgelaufene Quiz-Einträge (`bis` vor heute) entfernen.
3. Eintrag in `aktionen` je Tag, genau dieses Format:
   `{"von":"JJJJ-MM-TT","bis":"JJJJ-MM-TT","kicker":"Quiz des Tages","title":"Quiz des Tages","text":"Acht Fragen, je 10 Sekunden Zeit.","sec":137,"lime":false,"quiz":[{"k":"Medizin","f":"Frage?","o":["A","B","C"],"r":1,"e":"Erklärung."}, …]}`
   - Genau 8 Fragen. Kategorien `k`: `Medizin`, `Ernährung` oder `Training` (Trainingslehre). Mindestens je 2 Fragen aus jeder Kategorie, Reihenfolge gemischt.
   - `f` höchstens 110 Zeichen, `o` 2 bis 3 Antworten mit höchstens 40 Zeichen, `r` ist der Index der richtigen Antwort (0 beginnt). Richtige Antwort nicht immer an gleicher Stelle.
   - `e` Erklärung höchstens 200 Zeichen, sachlich, ein bis zwei Sätze.
4. Inhaltliche Regeln:
   - Leicht bis mittel, für Gäste einer Physiotherapie- und Trainingspraxis verständlich. Nur allgemein anerkanntes Wissen, Zahlen nur, wenn sie sicher stimmen (im Zweifel Frage umbauen).
   - Keine Diagnosen, keine Heilversprechen, keine Therapie- oder Dosierungsempfehlungen, keine Produktwerbung.
   - Sie-Form. Deutsch, kurz, freundlich.
   - **Nie** Aufwärmen/Warm-up als Thema (Wunsch von Kilian).
   - Keine Wiederholung: Jede Frage in `agents/quiz-archiv.md` eintragen (eine Zeile `JJJJ-MM-TT Kategorie: Frage`) und vor dem Schreiben prüfen, dass das Thema in den letzten 60 Tagen nicht dran war.
5. `python3 tools/check.py` bis grün (bekannte Hinweise ignorieren: Motto-Überlauf bei den Testtagen, Netzwerk-/Tunnelfehler). `git pull --rebase`, Commit „Quiz <Datum>“ (mit Attribution), push.
6. Eine Zeile in `agents/log.md`: Datum, „Quiz“, Themen der 8 Fragen.

## Grenzen
Nur `training/content.json` (nur Quiz-Einträge in `aktionen`), `agents/quiz-archiv.md` und `agents/log.md`. Das Design der Quiz-Folie ändert dieser Agent nicht.
