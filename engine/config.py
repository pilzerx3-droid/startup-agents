"""Zentrale Einstellungen: Modelle, Budget, Phasen."""
import os

# Modelle: Gründer arbeiten mit dem günstigen Haiku, der Superagent mit Sonnet.
FOUNDER_MODEL = os.environ.get("FOUNDER_MODEL", "claude-haiku-5-5")
SUPERAGENT_MODEL = os.environ.get("SUPERAGENT_MODEL", "claude-sonnet-5-5")

# Preise in USD pro 1 Mio. Tokens (input, output). Stand: Dezember 2026.
PRICES = {
    "claude-haiku-5-5": (0.10, 0.50),
    "claude-sonnet-5-5": (2.00, 10.00),
    "claude-opus-5-5": (4.00, 20.00),
}

# Budget pro Kalendermonat. Bewusst unter 20 $, damit Puffer bleibt.
MONTHLY_BUDGET_USD = float(os.environ.get("MONTHLY_BUDGET_USD", "15"))
# Geschätzte Höchstkosten eines einzelnen Aufrufs; vor jedem Aufruf geprüft.
MAX_COST_PER_CALL_USD = {FOUNDER_MODEL: 0.02, SUPERAGENT_MODEL: 0.40}

# Phasen bis zum Launch. Jede freigegebene Phase bringt gleich viel Fortschritt.
PHASES = [
    {
        "key": "idee",
        "name": "Idee & Problem",
        "task": "Finde ein konkretes, echtes Problem einer klar umrissenen Zielgruppe und eine "
        "Startup-Idee, die es löst. Beschreibe Problem, Zielgruppe, Lösung, warum jetzt, und "
        "warum du als kleines Team das umsetzen kannst. Die Idee muss mit sehr wenig Kapital "
        "startbar sein (Software, Service oder digitales Produkt bevorzugt).",
    },
    {
        "key": "markt",
        "name": "Marktanalyse & Wettbewerb",
        "task": "Schätze Marktgröße (TAM/SAM/SOM mit nachvollziehbarer Rechnung), nenne echte "
        "Wettbewerber und Alternativen, und beschreibe deine Differenzierung. Kennzeichne "
        "Annahmen klar als Annahmen.",
    },
    {
        "key": "modell",
        "name": "Geschäftsmodell & Preise",
        "task": "Lege Erlösmodell, Preise, Kostenstruktur und Unit Economics (CAC, LTV, "
        "Marge) fest. Rechne ein einfaches 12-Monats-Szenario.",
    },
    {
        "key": "pitch",
        "name": "Pitch",
        "task": "Schreibe einen 60-Sekunden-Elevator-Pitch und die Gliederung eines Pitch-Decks "
        "mit 10 Folien (Titel und Kernaussage je Folie).",
    },
    {
        "key": "mvp",
        "name": "MVP & Landingpage",
        "task": "Spezifiziere das kleinste marktfähige Produkt (Kernfunktionen, was bewusst "
        "fehlt, Tech-Stack, Aufwand). Erstelle zusätzlich eine vollständige, ansprechende "
        "Landingpage als einzelne HTML-Datei mit eingebettetem CSS, mit Headline, Nutzen, "
        "Preisen und einer Warteliste (Formular-Aktion '#'). Keine externen Bilder.",
    },
    {
        "key": "launch",
        "name": "Go-to-Market & Launch-Plan",
        "task": "Plane die ersten 90 Tage nach Launch: Kanäle, erste 100 Kunden, Kennzahlen, "
        "rechtliche To-dos (Gewerbe, Impressum, DSGVO, AGB) und eine Checkliste, was ein "
        "Mensch noch erledigen muss.",
    },
]

NUM_PHASES = len(PHASES)
LANDING_PHASE = "mvp"

# Pfade
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE_FILE = os.path.join(ROOT, "state", "state.json")
STARTUP_DIR = os.path.join(ROOT, "startups")
DASHBOARD_JSON = os.path.join(ROOT, "docs", "data", "status.json")
LANDING_DIR = os.path.join(ROOT, "docs", "startups")
