"""Ein Gründer-Agent bearbeitet die aktuelle Phase seines Startups."""
import os

from pydantic import BaseModel, Field

from . import config


class PhaseResult(BaseModel):
    startup_name: str = Field(description="Name des Startups (kurz, merkbar); in der Einarbeitungsphase ein Arbeitstitel")
    one_liner: str = Field(description="Ein Satz: was das Startup für wen löst; in der Einarbeitungsphase dein Fokus")
    document_markdown: str = Field(description="Das vollständige Arbeitsergebnis dieser Phase in Markdown")
    summary: str = Field(description="Kurzfassung des Ergebnisses in höchstens 120 Wörtern")
    next_activity: str = Field(description="Ein Satz, woran du als Nächstes arbeitest")


class MvpPhaseResult(PhaseResult):
    landing_page_html: str = Field(description="Vollständige Landingpage als einzelnes HTML-Dokument mit eingebettetem CSS")


SYSTEM = """Du bist {founder}, Gründer:in eines jungen Startups. Hintergrund: {background}.
Dein Startfeld, in dem du dich zum Experten machst: {field}.
Welches Startup du baust, entscheidest du selbst auf Basis deiner Recherche.
Du arbeitest eigenständig daran, ein echtes, marktfähiges Startup aufzubauen, das mit sehr wenig
Kapital in Deutschland starten kann. Ein Superagent bewertet deine Arbeit und gibt dir Anweisungen;
befolge sie. Sei konkret, ehrlich und realistisch: keine erfundenen Studien oder Zahlen ohne
Kennzeichnung als Schätzung. Schreibe auf Deutsch."""


def build_prompt(startup):
    phase = config.current_phase(startup)
    parts = []
    if startup["startup_name"]:
        parts.append(f"Dein Startup: {startup['startup_name']} – {startup['one_liner']}")
    if startup["summaries"]:
        parts.append("Bisherige, freigegebene Ergebnisse:")
        for p in config.PHASES:
            if p["key"] in startup["summaries"]:
                parts.append(f"- {p['name']}: {startup['summaries'][p['key']]}")
        for p in config.DEEPEN_PHASES:
            if p["key"] in startup["summaries"]:
                parts.append(f"- {p['name']} (letzter Stand): {startup['summaries'][p['key']]}")
    if startup["directive"]:
        parts.append(f"Anweisung des Superagents: {startup['directive']}")
    if startup["feedback"] and startup["attempts"] > 0:
        parts.append(f"Feedback zu deinem letzten Versuch dieser Phase: {startup['feedback']}")
    parts.append(f"\nAktuelle Phase: {phase['name']}\nAufgabe: {phase['task']}")
    return "\n".join(parts)


def schema_for(startup):
    phase = config.current_phase(startup)
    landing = phase["key"] == config.LANDING_PHASE or phase.get("landing")
    return MvpPhaseResult if landing else PhaseResult


def briefing(startup):
    """Rollenbeschreibung und Aufgabe, die Claude in der Rolle des Gründers bearbeitet."""
    return SYSTEM.format(**startup) + "\n\n" + build_prompt(startup)


def store(startup, result):
    """Speichert ein Phasenergebnis und gibt die Daten für den Superagent zurück."""
    phase = config.current_phase(startup)
    folder = os.path.join(config.STARTUP_DIR, startup["id"])
    os.makedirs(folder, exist_ok=True)
    if startup.get("status") == "launchbereit":
        name = f"v{startup.get('deepen_index', 0) + 1:02d}-{phase['key'][2:]}.md"
    else:
        name = f"{startup['phase_index'] + 1:02d}-{phase['key']}.md"
    doc_path = os.path.join(folder, name)
    with open(doc_path, "w", encoding="utf-8") as f:
        f.write(f"# {result.startup_name}: {phase['name']}\n\n{result.document_markdown}\n")

    if isinstance(result, MvpPhaseResult) and result.landing_page_html.strip():
        landing_folder = os.path.join(config.LANDING_DIR, startup["id"])
        os.makedirs(landing_folder, exist_ok=True)
        with open(os.path.join(landing_folder, "index.html"), "w", encoding="utf-8") as f:
            f.write(result.landing_page_html)
        startup["landing_page"] = f"startups/{startup['id']}/"

    startup["startup_name"] = result.startup_name
    startup["one_liner"] = result.one_liner
    startup["attempts"] += 1
    return {
        "phase_key": phase["key"],
        "summary": result.summary,
        "excerpt": result.document_markdown[:2500],
        "next_activity": result.next_activity,
    }
