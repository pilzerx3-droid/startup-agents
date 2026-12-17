"""Steuert einen Lauf der Startup-Agenten. Claude (über das Claude-Abo) übernimmt dabei
nacheinander die Rollen der Gründer und des Superagents; dieses Skript bereitet die
Aufgaben vor, prüft die Ergebnisse und pflegt Zustand, Ranking und Dashboard.

Ablauf eines Laufs (siehe RUNBOOK.md):
  python run_round.py prepare   -> wählt die Gründer dieses Laufs, schreibt work/briefings/<id>.md
  (Claude schreibt work/results/<id>.json für jeden Gründer)
  python run_round.py review    -> prüft die Ergebnisse, schreibt work/superagent.md
  (Claude schreibt work/evaluation.json als Superagent)
  python run_round.py apply     -> speichert alles, aktualisiert Ranking und Dashboard
"""
import json
import os
import shutil
import sys

from pydantic import ValidationError

from engine import config, dashboard, founder, superagent
from engine.state import State, new_startup, now_iso, progress_pct

MAX_PIVOTS_PER_RUN = 3
BATCH_FILE = os.path.join(config.WORK_DIR, "batch.json")
RESULTS_DIR = os.path.join(config.WORK_DIR, "results")
BRIEFINGS_DIR = os.path.join(config.WORK_DIR, "briefings")
EVALUATION_FILE = os.path.join(config.WORK_DIR, "evaluation.json")
SUPERAGENT_BRIEFING = os.path.join(config.WORK_DIR, "superagent.md")


def schema_text(model):
    return json.dumps(model.model_json_schema(), ensure_ascii=False, indent=1)


def working_statuses(state):
    """Solange es aktive Gründer gibt, arbeiten nur sie. Sind alle launchbereit, vertiefen sie."""
    if any(s["status"] == "aktiv" for s in state.startups):
        return ("aktiv",)
    return ("launchbereit",)


def pick_batch(state):
    start = state.data.get("session_start_round")
    active = [
        s for s in state.startups
        if s["status"] in working_statuses(state) and (start is None or (s["last_round"] or 0) <= start)
    ]
    # Wer am längsten nicht dran war, kommt zuerst.
    active.sort(key=lambda s: (s["last_round"] is not None, s["last_round"] or 0, s["id"]))
    return active[: config.BATCH_SIZE]


def prepare():
    if os.path.exists(BATCH_FILE):
        sys.exit("Es gibt schon einen offenen Lauf (work/batch.json). Erst 'apply' ausführen.")
    state = State.load()
    if state.data.get("batch"):
        # Die letzte Sitzung wurde mitten im Paket beendet (z. B. Nutzungslimit).
        state.log(f"Unterbrochenes Paket {', '.join(state.data['batch'])} wird neu gestartet")
    batch = pick_batch(state)
    if not batch:
        if state.startups:
            print("SITZUNG FERTIG: Jeder aktive Gründer war in dieser Sitzung einmal dran.")
            return
        state.log("Keine aktiven Startups mehr: alle sind launchbereit.")
        state.save()
        dashboard.export(state)
        return
    state.data["round"] += 1
    state.data["batch"] = [s["id"] for s in batch]
    os.makedirs(BRIEFINGS_DIR, exist_ok=True)
    os.makedirs(RESULTS_DIR, exist_ok=True)
    for s in batch:
        phase = config.current_phase(s)
        s["current_activity"] = f"Arbeitet an: {phase['name']}"
        schema = founder.schema_for(s)
        with open(os.path.join(BRIEFINGS_DIR, f"{s['id']}.md"), "w", encoding="utf-8") as f:
            f.write(
                f"# Briefing für {s['founder']} ({s['id']})\n\n{founder.briefing(s)}\n\n"
                f"## Abgabe\nSchreibe dein Ergebnis als JSON nach `work/results/{s['id']}.json`, "
                f"passend zu diesem Schema:\n\n```json\n{schema_text(schema)}\n```\n"
            )
    with open(BATCH_FILE, "w", encoding="utf-8") as f:
        json.dump({"round": state.data["round"], "ids": state.data["batch"]}, f)
    state.log(f"Lauf {state.data['round']} startet mit {', '.join(s['founder'] for s in batch)}")
    state.save()
    dashboard.export(state, running=True)
    print("Briefings:", ", ".join(f"work/briefings/{s['id']}.md" for s in batch))


def load_batch():
    if not os.path.exists(BATCH_FILE):
        sys.exit("Kein offener Lauf. Zuerst 'prepare' ausführen.")
    with open(BATCH_FILE, encoding="utf-8") as f:
        return json.load(f)


def load_results(state, ids):
    """Liest und prüft work/results/<id>.json. Gibt {id: PhaseResult} zurück."""
    by_id = {s["id"]: s for s in state.startups}
    results, problems = {}, []
    for fid in ids:
        path = os.path.join(RESULTS_DIR, f"{fid}.json")
        if not os.path.exists(path):
            problems.append(f"{fid}: keine Abgabe")
            continue
        schema = founder.schema_for(by_id[fid])
        try:
            with open(path, encoding="utf-8") as f:
                results[fid] = schema.model_validate(json.load(f))
        except (ValidationError, json.JSONDecodeError) as e:
            problems.append(f"{fid}: ungültig ({str(e).splitlines()[0]})")
    return results, problems


def preview(result):
    return {"summary": result.summary, "excerpt": result.document_markdown[:2500]}


def review():
    batch = load_batch()
    state = State.load()
    results, problems = load_results(state, batch["ids"])
    for p in problems:
        print("WARNUNG:", p)
    text = superagent.briefing(state, set(batch["ids"]), {k: preview(v) for k, v in results.items()})
    with open(SUPERAGENT_BRIEFING, "w", encoding="utf-8") as f:
        f.write(
            f"# Briefing für den Superagent\n\n{text}\n\n## Abgabe\n"
            "Schreibe deine Bewertung als JSON nach `work/evaluation.json`, passend zu diesem "
            f"Schema (genau eine Bewertung pro id dieses Laufs):\n\n```json\n"
            f"{schema_text(superagent.Evaluation)}\n```\n"
        )
    print(f"{len(results)} gültige Ergebnisse. Superagent-Briefing: work/superagent.md")


def apply_evaluation(state, evaluation, results, batch_ids):
    by_id = {s["id"]: s for s in state.startups}
    pivots = 0
    for review_item in evaluation.reviews:
        s = by_id.get(review_item.id)
        if not s or s["id"] not in batch_ids or s["status"] not in ("aktiv", "launchbereit"):
            continue
        s["scores"] = review_item.scores.model_dump()
        s["score"] = superagent.total_score(review_item.scores)
        s["feedback"] = review_item.feedback
        s["directive"] = review_item.directive
        res = results.get(s["id"])

        if review_item.pivot and pivots < MAX_PIVOTS_PER_RUN and s["phase_index"] < 5:
            pivots += 1
            fresh = new_startup(s["id"], s["founder"], s["background"], s["field"])
            # Das Experten-Dossier bleibt gültig: Neustart in der Ideenphase.
            first_key = config.PHASES[0]["key"]
            if s["phase_index"] > 0 and first_key in s.get("summaries", {}):
                fresh["phase_index"] = 1
                fresh["summaries"] = {first_key: s["summaries"][first_key]}
                fresh["startup_name"] = "Arbeitstitel: neue Idee"
            fresh.update({
                "pivots": s["pivots"] + 1,
                "history": s["history"] + [
                    {"round": state.data["round"], "event": f"Pivot: '{s['startup_name']}' verworfen"}
                ],
                "directive": review_item.directive,
                "feedback": review_item.feedback,
                "current_activity": "Pivot: sucht eine neue Idee",
                "last_round": state.data["round"],
            })
            state.log(f"{s['founder']}: Pivot, '{s['startup_name']}' wird verworfen")
            s.clear()
            s.update(fresh)
            continue

        phase = config.current_phase(s)
        if res and review_item.approve_phase and s["status"] == "launchbereit":
            s["summaries"][phase["key"]] = res["summary"]
            s["history"].append({"round": state.data["round"], "event": f"Vertiefung freigegeben: {phase['name']}"})
            s["deepen_index"] = s.get("deepen_index", 0) + 1
            s["attempts"] = 0
            s["current_activity"] = res["next_activity"]
        elif res and review_item.approve_phase:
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
            s["current_activity"] = f"Überarbeitet: {phase['name']}"
            s["history"].append({"round": state.data["round"], "event": f"Überarbeitung nötig: {phase['name']}"})

    # Ranking über alle: 70 % Bewertung, 30 % Fortschritt
    def combined(s):
        return 0.7 * (s["score"] or 0) + 0.3 * progress_pct(s)

    for rank, s in enumerate(sorted(state.startups, key=combined, reverse=True), start=1):
        s["rank"] = rank

    state.data["superagent"] = {
        "summary": evaluation.portfolio_summary,
        "directives": evaluation.directives,
        "updated_at": now_iso(),
    }


def apply():
    batch = load_batch()
    state = State.load()
    ids = set(batch["ids"])
    parsed, problems = load_results(state, batch["ids"])
    for p in problems:
        state.log(f"Warnung: {p}")

    evaluation = None
    if os.path.exists(EVALUATION_FILE):
        try:
            with open(EVALUATION_FILE, encoding="utf-8") as f:
                evaluation = superagent.Evaluation.model_validate(json.load(f))
        except (ValidationError, json.JSONDecodeError) as e:
            state.log(f"Warnung: Bewertung ungültig ({str(e).splitlines()[0]})")

    by_id = {s["id"]: s for s in state.startups}
    stored = {fid: founder.store(by_id[fid], res) for fid, res in parsed.items()}
    for fid in ids:
        by_id[fid]["last_round"] = state.data["round"]
        if fid not in stored:
            by_id[fid]["current_activity"] = "Keine Abgabe in diesem Lauf"

    if evaluation:
        apply_evaluation(state, evaluation, stored, ids)
        state.log("Superagent hat bewertet und das Ranking aktualisiert")
    else:
        for fid in stored:
            by_id[fid]["current_activity"] = "Wartet auf Bewertung im nächsten Lauf"
        state.log("Keine Bewertung in diesem Lauf; die Phase wird beim nächsten Mal neu bearbeitet")

    state.usage["runs"] += 1
    state.usage["founder_tasks"] += len(stored)
    state.data["batch"] = []
    state.save()
    dashboard.export(state)
    shutil.rmtree(config.WORK_DIR, ignore_errors=True)
    print(f"Lauf {state.data['round']} gespeichert: {len(stored)} Ergebnisse.")


def session_start():
    """Markiert den Beginn einer Sitzung: ab jetzt kommt jeder aktive Gründer einmal dran."""
    state = State.load()
    state.data["session_start_round"] = state.data["round"]
    if state.data.get("batch"):
        # Unterbrochenes Paket der letzten Sitzung: diese Gründer zählen als noch nicht dran.
        for s in state.startups:
            if s["id"] in state.data["batch"]:
                s["last_round"] = min(s["last_round"] or 0, state.data["round"])
    state.save()
    statuses = working_statuses(state)
    active = sum(s["status"] in statuses for s in state.startups)
    mode = "aktive Gründer" if statuses == ("aktiv",) else "launchbereite Gründer in der Vertiefung"
    print(f"Sitzung beginnt nach Lauf {state.data['round']}: {active} {mode}.")


def mark(fid, text):
    """Setzt die Live-Aktivität eines Gründers (für das Dashboard), z. B. während der Arbeit."""
    state = State.load()
    for s in state.startups:
        if s["id"] == fid:
            s["current_activity"] = text
            state.log(f"{s['founder']}: {text}")
    state.save()
    dashboard.export(state, running=True)


THOUGHT_KINDS = {"liest", "recherchiert", "denkt", "entscheidet", "schreibt", "bewertet", "fertig"}


def think(who, kind, text, source=None):
    """Hängt einen Gedankenschritt an (für das Live-Dashboard)."""
    if kind not in THOUGHT_KINDS:
        sys.exit(f"Unbekannte Art '{kind}'. Erlaubt: {', '.join(sorted(THOUGHT_KINDS))}")
    state = State.load()
    entry = {"time": now_iso(), "who": who, "kind": kind, "text": text}
    if source and source.startswith("https://"):
        entry["source"] = source
    thoughts = state.data.setdefault("thoughts", [])
    thoughts.append(entry)
    state.data["thoughts"] = thoughts[-200:]
    for s in state.startups:
        if s["id"] == who:
            s["current_activity"] = f"{kind}: {text}"
    state.save()
    dashboard.export(state, running=True)


def status():
    state = State.load()
    dashboard.export(state)
    for s in sorted(state.startups, key=lambda x: x["rank"] or 99):
        print(f"{s['rank'] or '-':>2} {s['founder']:<8} {s['startup_name'] or '(noch keine Idee)':<30} "
              f"{progress_pct(s):>3}% {s['status']}")


COMMANDS = {"session-start": session_start, "prepare": prepare, "review": review,
            "apply": apply, "status": status}

if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "mark":
        mark(sys.argv[2], sys.argv[3])
    elif len(sys.argv) in (5, 6) and sys.argv[1] == "think":
        think(*sys.argv[2:])
    elif len(sys.argv) == 2 and sys.argv[1] in COMMANDS:
        COMMANDS[sys.argv[1]]()
    else:
        sys.exit(f"Aufruf: python run_round.py [{'|'.join(COMMANDS)}] | mark <id> <Text> "
                 "| think <id|superagent> <art> <Text> [https-Quelle]")
