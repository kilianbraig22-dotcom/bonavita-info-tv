# Info-TV: offene Punkte

Gemeinsame Liste von Prüf-Agent (trägt ein, kontrolliert) und Klär-Agent (klärt, korrigiert). Neu seit 18.12.2026; ältere Einträge stehen noch im Dokument `claude/info-tv-offene-punkte.md` im Projekt „Praxis“.

Format je Eintrag: `- JJJJ-MM-TT · Fundort · Beobachtung` (Klär-Agent ergänzt: Quelle, Commit, Änderung).

## Offen
- 2027-01-02 · mitmachen.js, Muskelkarte auf der Mitmach-Folie (beide TVs) · Bei der Rückansicht liegt die Beschriftung „Rückseite“ auf den Füßen der Figur (Vorderansicht in Ordnung, dort endet die Figur höher). Lesbar, aber unsauber; Screenshot: 2.1., Aufgabe „Hinterer Deltamuskel“. Nicht selbst geändert, weil `mitmachen.js` nicht zu den Dateien des Prüf-Agenten gehört. Vorschlag: nur den Abstand der Beschriftung anpassen (`.mm .mmb small`, `bottom:-6px` → etwa `-34px`) und prüfen, dass sie nicht in den Schneehügel ragt.

## Zur Prüfung

## Erledigt
- 2026-12-21 · content.json, Mitmachen 22.12., Schätzfrage „Wie viele Haare verliert ein Mensch pro Tag ungefähr?“ · Erklärung sagt, Haare „fallen am Ende ihrer Wachstumsphase aus“. Fachlich fallen sie am Ende der Ruhephase (Telogen) aus, nicht der Wachstumsphase (Anagen). Vorschlag: „Das ist normal: Haare wachsen in Zyklen, fallen am Ende ihrer Ruhephase aus und wachsen nach.“ → **Geklärt 2026-12-21:** Befund stimmt, Haare fallen am Ende der Ruhephase (Telogen) aus; „50 bis 100“ pro Tag ist richtig. Quelle: pharmazeutische-zeitung.de/alopezie-hat-viele-ausloeser-155101. Commit 51a33c7. Änderung: „Wachstumsphase“ → „Ruhephase“, sonst nichts. → **Geprüft 2026-12-22 (Prüf-Agent):** Beleg nachvollzogen, Check grün, Anzeige auf beiden TVs in Ordnung.

## Braucht Kilian
