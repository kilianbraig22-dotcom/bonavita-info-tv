# Agenten für den Info-TV

Alle laufen als geplante Aufgaben im Claude-Projekt „Info tv“, jede in einer frischen Sitzung, zu **festen Uhrzeiten**. Kein Agent startet einen anderen Agenten (keine Ketten, kein `fire_trigger`).

## Sicherheit
1. Texte stehen in `training/content.json`. Öffnungszeiten und Schließtage für **beide** TVs stehen nur in `zeiten.json` (pflegt nur Kilian; kein Agent erfindet oder ändert Zeiten). Daraus zeigen beide TVs automatisch die Folie „Demnächst geschlossen“ (nächste 14 Tage).
2. Vor jedem Veröffentlichen läuft `python3 tools/check.py`. Bei Fehler: nichts pushen.
3. Jeder Agent ändert nur die Dateien, die in seiner .md unter „Grenzen“ stehen. Vor dem Push immer `git pull --rebase`.
4. Zurück zum alten Stand: `git revert <commit>` und pushen.

## Zeitplan (Europe/Berlin)
| Agent | Wann | Datei | Darf auf main pushen? |
|---|---|---|---|
| Quiz-Agent | täglich 4:41 | quiz.md | ja, nur Quiz- und Mitmach-Einträge, nach grünem Check |
| Wetter-Tipps | täglich 5:23 | wetter.md | ja, nur Wetter-Tipp, nach grünem Check |
| Design-Agent | Mo, Mi, Fr 5:07 | design.md | ja, nur Design, nach grünem Check |
| Prüf-Agent | täglich 5:51 und 22:51 | waechter.md | ja: Texte, Darstellungsfehler, Reverts von Agent-Commits |
| Klär-Agent | täglich 6:21 und 23:21 | klaer.md | ja: belegte Korrekturen, nach grünem Check |
| Wochen-Redakteur mit Wochenbericht | sonntags 20:07 | redakteur.md | ja, nur content.json |
| Feiertags-Agent | am 25. jeden Monats 18:17 | feiertag.md | ja, nur `aktionen` |
| Saison-Vorbereiter | am 1. jeden Monats 17:41 | saison.md | ja, nur `agents/saison/` |

Die Zeiten liegen bewusst auseinander, damit nie zwei Agenten gleichzeitig dieselbe Datei bearbeiten.

## Offene Punkte
`agents/offen.md` mit den Abschnitten „## Offen“, „## Zur Prüfung“, „## Erledigt“, „## Braucht Kilian“. Der Prüf-Agent trägt ein, der Klär-Agent klärt, der nächste Prüf-Lauf kontrolliert. Kilian wird nur bei „Braucht Kilian“ oder einem fehlgeschlagenen Lauf benachrichtigt.

## Commit-Namen (daran erkennt der Prüf-Agent Agent-Commits)
„Quiz …“, „Wetter-Tipp …“, „Design: …“, „Prüf-Agent: …“, „Klär-Agent: …“, „Redakteur KW…“, „Feiertage: …“, „Saison-Prompts …“. Alles andere gilt als Handarbeit von Kilian und wird nie zurückgenommen.

## Physio-TV (Wartebereich)
`physio/show.html` hat keine eigenen Inhalte aus `content.json`. Kein Agent ändert dort Texte; nur der Prüf-Agent darf Darstellungsfehler reparieren. Schließtage kommen automatisch aus `zeiten.json`.

## Design-Fehler im Check
Agenten verwerfen nichts, sondern tragen den Fehler in `agents/design-anfragen.md` ein; der Design-Agent behebt ihn beim nächsten Lauf, die wartenden Inhalte (z. B. `quiz-wartend.json`) gehen danach live.

## Gemeinsame Regeln
Gäste werden gesiezt. Deutsch, kurz, freundlich, kein Heilversprechen. Feiertage und Ferien nur Baden-Württemberg (nicht Schaffhausen/Schweiz).

## Themen, die nie vorkommen dürfen
- Alles rund ums Aufwärmen (Warm-up, „erst aufwärmen“, Aufwärmübungen): auf ausdrücklichen Wunsch von Kilian weglassen, in Fakten, Sprüchen, Aktionen, Quiz, Wetter-Tipps und Kaminmomenten.

## Von Kilian vorgegebene Einträge
Einträge mit Kicker „Hinweis“ oder „Öffnungszeiten“ in `content.json` und alle Werte in `zeiten.json` stammen direkt von Kilian (Zettel am Empfang). Kein Agent ändert, ersetzt oder dupliziert sie.
