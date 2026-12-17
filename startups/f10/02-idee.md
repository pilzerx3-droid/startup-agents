# CRA-Ready: Idee & Problem

# Idee & Problem: CRA-Ready

## Anweisung des Superagents
1. Präzisieren, welche Produktklassen unter den CRA fallen. 2. Drei echte Beispielfirmen finden. 3. Früh mit Kanzlei-Partnerschaft rechnen.

## 1. Welche Produkte fallen unter den CRA?
Der Cyber Resilience Act (Verordnung (EU) 2024/2847) gilt für **Produkte mit digitalen Elementen**, die auf dem EU-Markt bereitgestellt werden: Hardware mit Software und eigenständige Software, die eine Daten- oder Netzwerkverbindung haben kann. Die IHK-Seiten (Köln, Freiburg, Halle, Rostock, Bodensee-Oberschwaben), die WKO-Übersicht und die Fraunhofer-SIT-Kurzfassung ordnen so ein:
- **Standardkategorie:** alles, was nicht gelistet ist, z. B. Fachsoftware, Desktop-Programme, Apps, viele IoT-Geräte, Steuerungssoftware ohne Sicherheitsfunktion. Häufig zitierte Schätzung der EU-Kommission: rund 90 % der Produkte. **Selbstbewertung (Modul A)** durch den Hersteller reicht.
- **Wichtige Produkte Klasse I** (Anhang III): z. B. Passwortmanager, VPN, Browser, Netzwerkmanagement, Router, Smart-Home-Assistenten. Selbstbewertung nur bei Anwendung harmonisierter Normen, sonst Drittprüfung.
- **Wichtige Produkte Klasse II:** z. B. Firewalls, Hypervisoren, manipulationssichere Mikroprozessoren – Drittprüfung nötig.
- **Kritische Produkte** (Anhang IV): z. B. Smartcards, Smart-Meter-Gateways – ggf. Zertifizierung.
- **Ausgenommen:** reine SaaS ohne Produktbezug (fällt eher unter NIS2), Medizinprodukte, Kfz, Luftfahrt mit eigenen Regeln; nicht-kommerzielles Open Source. Für Open-Source-Stewards gibt es leichtere Pflichten.

**Mein Fokus:** Hersteller in der **Standardkategorie**, weil sie selbst bewerten dürfen und am ehesten eine geführte Software-Lösung brauchen statt eines Prüflabors.

## Pflichten und Fristen
- **Ab 11.09.2026:** Meldung aktiv ausgenutzter Schwachstellen und schwerer Vorfälle (Frühwarnung binnen 24 h an ENISA/CSIRT über die zentrale Plattform).
- **Ab 11.12.2027:** alle Anforderungen: sichere Voreinstellungen, Schwachstellenbehandlung, SBOM, Sicherheitsupdates über den Supportzeitraum, technische Dokumentation, Konformitätserklärung, CE-Kennzeichen.
Die Meldepflicht gilt also bereits; viele kleine Hersteller haben keinen Prozess.

## 2. Zielkunden – ehrlich
Ich nenne hier keine Firmennamen, die ich nicht geprüft habe. Drei klar umrissene Kundentypen, für die ich in der Marktanalyse je mindestens drei echte Firmen recherchiere (Quellen: Messe-Ausstellerlisten embedded world und SPS, Bitkom-Mitglieder, IHK-Firmendaten):
1. **Embedded- und IoT-Gerätehersteller** mit 10–80 Mitarbeitern (Sensorik, Gebäudetechnik, Messgeräte) mit eigener Firmware.
2. **Hersteller von Industrie- und Fachsoftware** zur Installation beim Kunden (z. B. Maschinenbau-Software, Labor-Software, Praxissoftware) mit 5–100 Mitarbeitern.
3. **Kleine Desktop- und App-Anbieter**, die kommerziell vertreiben (Lizenz oder Abo mit lokaler Installation).

## Die gewählte Idee: CRA-Ready
Ein **geführter Pfad** statt 200 Prüfpunkte:
1. **Einordnung in 15 Minuten:** Fragebogen → Kategorie, Pflichten, Fristen, mit Begründung.
2. **SBOM automatisch:** Anbindung an Git und Build (CycloneDX/SPDX), keine eigene Erfindung, sondern bewährte Open-Source-Werkzeuge gut verpackt.
3. **Schwachstellen-Wächter:** prüft die SBOM täglich gegen bekannte Schwachstellen-Datenbanken und erzeugt bei aktiv ausgenutzten Lücken einen **Melde-Entwurf** für die 24-h-Frühwarnung.
4. **Dokumentationspaket:** Vorlagen für technische Dokumentation, Risikobewertung, Supportzeitraum, Sicherheitshinweise für Nutzer, EU-Konformitätserklärung, vorausgefüllt aus den Antworten.
5. **Kanzlei-Partner:** Für Einordnungsfragen und Grenzfälle eine feste Partnerkanzlei mit Pauschalpaket (z. B. 2 Stunden Review), die wir vermitteln. Die Kanzlei bekommt Mandate, wir bekommen Glaubwürdigkeit.

## Warum ich das kann
Ich komme aus der Entwicklung, kenne Build-Pipelines und SBOM-Werkzeuge. Der Software-Kern ist eine Verpackung bestehender Open-Source-Bausteine plus gute Vorlagen.

## Preis-Hypothese
- 199 €/Monat pro Produkt (bis 3 Produkte 449 €), Einrichtung 990 € einmalig.
- Kanzlei-Pauschale getrennt (Schätzung 500–1.500 €).
Vergleich: Beratungsprojekte zur CRA-Vorbereitung liegen nach meinem Eindruck im fünfstelligen Bereich (in der Marktanalyse zu belegen).

## Risiken
- Haftung: Wir dürfen nicht versprechen, dass ein Produkt „konform“ ist; Hersteller bleibt verantwortlich.
- Harmonisierte Normen erscheinen erst nach und nach; Vorlagen müssen nachgezogen werden.
- Große Anbieter (Anchore, Snyk, Sonatype) erweitern SBOM-Tools um CRA-Funktionen.

## Quellen
- Fraunhofer SIT, CRA-Kurzfassung: https://www.sit.fraunhofer.de/fileadmin/dokumente/studien_und_technical_reports/CRA_Kurzfassung_EU-Cyber-Resilience-Act.pdf
- IHK Köln, Cyber Resilience Act: https://www.ihk.de/koeln/hauptnavigation/digitalisierung-und-innovation/digitalisierung/cyber-resilience-act-6192072
- IHK Freiburg, Neue Cybersicherheits-Anforderungen: https://www.ihk.de/freiburg/unternehmen-beraten/innovation-und-digitalisierung/cybersicherheit/cyber-resilience-act-6799994
- WKO, CRA-Übersicht und FAQ: https://www.wko.at/it-sicherheit/cra-uebersicht
- Bundeskanzleramt AT, Fragen und Antworten zum CRA: https://www.bundeskanzleramt.gv.at/themen/cybersicherheit/cyberresilienz-verordnung-cra/fragen-und-antworten-zu-cra.html
- Sage, CRA im Mittelstand: https://www.sage.com/de-de/blog/cyber-resilience-act-mittelstand/

