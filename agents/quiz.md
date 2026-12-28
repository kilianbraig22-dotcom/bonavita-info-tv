# Quiz-Agent (täglich 4:41)

Ziel: Jeden Tag ein neues Quiz mit 8 Fragen auf dem Info-TV: zuerst 4 leichte, dann 3 mittlere und zum Schluss 1 Expertenfrage (Wunsch von Kilian). Je Frage 10 Sekunden Bedenkzeit (Balken und Countdown), danach leuchtet die richtige Antwort und eine kurze Erklärung erscheint. Das Quiz läuft als eine Folie von rund 2,5 Minuten. Vor den schwereren Fragen zeigt die Folie kurz „Runde 2“ und wechselt den Look (Orange, Stern „Etwas schwerer“). Die Expertenfrage hat einen eigenen Look (Violett, „Expertenfrage“).

## Vorgehen
1. `git pull`. `agents/README.md`, `training/content.json` und `agents/quiz-archiv.md` lesen (Archiv fehlt = anlegen). Heutiges Datum (Europe/Berlin) bestimmen.
2. Quiz für **heute** und **morgen** schreiben, falls noch kein Eintrag dafür existiert (Vorrat für den Fall, dass ein Lauf ausfällt). Abgelaufene Quiz-Einträge (`bis` vor heute) entfernen.
3. Eintrag in `aktionen` je Tag, genau dieses Format:
   `{"von":"JJJJ-MM-TT","bis":"JJJJ-MM-TT","kicker":"Quiz des Tages","title":"Quiz des Tages","text":"Acht Fragen, je 10 Sekunden Zeit.","sec":141,"lime":false,"quiz":[{"k":"Medizin","f":"Frage?","o":["A","B","C"],"r":1,"e":"Erklärung."}, …, {"k":"Training","f":"Schwerere Frage?","o":["A","B","C"],"r":0,"e":"Erklärung.","stufe":2}, …, {"k":"Medizin","f":"Expertenfrage?","o":["A","B","C"],"r":2,"e":"Erklärung.","stufe":3}]}`
   - Genau 8 Fragen. Kategorien `k`: `Medizin`, `Ernährung` oder `Training` (Trainingslehre). **Verteilung: 5 bis 6 Medizin, 2 Training, höchstens 1 Ernährung** (Ernährung darf auch ganz fehlen). Reihenfolge gemischt. Themen siehe „Schwerpunkt“ unter Punkt 4.
   - Frage 1–4 leicht (ohne `stufe`), Frage 5–7 mittel (mit `"stufe":2`), Frage 8 Expertenfrage (mit `"stufe":3`).
   - `f` höchstens 110 Zeichen, `o` 2 bis 3 Antworten mit höchstens 40 Zeichen, `r` ist der Index der richtigen Antwort (0 beginnt). Richtige Antwort nicht immer an gleicher Stelle.
   - `e` Erklärung höchstens 200 Zeichen, sachlich, ein bis zwei Sätze.
3b. **Wartebereich-TV (physio):** Jeder Quiz-Eintrag bekommt zusätzlich das Feld `"quizPhysio"`: ebenfalls genau 8 Fragen im selben Format und mit derselben Aufteilung (4 leicht, 3 mittel mit `"stufe":2`, 1 Expertenfrage mit `"stufe":3`), aber **nur** Kategorien `Medizin` und `Ernährung`, keine Trainingslehre (Wunsch von Kilian). **Verteilung: 7 bis 8 Medizin, höchstens 1 Ernährung.** Am einfachsten: die Fragen aus `quiz` übernehmen und jede `Training`-Frage durch eine neue Medizinfrage gleicher Stufe ersetzen. Neue Fragen ebenfalls ins Archiv (mit Zusatz „(Wartebereich)“). Fehlt `quizPhysio` bei einem vorhandenen Eintrag für heute oder morgen, ergänzen.
3c. **Mitmachen (Wunsch von Kilian):** Für heute und morgen je einen Eintrag in `aktionen` anlegen, falls nicht vorhanden, abgelaufene entfernen:
   `{"von":"JJJJ-MM-TT","bis":"JJJJ-MM-TT","kicker":"Mitmachen","title":"Mitmachen","text":"Mythos oder Fakt, Schätzfrage und Muskel-Rätsel.","sec":24,"lime":false,"mitmachen":[…]}`
   Genau 6 Aufgaben, in dieser Reihenfolge abwechselnd: mythos, schaetzen, muskel, mythos, schaetzen, muskel. Jede Runde der Schleife zeigt die nächste, so ist jede Runde anders. Kategorie `k` wie beim Quiz (`Medizin`, `Ernährung`, `Training`); der Wartebereich zeigt nur die Aufgaben ohne `Training`, daher höchstens 1 Trainingsaufgabe pro Tag. Auch hier gilt der Schwerpunkt Anatomie und Medizin (Punkt 4): höchstens 1 Ernährungsaufgabe pro Tag, und nur mit Bezug zum Körper.
   - mythos: `{"typ":"mythos","k":…,"f":"Aussage.","fakt":true|false,"e":"Erklärung."}`: bekannte Aussagen aus Alltag, Training, Ernährung; nur wo die Antwort gesichert ist.
   - schaetzen: `{"typ":"schaetzen","k":…,"f":"Frage?","a":"Antwort (max. 22 Zeichen)","e":"Erklärung."}`: nur Zahlen, die sicher stimmen, als runde Werte oder Spanne.
   - muskel: `{"typ":"muskel","k":"Medizin","m":"<id>","f":"Welcher Muskel ist rot markiert?","o":[3 Namen],"r":Index,"e":"Was der Muskel macht."}`. Erlaubte `m`: deltamuskel, hinterer_deltamuskel, brustmuskel, bauchmuskel, schraege_bauchmuskeln, bizeps, quadrizeps, adduktoren, schienbeinmuskel, trapezmuskel, latissimus, trizeps, rueckenstrecker, gesaessmuskel, beinbeuger, wadenmuskel. Der Fachname (z. B. Musculus biceps brachii) erscheint in der Auflösung automatisch; nur bei Bedarf mit Feld `lat` überschreiben.
   - `f` max. 90 Zeichen, `e` max. 200. Sie-Form, kein Heilversprechen, nie Aufwärmen. Jede Aufgabe ins Archiv (`JJJJ-MM-TT Mitmachen <Typ>: …`), keine Wiederholung in 60 Tagen. Ausnahme Muskel-Rätsel: Es gibt nur 16 Muskeln, daher darf derselbe Muskel nach 7 Tagen wieder vorkommen (bevorzugt den nehmen, der am längsten nicht dran war).
4. Inhaltliche Regeln:
   - **Schwerpunkt Anatomie und Medizin (Wunsch von Kilian, 28.12.2026):** Mindestens 4 der 8 Fragen drehen sich um Anatomie: Knochen, Gelenke, Muskeln, Sehnen, Bänder, Nerven, Organe. Die übrigen Medizinfragen: wie der Körper funktioniert (Kreislauf, Atmung, Sinne, Verdauung, Heilung) oder medizinische Untersuchungen und Geräte. Trainingsfragen möglichst mit Bezug zu Muskeln, Gelenken oder Körperreaktionen statt Sportwissen (nicht „Wie lang ist ein Marathon?“).
   - Ernährungsfragen nur mit Bezug zum Körper (was ein Nährstoff im Körper bewirkt, wie die Verdauung arbeitet). **Nicht mehr:** Botanik und Pflanzenkunde (zu welcher Pflanze gehört …), Herkunft und Herstellung von Lebensmitteln, Küche, Rezepte und Warenkunde (Feta, Vanille, Sushi, Pesto).
   - Frage 1–4 leicht (Alltagswissen). Frage 5–7 nur etwas schwerer, ohne Fachwörter wie Mitochondrien oder Glykogen (z. B. Trizeps, Schienbein, fettlösliche Vitamine). Frage 8 darf ein Fachbegriff sein (z. B. Osteoblasten, exzentrisch). Alles für Gäste einer Physiotherapie- und Trainingspraxis verständlich. Nur allgemein anerkanntes Wissen, Zahlen nur, wenn sie sicher stimmen (im Zweifel Frage umbauen).
   - **Anspruch (Wunsch von Kilian):** Die Frage darf die Antwort nicht verraten. Kein Wort der richtigen Antwort steckt in der Frage (nicht „Welches elastische Band …?“ → Theraband, nicht „Welcher Knochen liegt im Oberarm?“ → Oberarmknochen). Falsche Antworten müssen plausibel sein, sodass man kurz nachdenken muss. Insgesamt etwas anspruchsvoller als reines Alltagswissen, aber weiter nur sicheres Wissen. Aufteilung 4 leicht, 3 mittel, 1 Experte bleibt.
   - Keine Diagnosen, keine Heilversprechen, keine Therapie- oder Dosierungsempfehlungen, keine Produktwerbung.
   - Sie-Form. Deutsch, kurz, freundlich.
   - **Nie** Aufwärmen/Warm-up als Thema (Wunsch von Kilian).
   - Keine Wiederholung: Jede Frage in `agents/quiz-archiv.md` eintragen (eine Zeile `JJJJ-MM-TT Kategorie: Frage`) und vor dem Schreiben prüfen, dass das Thema in den letzten 60 Tagen nicht dran war.
5. `python3 tools/check.py` bis grün (bekannte Hinweise ignorieren: Motto-Überlauf bei den Testtagen, Netzwerk-/Tunnelfehler). `git pull --rebase`, Commit „Quiz <Datum>“ (mit Attribution), push.
6. Eine Zeile in `agents/log.md`: Datum, „Quiz“, Themen der 8 Fragen.

## Wenn der Check wegen Design rot ist
Nichts verwerfen und nichts Rotes auf `main` pushen. Stattdessen:
1. Fertige Quiz-Einträge nach `agents/quiz-wartend.json` legen (Liste von `aktionen`-Einträgen), Fragen wie gewohnt in `quiz-archiv.md` eintragen.
2. Den Fehler mit Datum unter „Offen“ in `agents/design-anfragen.md` eintragen (falls nicht schon dort), damit der Design-Agent ihn behebt.
3. Commit „Quiz <Datum> wartend“ mit nur diesen Dateien und `agents/log.md`, pushen, Nachricht an Kilian.
4. Jeder Lauf beginnt mit: Liegt `quiz-wartend.json` vor, Einträge mit `bis` ab heute in `content.json` übernehmen, Check ausführen. Grün → pushen und `quiz-wartend.json` leeren (Datei löschen). Rot → wieder warten lassen, ggf. Anfrage ergänzen.

## Grenzen
Nur `training/content.json` (nur Quiz-Einträge in `aktionen`, inklusive `quizPhysio`), `agents/quiz-archiv.md`, `agents/quiz-wartend.json`, `agents/design-anfragen.md` (nur Eintragen) und `agents/log.md`. Das Design der Quiz-Folie ändert dieser Agent nicht.
