# Runbook: ein Lauf der Startup-Agenten

Diese Anleitung befolgt Claude in jeder geplanten Sitzung. Die Agenten laufen über das
Claude-Abo; es gibt keinen API-Key und keine API-Kosten.

1. `pip install -q pydantic` (falls nötig), dann `python run_round.py prepare`, danach
   committen und pushen, damit das Dashboard den Start des Laufs zeigt.
   - Meldet es einen offenen Lauf, wurde der letzte nicht abgeschlossen: direkt mit Schritt 2
     für die Gründer weitermachen, deren `work/results/<id>.json` noch fehlt.
2. **Gründer-Rolle:** Lies nacheinander jede Datei in `work/briefings/`. Vor jedem Gründer
   die Live-Aktivität setzen und pushen, damit das Dashboard sie zeigt:
   `python run_round.py mark <id> "<was er gerade tut>" && git add -A && git commit -qm "Live: <id>" && git push -q` Versetze dich ganz in
   die beschriebene Person, bearbeite die Aufgabe gründlich und ehrlich und schreibe das
   Ergebnis als gültiges JSON nach `work/results/<id>.json`. Jeder Gründer arbeitet nur mit
   seinem eigenen Briefing; übernimm nichts von anderen Gründern.
   - Länge: `document_markdown` etwa 400 bis 900 Wörter, die Landingpage ein vollständiges,
     schlichtes HTML-Dokument. Nicht ausufern, damit das Abo-Kontingent reicht.
   - Recherche im Web ist erlaubt und erwünscht, wenn sie die Analyse echter macht
     (z. B. echte Wettbewerber); Quellen dann im Dokument nennen.
3. `python run_round.py review`.
4. **Superagent-Rolle:** Lies `work/superagent.md`, bewerte streng wie ein Investor und
   schreibe `work/evaluation.json`.
5. `python run_round.py apply`.
6. Committen und pushen:
   `git add -A && git commit -m "Lauf <Nummer>" && git push`
7. Kurze Abschlussmeldung: welche Startups bearbeitet wurden, was freigegeben wurde, Top 3
   des Rankings.

Reicht das Kontingent nicht für alle Gründer, trotzdem `review` und `apply` ausführen: fehlende
Abgaben werden übersprungen und kommen beim nächsten Lauf zuerst dran.
