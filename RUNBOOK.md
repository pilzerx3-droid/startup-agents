# Runbook: ein Lauf der Startup-Agenten

Diese Anleitung befolgt Claude in jeder geplanten Sitzung. Die Agenten laufen über das
Claude-Abo; es gibt keinen API-Key und keine API-Kosten.

1. `pip install -q pydantic` (falls nötig), dann `python run_round.py prepare`, danach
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
   - Länge: `document_markdown` etwa 400 bis 900 Wörter, die Landingpage ein vollständiges,
     schlichtes HTML-Dokument. Nicht ausufern, damit das Abo-Kontingent reicht.
   - Recherche im Web ist erlaubt und erwünscht, wenn sie die Analyse echter macht
     (z. B. echte Wettbewerber); Quellen dann im Dokument nennen.
3. `python run_round.py review`.
4. **Superagent-Rolle:** Lies `work/superagent.md`, bewerte streng wie ein Investor und
   schreibe `work/evaluation.json`. Halte pro bewertetem Startup einen Gedanken fest:
   `python run_round.py think superagent bewertet "<Startup>: <ein Satz Begründung>"`.
5. `python run_round.py apply`.
6. Committen und pushen:
   `git add -A && git commit -m "Lauf <Nummer>" && git push`
7. Kurze Abschlussmeldung: welche Startups bearbeitet wurden, was freigegeben wurde, Top 3
   des Rankings.

Reicht das Kontingent nicht für alle Gründer, trotzdem `review` und `apply` ausführen: fehlende
Abgaben werden übersprungen und kommen beim nächsten Lauf zuerst dran.
