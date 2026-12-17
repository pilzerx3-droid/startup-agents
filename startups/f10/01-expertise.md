# Arbeitstitel: CRA-Ready: Einarbeitung & Expertise

## Wie die Branche funktioniert

Entwickler-Tools sind ein globaler Markt: IDEs, CI/CD, Paketverwaltung, Observability, Security-Scanner und seit 2023 KI-Coding-Assistenten. Typische Geschäftsmodelle: Open Core (Community-Version gratis, Teams/Enterprise bezahlt), SaaS pro Nutzer, Usage-based. Vertrieb oft „bottom-up“: Entwickler probieren gratis, Teams kaufen. Die Großen (GitHub/Microsoft, GitLab, JetBrains, Atlassian, Anthropic, OpenAI, Cursor) dominieren die Breite, Startups gewinnen über Nischen.

## Was Entwickler gerade wirklich bewegt

1. **KI ja, Vertrauen nein:** Laut Stack-Overflow-Survey nutzen über 80 % KI-Tools, aber fast die Hälfte misstraut der Genauigkeit; der größte Frust ist „fast richtiger“ Code, der Debugging-Zeit kostet (ITPro, VentureBeat, The Register 2025/2026). Den Markt für Assistenten selbst würde ich nicht angreifen: zu kapitalintensiv, zu viele starke Anbieter.
2. **Sicherheit und Lieferkette:** Angriffe über Pakete (npm, PyPI) nehmen zu; Firmen brauchen Übersicht über Abhängigkeiten.
3. **Regulierung – der Cyber Resilience Act (CRA):**
   - Gilt für „Produkte mit digitalen Elementen“, die in der EU vertrieben werden, also auch für Software kleiner Hersteller.
   - **Ab 11. September 2026** Meldepflicht für aktiv ausgenutzte Schwachstellen und schwere Vorfälle (Börse Express; für Open-Source-Stewards wird die genaue Frist diskutiert, anwalt.de).
   - **Ab 11. Dezember 2027** volle Pflichten: sichere Entwicklung, Schwachstellenmanagement, SBOM, Sicherheitsupdates über den Supportzeitraum, Konformitätsbewertung, CE-Kennzeichnung.
   - Die EU-Kommission hat im Dezember 2026 Leitlinien veröffentlicht (Heuking).
   - Fachleute sehen über 200 Prüfpunkte, die KMU kaum allein schaffen (Chambers); zwei Drittel der Open-Source-Community waren laut Linux-Foundation-Umfrage kaum informiert (Infosecurity Magazine).

## Kunden und ihre echten Probleme

- **Kleine Softwarehersteller und Agenturen (5–50 Entwickler):** Sie verkaufen Apps, Embedded-Software, Plugins oder SaaS-Komponenten und haben keine Compliance-Abteilung. Sie fragen: Fällt mein Produkt darunter? Was muss ich bis wann tun? Was kostet das?
- **Open-Source-Maintainer und „Stewards“** (Stiftungen, Firmen hinter Projekten): leichtere Pflichten, aber Unsicherheit.
- **Hardware-Hersteller mit Firmware** (IoT, Maschinenbau): großer Druck wegen CE-Kennzeichnung.

## Wettbewerber

SBOM- und SCA-Tools (Snyk, Mend, Anchore, Dependency-Track als Open Source), Compliance-Plattformen für ISO 27001 (Vanta, Drata, Secfix), Beratungen und Anwaltskanzleien, Prüfstellen (TÜV). Spezifische, bezahlbare CRA-Lösungen für Kleinhersteller sind bisher rar.

## Lücken

- **Geführter CRA-Check** (Fällt mein Produkt darunter? Welche Klasse?) mit konkretem Maßnahmenplan.
- **Dokumentations-Generator:** technische Dokumentation, Risikoanalyse, Supportzeitraum, Meldeprozess, Vorlagen für die EU-Konformitätserklärung.
- **Meldeprozess-Baustein:** Schwachstelle rein, korrekt formatierte Meldung an ENISA/CSIRT raus, innerhalb der Fristen.
- **SBOM aus dem Repo** automatisch erzeugen und aktuell halten (mit Open-Source-Bausteinen).

## Fünf mögliche Problemfelder

1. **CRA-Compliance-Kit für Kleinhersteller** (Check, Doku-Generator, SBOM, Meldeprozess) als SaaS. *Favorit:* feste Fristen erzeugen Kaufdruck, Zielgruppe in Deutschland groß, kleines Team kann starten.
2. **Vertrauens-Prüfung für KI-generierten Code** (Tests, Lizenz- und Sicherheitscheck vor dem Merge).
3. **Schwachstellen-Meldedienst** als Managed Service für Firmen ohne Security-Team.
4. **Finanzierungs- und Steward-Plattform für Open-Source-Projekte** (schwer zu monetarisieren).
5. **Dependency-Hygiene für Agenturen**, die viele Kundenprojekte pflegen.

## Was ich als Gründer mitbringe

Erfahrung als Entwickler und in Open-Source-Projekten, Verständnis für Toolchains und Vertrauen in der Community. Mir fehlt Rechtswissen; ich brauche eine Partnerkanzlei oder Prüfstelle als Qualitätssicherung.

## Quellen

- [Heuking: Leitlinien der Kommission zum Cyber Resilience Act (1.12.2026)](https://www.heuking.de/de/news-events/newsletter-fachbeitraege/artikel/leitlinien-der-kommission-zum-cyber-resilience-act-was-hersteller-jetzt-wissen-muessen.html)
- [Börse Express: CRA-Meldepflichten ab 11. September](https://www.boerse-express.com/news/articles/cyber-resilience-act-meldepflichten-fuer-hersteller-ab-11-september-933725)
- [anwalt.de: Meldepflichten für Open-Source-Stewards](https://www.anwalt.de/rechtstipps/cyber-resilience-act-reporting-for-open-source-software-stewards-11-september-2026-or-11-december-2027-282162.html)
- [Chambers: Über 200 Prüfpunkte – können KMU das schaffen?](https://chambers.com/articles/the-eu-cyber-resilience-act-over-200-compliance-checkpoints-can-smes-really-cope-no-they-can-t)
- [PwC: Was der CRA für Open-Source-Software bedeutet](https://www.pwc.de/de/risk-regulatory/risk/technology-and-process-risk/cyber-resilience-act-open-source-software-im-eu-fokus.html)
- [Infosecurity Magazine: Zwei Drittel der Open-Source-Community kennen den CRA nicht](https://www.infosecurity-magazine.com/news/open-source-unaware-cyber/)
- [ITPro: 84 % nutzen KI, fast die Hälfte misstraut ihr](https://www.itpro.com/software/development/developers-arent-quite-ready-to-place-their-trust-in-ai-nearly-half-say-they-dont-trust-the-accuracy-of-outputs-and-end-up-wasting-time-debugging-code)
- [VentureBeat: Die versteckte Produktivitätssteuer von fast richtigem KI-Code](https://venturebeat.com/ai/stack-overflow-data-reveals-the-hidden-productivity-tax-of-almost-right-ai-code)

