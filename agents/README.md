# Agenten für den Info-TV (training/show.html)

Alle laufen als geplante Aufgaben in Claude. Reihenfolge der Sicherheit:
1. Inhalte (Text) stehen nur in `training/content.json`. Der Redakteur ändert NUR diese Datei.
2. Vor jedem Veröffentlichen läuft `python3 tools/check.py`. Bei Fehler: nichts pushen.
3. Design-Änderungen macht der Design-Agent selbstständig und pusht sie direkt auf `main`, nur nach grünem Check (Netzwerk-Sperren der Agent-Umgebung ausgenommen). Keine Freigabe nötig.
4. Zurück zum alten Stand: `git revert <commit>` und pushen.

| Agent | Wann | Datei | Darf auf main pushen? |
|---|---|---|---|
| Wochen-Redakteur | sonntags | redakteur.md | ja, nur content.json, nur nach grünem Check |
| Design-Agent | täglich | design.md | ja, nur Design, nur nach grünem Check |
| Wochenbericht | sonntags, nach dem Redakteur | bericht.md | nur lesen, Nachricht an Kilian |
| Feiertags-Agent | am 25. jeden Monats | feiertag.md | ja, nur `aktionen` in content.json, nur nach grünem Check |
| Prüf-Agent (unabhängiger Check) | täglich 5:51 und 22:51 | waechter.md | ja: Korrekturen an Texten und Darstellungsfehlern, Reverts von Agent-Commits; nur nach grünem Check |
| Saison-Vorbereiter | am 1. jeden Monats | saison.md | ja, nur `agents/saison/` |
| Wetter-Tipps | täglich früh | wetter.md | ja, nur Wetter-Tipp in content.json, nur nach grünem Check |
| Quiz-Agent | täglich früh | quiz.md | ja, nur Quiz-Einträge in content.json und quiz-archiv.md, nur nach grünem Check |

Design-Fehler im Check: Agenten verwerfen nichts, sondern tragen den Fehler in `agents/design-anfragen.md` ein; der Design-Agent behebt ihn selbstständig, die wartenden Inhalte (z. B. `quiz-wartend.json`) gehen danach live.

Gemeinsame Regeln: Du-/Sie-Form: die Gäste werden gesiezt. Deutsch, kurz, freundlich, kein Heilversprechen.
`tools/check.py` ist das Prüfwerkzeug. Die Entscheidung, ob eine Agent-Änderung stehen bleibt, trifft der unabhängige Prüf-Agent (waechter.md); er korrigiert Fehler selbst, nimmt kaputte Agent-Commits zurück und startet sich nach einer Korrektur einmal neu. Kilian muss nichts prüfen.


## Themen, die nie vorkommen dürfen
- Alles rund ums Aufwärmen (Warm-up, „erst aufwärmen“, Aufwärmübungen): auf ausdrücklichen Wunsch von Kilian weglassen, in Fakten, Sprüchen, Aktionen, Quiz, Wetter-Tipps und Kaminmomenten.

## Von Kilian vorgegebene Einträge
Einträge mit Kicker „Hinweis“ oder „Öffnungszeiten“ stammen direkt von Kilian (Zettel am Empfang). Kein Agent ändert, ersetzt oder dupliziert sie. Der Feiertags-Agent darf die Öffnungszeiten-Folie nicht um eigene Schließzeiten ergänzen.
