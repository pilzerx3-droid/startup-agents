"""Speichert den Zustand aller Startups zwischen den Runden (state/state.json)."""
import datetime as dt
import json
import os

from . import config
from .founders import FOUNDERS


def now_iso():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def current_month():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m")


def new_startup(fid, name, background, field):
    return {
        "id": fid,
        "founder": name,
        "background": background,
        "field": field,
        "startup_name": None,
        "one_liner": None,
        "phase_index": 0,  # Index der Phase, an der gerade gearbeitet wird
        "attempts": 0,  # Versuche in der aktuellen Phase
        "status": "aktiv",  # aktiv | launchbereit
        "pivots": 0,
        "current_activity": "Wartet auf die erste Runde",
        "summaries": {},  # Phase-Key -> Kurzfassung des freigegebenen Ergebnisses
        "score": None,
        "rank": None,
        "scores": {},
        "directive": None,  # letzte Anweisung des Superagents
        "feedback": None,
        "landing_page": None,
        "history": [],
        "last_round": None,  # letzter Lauf, in dem der Gründer gearbeitet hat
    }


class State:
    def __init__(self, data):
        self.data = data

    @classmethod
    def load(cls):
        if os.path.exists(config.STATE_FILE):
            with open(config.STATE_FILE, encoding="utf-8") as f:
                data = json.load(f)
        else:
            data = {
                "round": 0,
                "created_at": now_iso(),
                "usage": {"month": current_month(), "runs": 0, "founder_tasks": 0},
                "startups": [new_startup(*f) for f in FOUNDERS],
                "superagent": {"summary": None, "directives": [], "updated_at": None},
                "log": [],
            }
        # Neuer Monat -> Zähler zurücksetzen
        if data["usage"]["month"] != current_month():
            data["usage"] = {"month": current_month(), "runs": 0, "founder_tasks": 0}
        return cls(data)

    @property
    def usage(self):
        return self.data["usage"]

    @property
    def startups(self):
        return self.data["startups"]

    def log(self, text):
        self.data["log"].append({"time": now_iso(), "text": text})
        self.data["log"] = self.data["log"][-200:]
        print(text)

    def save(self):
        os.makedirs(os.path.dirname(config.STATE_FILE), exist_ok=True)
        with open(config.STATE_FILE, "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)


def progress_pct(startup):
    """Fortschritt bis Launch in Prozent: freigegebene Phasen / alle Phasen."""
    done = sum(1 for p in config.PHASES if p["key"] in startup["summaries"])
    return round(100 * done / config.NUM_PHASES)
