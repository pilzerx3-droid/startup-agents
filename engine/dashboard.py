"""Schreibt docs/data/status.json, die Datenquelle für das Live-Dashboard."""
import json
import os

from . import config
from .state import now_iso, progress_pct


def export(state, running=False):
    startups = []
    for s in state.startups:
        idx = min(s["phase_index"], config.NUM_PHASES - 1)
        startups.append({
            "id": s["id"],
            "founder": s["founder"],
            "background": s["background"],
            "field": s["field"],
            "name": s["startup_name"],
            "one_liner": s["one_liner"],
            "status": s["status"],
            "phase_index": s["phase_index"],
            "phase_name": config.current_phase(s)["name"] if s["status"] == "launchbereit" else config.PHASES[idx]["name"],
            "deepen_count": s.get("deepen_index", 0),
            "progress_pct": progress_pct(s),
            "current_activity": s["current_activity"],
            "score": s["score"],
            "scores": s["scores"],
            "rank": s["rank"],
            "directive": s["directive"],
            "feedback": s["feedback"],
            "pivots": s["pivots"],
            "landing_page": s["landing_page"],
            "history": s["history"][-10:],
            "summaries": {
                p["name"]: s["summaries"][p["key"]] for p in config.PHASES + config.DEEPEN_PHASES if p["key"] in s["summaries"]
            },
        })
    startups.sort(key=lambda x: (x["rank"] is None, x["rank"] or 0))
    data = {
        "updated_at": now_iso(),
        "running": running,
        "round": state.data["round"],
        "phases": [p["name"] for p in config.PHASES],
        "usage": {**state.usage, "mode": "Claude-Abo", "batch_size": config.BATCH_SIZE},
        "batch": state.data.get("batch", []),
        "superagent": state.data["superagent"],
        "startups": startups,
        "log": state.data["log"][-30:],
        "thoughts": state.data.get("thoughts", [])[-80:],
    }
    os.makedirs(os.path.dirname(config.DASHBOARD_JSON), exist_ok=True)
    with open(config.DASHBOARD_JSON, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
