"""Zentrale Einstellungen: Phasen, Batchgröße, Pfade."""
import os

# Die Agenten laufen über das Claude-Abo (geplante Claude-Code-Sitzung), nicht über die API.
# Eine Sitzung arbeitet in kleinen Paketen (prepare -> Arbeit -> review -> apply) und speichert
# nach jedem Paket. So geht beim Erreichen des 5-Stunden-Limits höchstens ein Paket verloren.
BATCH_SIZE = int(os.environ.get("BATCH_SIZE", "3"))

# Phasen bis zum Launch. Jede freigegebene Phase bringt gleich viel Fortschritt.
PHASES = [
    {
        "key": "expertise",
        "name": "Einarbeitung & Expertise",
        "task": "Bevor du irgendetwas startest, wirst du Experte in deinem Feld. Recherchiere "
        "gründlich (Web-Recherche ausdrücklich erwünscht): wie die Branche funktioniert, wer die "
        "Kunden sind, welche Probleme sie wirklich haben (Foren, Bewertungen, Studien), welche "
        "Trends, Regulierungen und Wettbewerber es gibt und wo es Lücken gibt. Schreibe ein "
        "Experten-Dossier mit Quellen und schließe mit 3 bis 5 vielversprechenden "
        "Problemfeldern, die du als Gründer angehen könntest.",
    },
    {
        "key": "idee",
        "name": "Idee & Problem",
        "task": "Entscheide auf Basis deines Experten-Dossiers selbst, welches Startup du baust: "
        "ein konkretes, echtes Problem einer klar umrissenen Zielgruppe und eine Idee, die es löst. Begründe die Wahl gegenüber den anderen Problemfeldern. Beschreibe Problem, Zielgruppe, Lösung, warum jetzt, und "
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

# Vertiefung nach dem Launch-Plan: launchbereite Startups arbeiten diese Aufgaben reihum ab
# (danach beginnt die Runde von vorn, mit neuem Wissen). Fortschritt bleibt bei 100 %.
DEEPEN_PHASES = [
    {
        "key": "v-kunden",
        "name": "Vertiefung: Kundengespräche vorbereiten",
        "task": "Bereite echte Kundengespräche vor: Interviewleitfaden (10–12 Fragen, die "
        "Zahlungsbereitschaft und Problemstärke prüfen), eine Liste von 20 konkreten Zielkontakten "
        "als Organisationen oder Rollen mit öffentlicher Quelle (keine Privatpersonen, nichts "
        "erfinden) und 3 fertige Anschreiben (E-Mail, LinkedIn, Telefon-Leitfaden).",
    },
    {
        "key": "v-recht",
        "name": "Vertiefung: Rechtstexte und Risiken",
        "task": "Erstelle Entwürfe bzw. Gliederungen für Impressum, Datenschutzerklärung und AGB "
        "passend zu deinem Produkt, liste alle rechtlichen Risiken (z. B. DSGVO, Berufsrecht, "
        "Haftung, Branchenregeln) mit Quelle und markiere klar, was eine Anwältin prüfen muss.",
    },
    {
        "key": "v-finanzen",
        "name": "Vertiefung: Finanzplan und Förderung",
        "task": "Rechne einen Finanzplan über 36 Monate (Kunden, Umsatz, Kosten, Liquidität, "
        "Break-even) mit klar gekennzeichneten Annahmen und recherchiere passende "
        "Förderprogramme und Finanzierungswege (z. B. Gründungszuschuss, EXIST, Landesprogramme) "
        "mit Quellen und Voraussetzungen.",
    },
    {
        "key": "v-landing",
        "name": "Vertiefung: Landingpage verbessern",
        "task": "Verbessere deine Landingpage: klarere Headline, Nutzen mit Zahlen, Preise, "
        "FAQ mit den 5 häufigsten Einwänden, Vertrauenselemente ohne erfundene Kundenstimmen, "
        "Suchbegriffe (SEO) und ein funktionierendes interaktives Element. Gib die vollständige "
        "neue Seite ab und beschreibe im Dokument, was du geändert hast und warum.",
        "landing": True,
    },
    {
        "key": "v-markt",
        "name": "Vertiefung: Markt- und Wettbewerbs-Update",
        "task": "Recherchiere neu: was hat sich bei Wettbewerbern, Preisen, Gesetzen und Trends "
        "geändert? Prüfe deine wichtigsten Annahmen gegen neue Quellen und passe Strategie, "
        "Preise oder Zielgruppe an, wo nötig. Nenne alle Quellen.",
    },
    {
        "key": "v-marketing",
        "name": "Vertiefung: Marketing-Inhalte",
        "task": "Erstelle fertige Marketing-Inhalte für den Start: 5 Social-Media-Beiträge für "
        "den passenden Kanal, 1 Blogartikel (ca. 600 Wörter) zu einer echten Kundenfrage und "
        "eine E-Mail-Sequenz mit 3 Mails für Wartelisten-Kontakte. Keine erfundenen Zahlen.",
    },
]


def current_phase(startup):
    """Die Aufgabe, an der ein Startup gerade arbeitet (Hauptphase oder Vertiefung)."""
    if startup.get("status") == "launchbereit":
        return DEEPEN_PHASES[startup.get("deepen_index", 0) % len(DEEPEN_PHASES)]
    return PHASES[min(startup["phase_index"], NUM_PHASES - 1)]

# Pfade
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE_FILE = os.path.join(ROOT, "state", "state.json")
STARTUP_DIR = os.path.join(ROOT, "startups")
WORK_DIR = os.path.join(ROOT, "work")
DASHBOARD_JSON = os.path.join(ROOT, "docs", "data", "status.json")
LANDING_DIR = os.path.join(ROOT, "docs", "startups")
