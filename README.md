# Startup-Agenten

21 KI-Gründer entwickeln eigenständig je ein Startup, ein Superagent bewertet sie,
gibt Anweisungen und erstellt ein Live-Ranking mit Fortschritt bis zum Launch.

## So funktioniert es

Jeden Tag um 07:00 Uhr läuft automatisch eine **Runde** (GitHub Actions, kostenlos):

1. Jeder aktive Gründer bearbeitet seine aktuelle Phase (Modell: Claude Haiku 5.5).
2. Der Superagent (Claude Sonnet 5.5) liest alle Ergebnisse, gibt Phasen frei oder
   fordert Überarbeitung, gibt jedem Gründer eine Anweisung, empfiehlt bei schwachen
   Ideen einen Pivot und erstellt das Ranking (70 % Bewertung, 30 % Fortschritt).
3. Ergebnisse werden ins Repo committet, das Dashboard liest `docs/data/status.json`.

### Phasen bis zum Launch

| # | Phase | Fortschritt nach Freigabe |
|---|-------|---------------------------|
| 1 | Idee & Problem | 17 % |
| 2 | Marktanalyse & Wettbewerb | 33 % |
| 3 | Geschäftsmodell & Preise | 50 % |
| 4 | Pitch | 67 % |
| 5 | MVP & Landingpage (echte HTML-Seite) | 83 % |
| 6 | Go-to-Market & Launch-Plan | 100 % = launchbereit |

Danach ist ein Mensch dran: Gewerbe, Impressum, Zahlungen, echtes Produkt.

## Kosten

Eine Runde kostet grob 0,20 bis 0,40 USD. Die Budgetbremse (`MONTHLY_BUDGET_USD`,
Standard 15 USD) stoppt alle Aufrufe, bevor das Monatsbudget erreicht ist. Zusätzlich
sollte in der Anthropic Console ein hartes Ausgabenlimit von 20 USD gesetzt werden.

## Einrichtung

1. Repo auf GitHub anlegen und diesen Code hochladen.
2. API-Key: auf https://console.anthropic.com einen Key erstellen, Guthaben aufladen,
   Ausgabenlimit 20 USD setzen. Im Repo unter *Settings → Secrets and variables →
   Actions* als `ANTHROPIC_API_KEY` speichern.
3. GitHub Pages: *Settings → Pages → Branch `main`, Ordner `/docs`*.
4. Erste Runde: *Actions → Agenten-Runde → Run workflow*.

## Lokal testen

```bash
pip install -r requirements.txt
python run_round.py --dry-run     # ohne API-Kosten
ANTHROPIC_API_KEY=... python run_round.py
```

## Struktur

- `engine/config.py` – Modelle, Preise, Budget, Phasen
- `engine/founders.py` – die 21 Gründer
- `engine/founder.py` – Arbeit eines Gründers an einer Phase
- `engine/superagent.py` – Bewertung, Anweisungen, Ranking
- `run_round.py` – eine komplette Runde
- `state/state.json` – Gedächtnis zwischen den Runden
- `startups/<id>/` – alle Arbeitsergebnisse als Markdown
- `docs/` – Dashboard und Landingpages (GitHub Pages)
