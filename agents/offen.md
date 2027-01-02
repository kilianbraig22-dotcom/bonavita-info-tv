# Info-TV: offene Punkte

Gemeinsame Liste von Prüf-Agent (trägt ein, kontrolliert) und Klär-Agent (klärt, korrigiert). Neu seit 18.12.2026; ältere Einträge stehen noch im Dokument `claude/info-tv-offene-punkte.md` im Projekt „Praxis“.

Format je Eintrag: `- JJJJ-MM-TT · Fundort · Beobachtung` (Klär-Agent ergänzt: Quelle, Commit, Änderung).

## Offen

## Zur Prüfung

## Erledigt
- 2026-12-21 · content.json, Mitmachen 22.12., Schätzfrage „Wie viele Haare verliert ein Mensch pro Tag ungefähr?“ · Erklärung sagt, Haare „fallen am Ende ihrer Wachstumsphase aus“. Fachlich fallen sie am Ende der Ruhephase (Telogen) aus, nicht der Wachstumsphase (Anagen). Vorschlag: „Das ist normal: Haare wachsen in Zyklen, fallen am Ende ihrer Ruhephase aus und wachsen nach.“ → **Geklärt 2026-12-21:** Befund stimmt, Haare fallen am Ende der Ruhephase (Telogen) aus; „50 bis 100“ pro Tag ist richtig. Quelle: pharmazeutische-zeitung.de/alopezie-hat-viele-ausloeser-155101. Commit 51a33c7. Änderung: „Wachstumsphase“ → „Ruhephase“, sonst nichts. → **Geprüft 2026-12-22 (Prüf-Agent):** Beleg nachvollzogen, Check grün, Anzeige auf beiden TVs in Ordnung.

## Braucht Kilian
- 2027-01-02 · mitmachen.js, Muskelkarte auf der Mitmach-Folie (beide TVs) · Bei der Rückansicht liegt die Beschriftung „Rückseite“ auf den Füßen der Figur (Vorderansicht in Ordnung, dort endet die Figur höher). Lesbar, aber unsauber; Screenshot: 2.1., Aufgabe „Hinterer Deltamuskel“. Nicht selbst geändert, weil `mitmachen.js` nicht zu den Dateien des Prüf-Agenten gehört. Vorschlag: nur den Abstand der Beschriftung anpassen (`.mm .mmb small`, `bottom:-6px` → etwa `-34px`) und prüfen, dass sie nicht in den Schneehügel ragt. → **Untersucht 2027-01-02 (Klär-Agent), nichts geändert:** Befund stimmt, Ursache ist aber eine andere: Die Rückansicht reicht in der Zeichnung bis y=220, der Zeichenbereich (`viewBox`) endet bei 202, deshalb sind die Füße abgeschnitten und enden hinter der Beschriftung (Vorderansicht bis 195,5). Der Vorschlag `-34px` hilft nicht: Auf dem Trainings-TV verschwindet die Beschriftung dann hinter dem Schnee. **Empfehlung:** in `body()` nur für die Rückseite `viewBox="-2 -2 104 224"` und `style="height:95%"` am `<svg>`, Beschriftung unverändert lassen. In einer Kopie auf beiden TVs angesehen (Aufgabe „Hinterer Deltamuskel“, Winterdeko): Figur vollständig, 24 px Abstand zur Beschriftung; `tools/check.py` dafür noch nicht gelaufen. **Frage:** Darf der Klär-Agent das in `mitmachen.js` ändern? Die Datei steht bei ihm und beim Prüf-Agenten nicht unter den erlaubten Dateien. Empfehlung: ja, `mitmachen.js` für reine Darstellungsfehler in `klaer.md` ergänzen.
