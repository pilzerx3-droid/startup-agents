# Runbook: eine Sitzung der Startup-Agenten

Diese Anleitung befolgt Claude in jeder geplanten Sitzung. Die Agenten laufen über das
Claude-Abo; es gibt keinen API-Key und keine API-Kosten.

**Ziel einer Sitzung:** das 5-Stunden-Nutzungsfenster des Abos möglichst voll ausnutzen.
Arbeite deshalb Pakete von 3 Gründern (Schritte 1 bis 6) nacheinander ab, so lange, bis
**jeder aktive Gründer einmal dran war** (bei 21 Gründern also 7 Pakete). Nach jedem Paket
ist alles gespeichert und gepusht; endet die Sitzung wegen des Limits, geht höchstens das
laufende Paket verloren und es wird in der nächsten Sitzung zuerst erledigt.
Gründlichkeit geht vor Tempo: lieber tiefer recherchieren als Schritte abkürzen.

**Vertiefung:** Sind alle Startups launchbereit, bearbeiten sie reihum Vertiefungsaufgaben
(Kundengespräche vorbereiten, Rechtstexte, Finanzplan und Förderung, Landingpage verbessern,
Markt-Update, Marketing-Inhalte). Der Ablauf ist derselbe; das Briefing nennt die Aufgabe.
Der Fortschritt bleibt bei 100 %, der Score kann sich ändern. Keine Pivots in der Vertiefung.

0. Einmal zu Beginn der Sitzung: `pip install -q pydantic` (falls nötig), dann
   `python run_round.py session-start`.
1. `python run_round.py prepare`. Meldet es **SITZUNG FERTIG**, weiter mit Schritt 8. Sonst
   committen und pushen, damit das Dashboard den Start des Laufs zeigt.
   - Meldet es einen offenen Lauf, wurde der letzte nicht abgeschlossen: direkt mit Schritt 2
     für die Gründer weitermachen, deren `work/results/<id>.json` noch fehlt.
2. **Gründer-Rolle:** Lies nacheinander jede Datei in `work/briefings/`. Versetze dich ganz in
   die beschriebene Person, bearbeite die Aufgabe gründlich und ehrlich und schreibe das
   Ergebnis als gültiges JSON nach `work/results/<id>.json`. Jeder Gründer arbeitet nur mit
   seinem eigenen Briefing; übernimm nichts von anderen Gründern.
   - **Gedanken live zeigen:** Halte pro Gründer 4 bis 6 echte Gedankenschritte fest, während
     du arbeitest, z. B.
     `python run_round.py think f06 liest "Studie Uni Bamberg zu Retourenkosten" https://...`,
     `python run_round.py think f06 denkt "Die Marge kleiner Shops ist das eigentliche Problem"`,
     `python run_round.py think f06 entscheidet "Zielgruppe: Shopify-Modehändler"`,
     `python run_round.py think f06 schreibt "Abschnitt Wettbewerb"`, zum Schluss `fertig`.
     Arten: liest, recherchiert, denkt, entscheidet, schreibt, bewertet, fertig. Nur echte
     Schritte festhalten, nichts erfinden. Nach jedem zweiten Gedanken pushen:
     `git add -A && git commit -qm "Live" && git push -q`.
   - Länge: `document_markdown` etwa 700 bis 1.200 Wörter, die Landingpage ein vollständiges,
     ansprechendes HTML-Dokument.
   - Recherche: mindestens 2 bis 3 Websuchen pro Gründer, wichtige Quellen auch öffnen und lesen.
   - Recherche im Web ist erlaubt und erwünscht, wenn sie die Analyse echter macht
     (z. B. echte Wettbewerber); Quellen dann im Dokument nennen.
3. `python run_round.py review`.
4. **Superagent-Rolle:** Lies `work/superagent.md`, bewerte streng wie ein Investor und
   schreibe `work/evaluation.json`. Halte pro bewertetem Startup einen Gedanken fest:
   `python run_round.py think superagent bewertet "<Startup>: <ein Satz Begründung>"`.
5. `python run_round.py apply`.
6. Committen und pushen:
   `git add -A && git commit -m "Lauf <Nummer>" && git push`
7. Zurück zu Schritt 1 für das nächste Paket.
8. Kurze Abschlussmeldung: wie viele Pakete geschafft wurden, was freigegeben wurde, Top 3
   des Rankings.

Reicht das Kontingent nicht für alle Gründer, trotzdem `review` und `apply` ausführen: fehlende
Abgaben werden übersprungen und kommen beim nächsten Lauf zuerst dran.
