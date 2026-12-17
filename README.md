# Startup-Agenten

21 KI-Gründer entwickeln eigenständig je ein Startup, ein Superagent bewertet sie,
gibt Anweisungen und erstellt ein Live-Ranking mit Fortschritt bis zum Launch.

## So funktioniert es

Die Agenten laufen über das **Claude-Abo** (geplante Claude-Code-Sitzungen), nicht über
die kostenpflichtige API. Alle 5 Stunden startet automatisch eine **Sitzung** (siehe
[RUNBOOK.md](RUNBOOK.md)):

1. `run_round.py prepare` wählt ein Paket von 3 Gründern (wer am längsten nicht dran war) und schreibt
   für jeden ein Briefing. Eine Sitzung arbeitet Paket für Paket, bis jeder Gründer einmal dran war, und nutzt so das 5-Stunden-Fenster des Abos aus.
2. Claude bearbeitet jedes Briefing in der Rolle des jeweiligen Gründers. Vor jedem Gründer
   wird die Live-Aktivität ins Dashboard gepusht.
3. Claude bewertet als Superagent: Phase freigeben oder überarbeiten lassen, Anweisung für
   den nächsten Lauf, Pivot bei hoffnungslosen Ideen, Teilwerte für das Ranking
   (70 % Bewertung, 30 % Fortschritt).
4. `run_round.py apply` speichert alles, das Ergebnis wird ins Repo gepusht und das
   Dashboard (`docs/`, GitHub Pages) zeigt den neuen Stand.

### Phasen bis zum Launch

| # | Phase | Fortschritt nach Freigabe |
|---|-------|---------------------------|
| 1 | Einarbeitung & Expertise (Recherche, Experten-Dossier) | 14 % |
| 2 | Idee & Problem (der Gründer entscheidet selbst) | 29 % |
| 3 | Marktanalyse & Wettbewerb | 43 % |
| 4 | Geschäftsmodell & Preise | 57 % |
| 5 | Pitch | 71 % |
| 6 | MVP & Landingpage (echte HTML-Seite) | 86 % |
| 7 | Go-to-Market & Launch-Plan | 100 % = launchbereit |

Danach ist ein Mensch dran: Gewerbe, Impressum, Zahlungen, echtes Produkt.

## Kosten

Keine zusätzlichen Kosten: Die Läufe verbrauchen Kontingent des Claude-Abos. Ist das
Kontingent erschöpft, bricht ein Lauf ab und die fehlenden Gründer kommen beim nächsten
Lauf zuerst dran. Die Batchgröße steht in `engine/config.py` (`BATCH_SIZE`).

## Lokal ausprobieren

```bash
pip install pydantic
python run_round.py prepare   # Briefings in work/briefings/
python run_round.py status    # aktuelles Ranking
```

## Struktur

- `engine/config.py` – Phasen und Batchgröße
- `engine/founders.py` – die 21 Gründer
- `engine/founder.py` – Arbeit eines Gründers an einer Phase
- `engine/superagent.py` – Bewertung, Anweisungen, Ranking
- `run_round.py` – prepare / review / apply / status
- `RUNBOOK.md` – Ablauf eines Laufs für Claude
- `state/state.json` – Gedächtnis zwischen den Runden
- `startups/<id>/` – alle Arbeitsergebnisse als Markdown
- `docs/` – Dashboard und Landingpages (GitHub Pages)
