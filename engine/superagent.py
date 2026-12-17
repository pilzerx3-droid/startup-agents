"""Der Superagent bewertet alle Startups, gibt Anweisungen und erstellt das Ranking."""
import json

from pydantic import BaseModel, Field

from . import config
from .state import progress_pct


class Scores(BaseModel):
    problem: int = Field(description="0-10: Wie echt und dringend ist das Problem?")
    markt: int = Field(description="0-10: Marktgröße und Zahlungsbereitschaft")
    umsetzbarkeit: int = Field(description="0-10: Mit wenig Kapital und kleinem Team machbar?")
    geschaeftsmodell: int = Field(description="0-10: Tragfähigkeit von Preisen und Unit Economics")
    qualitaet: int = Field(description="0-10: Qualität und Ehrlichkeit der bisherigen Arbeit")


class StartupReview(BaseModel):
    id: str
    approve_phase: bool = Field(description="True, wenn das Ergebnis der aktuellen Phase gut genug ist")
    feedback: str = Field(description="Konkretes Feedback zum Ergebnis dieser Runde")
    directive: str = Field(description="Klare Anweisung für die nächste Runde")
    pivot: bool = Field(description="True nur, wenn die Idee hoffnungslos schwach ist und neu begonnen werden soll")
    scores: Scores


class Evaluation(BaseModel):
    portfolio_summary: str = Field(description="Lage des gesamten Portfolios in 3-5 Sätzen")
    directives: list[str] = Field(description="Bis zu 5 übergreifende Anweisungen an alle Gründer")
    reviews: list[StartupReview]


SYSTEM = """Du bist der Superagent eines Inkubators mit 21 KI-Gründern. Dein Ziel: möglichst
schnell echte, marktfähige Startups hervorbringen, die mit sehr wenig Kapital in Deutschland
starten können. Bewerte streng aber fair wie ein erfahrener Investor. Gib eine Phase nur frei,
wenn das Ergebnis konkret und brauchbar ist. Empfiehl einen Pivot nur bei klar hoffnungslosen
Ideen (höchstens 3 pro Lauf). Antworte auf Deutsch."""


def briefing(state, batch_ids, round_results):
    """Aufgabe für Claude in der Rolle des Superagents: bewertet die Gründer dieses Laufs."""
    items = []
    for s in state.startups:
        phase = config.PHASES[min(s["phase_index"], config.NUM_PHASES - 1)]
        item = {
            "id": s["id"],
            "gruender": f"{s['founder']} ({s['field']})",
            "startup": s["startup_name"],
            "one_liner": s["one_liner"],
            "status": s["status"],
            "fortschritt_prozent": progress_pct(s),
            "score": s["score"],
        }
        if s["id"] in batch_ids:
            r = round_results.get(s["id"])
            item.update({
                "zu_bewerten": True,
                "aktuelle_phase": phase["name"],
                "versuche_in_phase": s["attempts"],
                "freigegebene_phasen": s["summaries"],
                "ergebnis_dieses_laufs": r and {"kurzfassung": r["summary"], "auszug": r["excerpt"]},
            })
        items.append(item)
    return (
        SYSTEM
        + f"\n\nLauf {state.data['round']}. Bewerte genau die Startups mit 'zu_bewerten': true "
        f"({', '.join(sorted(batch_ids))}); die übrigen dienen nur als Vergleich für die "
        "Portfolio-Zusammenfassung. Fehlt 'ergebnis_dieses_laufs', setze approve_phase auf false.\n\n"
        + json.dumps(items, ensure_ascii=False, indent=1)
    )


def total_score(scores: Scores):
    raw = scores.problem + scores.markt + scores.umsetzbarkeit + scores.geschaeftsmodell + scores.qualitaet
    return round(raw * 2)  # 0-100
