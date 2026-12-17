"""Führt eine Arbeitsrunde aus: alle aktiven Gründer arbeiten, dann bewertet der Superagent.

Aufruf:  python run_round.py            (eine Runde)
         python run_round.py --dry-run  (ohne API, prüft nur den Ablauf)
"""
import argparse
from concurrent.futures import ThreadPoolExecutor

from engine import config, dashboard, founder, superagent
from engine.llm import LLM, BudgetExceeded
from engine.state import State, new_startup, now_iso, progress_pct

MAX_PIVOTS_PER_ROUND = 3
# Reserve, damit der Superagent nach den Gründern immer noch bewerten kann.
SUPERAGENT_RESERVE_USD = config.MAX_COST_PER_CALL_USD[config.SUPERAGENT_MODEL]


def run_founders(llm, state):
    active = [s for s in state.startups if s["status"] == "aktiv"]
    results = {}

    def job(s):
        phase = config.PHASES[s["phase_index"]]
        s["current_activity"] = f"Arbeitet an: {phase['name']}"
        return s["id"], founder.work(llm, s)

    # Budget für den Superagent reservieren
    llm.state.budget["spent_usd"] += SUPERAGENT_RESERVE_USD
    try:
        with ThreadPoolExecutor(max_workers=5) as pool:
            for fid, res in pool.map(lambda s: _safe(job, s), active):
                if res:
                    results[fid] = res
    finally:
        llm.state.budget["spent_usd"] -= SUPERAGENT_RESERVE_USD
    return results


def _safe(job, s):
    try:
        return job(s)
    except BudgetExceeded as e:
        s["current_activity"] = "Pausiert: Monatsbudget erreicht"
        print(f"  {s['id']}: {e}")
        return s["id"], None


def apply_evaluation(state, evaluation, results):
    by_id = {s["id"]: s for s in state.startups}
    pivots = 0
    for review in evaluation.reviews:
        s = by_id.get(review.id)
        if not s:
            continue
        s["scores"] = review.scores.model_dump()
        s["score"] = superagent.total_score(review.scores)
        s["feedback"] = review.feedback
        s["directive"] = review.directive
        res = results.get(s["id"])
        if s["status"] != "aktiv":
            continue

        if review.pivot and pivots < MAX_PIVOTS_PER_ROUND and s["phase_index"] < 4:
            pivots += 1
            fresh = new_startup(s["id"], s["founder"], s["background"], s["field"])
            fresh["pivots"] = s["pivots"] + 1
            fresh["history"] = s["history"] + [
                {"round": state.data["round"], "event": f"Pivot: '{s['startup_name']}' verworfen"}
            ]
            fresh["directive"] = review.directive
            fresh["feedback"] = review.feedback
            fresh["current_activity"] = "Pivot: sucht eine neue Idee"
            state.log(f"{s['founder']}: Pivot, '{s['startup_name']}' wird verworfen")
            s.clear()
            s.update(fresh)
            continue

        if res and review.approve_phase:
            phase = config.PHASES[s["phase_index"]]
            s["summaries"][phase["key"]] = res["summary"]
            s["history"].append({"round": state.data["round"], "event": f"Phase freigegeben: {phase['name']}"})
            s["phase_index"] += 1
            s["attempts"] = 0
            if s["phase_index"] >= config.NUM_PHASES:
                s["status"] = "launchbereit"
                s["current_activity"] = "Launchbereit: wartet auf menschliche Umsetzung"
                state.log(f"{s['startup_name']} ist launchbereit!")
            else:
                s["current_activity"] = res["next_activity"]
        elif res:
            phase = config.PHASES[s["phase_index"]]
            s["current_activity"] = f"Überarbeitet: {phase['name']}"
            s["history"].append({"round": state.data["round"], "event": f"Überarbeitung nötig: {phase['name']}"})

    # Ranking: 70 % Bewertung, 30 % Fortschritt
    def combined(s):
        return 0.7 * (s["score"] or 0) + 0.3 * progress_pct(s)

    for rank, s in enumerate(sorted(state.startups, key=combined, reverse=True), start=1):
        s["rank"] = rank

    state.data["superagent"] = {
        "summary": evaluation.portfolio_summary,
        "directives": evaluation.directives,
        "updated_at": now_iso(),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    state = State.load()
    state.data["round"] += 1
    state.log(f"Runde {state.data['round']} startet")
    dashboard.export(state, running=True)

    if args.dry_run:
        state.log("Probelauf ohne API-Aufrufe beendet")
        dashboard.export(state)
        return

    llm = LLM(state)
    results = run_founders(llm, state)
    state.log(f"{len(results)} Gründer haben ein Ergebnis abgegeben")
    dashboard.export(state, running=True)

    try:
        evaluation = superagent.evaluate(llm, state, results)
    except BudgetExceeded as e:
        evaluation = None
        state.log(str(e))
    if evaluation:
        apply_evaluation(state, evaluation, results)
        state.log("Superagent hat bewertet und das Ranking aktualisiert")
    else:
        state.log("Keine Bewertung in dieser Runde; die Phase wird nächste Runde neu bearbeitet")

    state.save()
    dashboard.export(state)
    print(f"Kosten diesen Monat: {state.budget['spent_usd']:.2f} USD")


if __name__ == "__main__":
    main()
