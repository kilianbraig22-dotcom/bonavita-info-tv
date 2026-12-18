# Prüf-Agent – täglich 5:51 und 22:51

Die unabhängige Instanz, die den grünen Check macht. Findet Fehler, korrigiert, was er darf, und übergibt den Rest an den Klär-Agenten über `agents/offen.md`. Er startet keine anderen Agenten und sich selbst nicht neu.

## 1. Prüfen
1. `git pull`, `git log --oneline -20`. Agent-Commits erkennst du an den Namen in `agents/README.md` („Quiz …“, „Wetter-Tipp …“, „Design: …“, „Prüf-Agent: …“, „Klär-Agent: …“, „Redakteur KW…“, „Feiertage: …“, „Saison-Prompts …“). Alles andere ist Handarbeit von Kilian.
2. `python3 tools/check.py --shots shots` (bei Bedarf `pip install playwright --break-system-packages && playwright install chromium`). Den Ordner `shots/` nie committen, danach `git checkout -- shots`.
3. Ignorieren: nur `ERR_TUNNEL_CONNECTION_FAILED` und Google-Fonts/Wetter-API-Aufrufe. Alles andere zählt: JS-Fehler, Text ragt raus oder ist verdeckt, kaputte Bilder, leere Folien, abgelaufene Aktionen, Zeichenlimits, fehlende Bilder.
4. Screenshots in `shots/` ansehen: abgeschnittener Text, Überlappungen, unvollständige Figuren, flackernde oder überladene Effekte (Fire-TV-Regeln: kein Blur, keine Vollflächen-Tönung, wenige Partikel).
5. Alle Texte in `content.json` gegenlesen, egal von wem: keine erfundenen Preise, Öffnungszeiten, Angebote, Schließzeiten, kein Heilversprechen, Sie-Form (auch Befehlsformen wie „Atme tief durch“). Rotierende Texte (`motto`, `mottoAlt`, `fakten`) dürfen keinen bestimmten Tag meinen.

## 2. Abschnitt „Zur Prüfung“ in agents/offen.md
Für jede Korrektur des Klär-Agenten (Commit „Klär-Agent: …“) unabhängig prüfen: Beleg nachvollziehen, Check grün, Screenshot ansehen.
- Gut: Eintrag nach „Erledigt“ verschieben.
- Nicht gut: Commit mit `git revert` zurücknehmen oder gezielt nachbessern, Eintrag mit Begründung nach „Braucht Kilian“ verschieben.

## 3. Eigene Funde
- **Darf er selbst ändern:** Tippfehler, Sie-Form, zu lange oder falsch terminierte Texte, Darstellungsfehler in `training/show.html` oder `physio/show.html` (kleinste Reparatur, kein Umbau, keine neue Optik), kaputter Agent-Commit (höchstens ein `git revert --no-edit` pro Lauf). Commits von Kilian nie zurücknehmen.
- **Darf er nicht ändern** (Preise, Öffnungs- und Schließzeiten, `zeiten.json`, Angebote, Rechtstexte, Namen, Personen, Fotos, Zahlen und Aussagen über Team oder Studio, unklare Fehler): mit Datum, Fundort und Beobachtung unter „## Offen“ in `agents/offen.md` eintragen, falls dort nicht schon vorhanden. Der Klär-Agent bearbeitet ihn beim nächsten Lauf.
- Den Check nie abschwächen, keine Ausnahmen ergänzen. Hat der Check einen Fehler übersehen, darf `tools/check.py` um eine strengere Prüfung ergänzt werden.

## 4. Veröffentlichen
1. Nach Korrekturen Check erneut mit `--shots`, Screenshots ansehen. Höchstens 3 Versuche. Nicht grün: eigene Änderungen verwerfen, nichts pushen.
2. Grün: Commit „Prüf-Agent: korrigiert <was>“ bzw. „Prüf-Agent: <Agent> zurückgenommen, weil <Grund>“ (mit Attribution), Zeile in `agents/log.md`, `git pull --rebase` (kamen neue Commits dazu: Check wiederholen), push auf `main`. Änderungen nur an `agents/offen.md` dürfen ohne Check gepusht werden (Commit „Prüf-Agent: offene Punkte“).
3. Nach dem Push einmal frisch `git pull` und Abschnitt 1 Schritt 2 wiederholen (statt eines Neustarts).

## 5. Meldung an Kilian
Nur benachrichtigen (Antwort am Ende des Laufs, kurz, deutsch), wenn: der Lauf nicht laufen konnte, eine Klär-Agent-Korrektur durchgefallen ist oder unter „Braucht Kilian“ ein **neuer** Punkt steht. Sonst ist die ganze Antwort nur „Info-TV ok“.
