# FeedbackFuchs: Vertiefung: Rechtstexte und Risiken

## Was neu ist gegenüber v1

v1 war eine Gliederung. Für v2 habe ich zwei Primärquellen gelesen, die für Schulen in der Praxis entscheiden:

1. **Schulministerium NRW, „KI-gestützte Korrektur von Klassenarbeiten & Hausaufgaben"** (schulministerium.nrw): KI darf Lehrkräfte unterstützen, aber „dabei dürfen keinesfalls personenbezogene Daten der Schülerinnen und Schüler übertragen werden". „Die Bewertungshoheit verbleibt zu jeder Zeit bei der Lehrkraft." Automatisierte Bewertung wird ausdrücklich als hohes Risiko nach AI Act genannt.
2. **AI Act (VO (EU) 2024/1689):** Anhang III Nr. 3 lit. b nennt KI zur Bewertung von Lernergebnissen als Hochrisiko. Nach Art. 6 Abs. 3 lit. d ist ein System **nicht** hochriskant, wenn es nur eine **vorbereitende Aufgabe** für eine Bewertung erfüllt. Die Uni Bremen (Leitfragen KI-Bewertung) bestätigt diese Lesart für Erstbegutachtungen, wenn die Lehrperson selbst bewertet. Wichtig: Wer sich auf die Ausnahme beruft, muss die Einschätzung **dokumentieren** (Art. 6 Abs. 4) und das System in der EU-Datenbank **registrieren** (Art. 49 Abs. 2). Ob die Fristen für Hochrisiko-Pflichten durch das „Digital Omnibus"-Paket verschoben wurden, muss die Anwältin zum Stichtag prüfen; ich plane so, als gälten sie.

**Produktfolgen:**
- **Schwärzung im Browser vor dem Upload:** Namen, Klassen, Schulnamen werden lokal erkannt und durch „Schüler:in A" ersetzt; die Lehrkraft bestätigt vor dem Senden. Damit verlässt nach Absicht kein Name das Gerät.
- **Technisch keine Noten:** Das Ausgabeformat hat kein Notenfeld, keine Punktzahl, keine Rangfolge. Der Prompt verweigert Notenvorschläge. So bleibt es „vorbereitend".
- **Lehrkraft übernimmt jeden Kommentar aktiv** (Häkchen), sonst wird nichts exportiert.

## 1. Impressum (Entwurf, § 5 DDG)
```
FeedbackFuchs – [Vorname Nachname]
[Straße Nr.], [PLZ Ort] · hallo@[domain].de · [Telefon]
Einzelunternehmen (später UG: Registergericht, HRB, Geschäftsführung)
USt-IdNr.: [folgt] · Verantwortlich nach § 18 Abs. 2 MStV: [Name, Anschrift]
Keine Teilnahme an Verbraucherschlichtung (§ 36 VSBG).
```

## 2. Datenschutzerklärung (Gliederung)
1. Verantwortlicher: Für Schülertexte ist **die Schule** Verantwortliche; FeedbackFuchs ist Auftragsverarbeiter (Art. 28 DSGVO). Bei Einzellizenzen ohne Schulvertrag: Lehrkraft darf nur geschwärzte Texte hochladen (Hinweis vor jedem Upload).
2. Daten: Aufsatztexte nach Schwärzung (Ziel: ohne Personenbezug), Kriterienraster, Konto der Lehrkraft (Name, dienstliche E-Mail, Schule)
3. Rechtsgrundlagen: Art. 6 Abs. 1 lit. e i. V. m. Landesschulgesetz (Schule); Art. 6 Abs. 1 lit. b (Konto Lehrkraft)
4. Unterauftragsverarbeiter: Hosting EU; Sprachmodell nur über EU-Rechenzentrum mit Zusage „kein Training, keine Speicherung"; Liste öffentlich
5. Speicherdauer: Texte 30 Tage, dann automatische Löschung; Kommentare beim Export
6. Keine Drittlandübermittlung, keine Werbung, keine Profilbildung über Schüler:innen
7. Rechte, Aufsichtsbehörde des jeweiligen Landes

## 3. AGB-Kernpunkte
- Zwei Verträge: Einzellizenz Lehrkraft (6,90 €/Monat oder 59 €/Schuljahr) und Schullizenz (Vertrag mit Schulträger, AV-Vertrag als Anlage)
- Leistungsbeschreibung: Feedbackvorschläge je Kriterium; **keine Bewertung, keine Note**; Lehrkraft ist für jede Rückmeldung verantwortlich
- Nutzungspflichten: nur geschwärzte Texte, keine besonderen Kategorien (z. B. Gesundheitsangaben in Erlebnisaufsätzen) – Hinweis + Filter
- Urheberrecht: Texte bleiben bei den Verfasser:innen; keine Nutzung zum Training
- Haftung begrenzt; Laufzeit Schuljahr, Kündigung zum 31.7.

## 4. Rechtliche Risiken

| # | Risiko | Quelle | Umgang |
|---|---|---|---|
| 1 | Schülerdaten übertragen | Schulministerium NRW; Art. 28 DSGVO | Schwärzung im Browser, Bestätigung vor Upload |
| 2 | Einstufung als Hochrisiko-KI | AI Act Anhang III Nr. 3 b | keine Noten; Selbsteinschätzung Art. 6 Abs. 4; Registrierung Art. 49 Abs. 2 |
| 3 | Transparenz | AI Act Art. 50; Kompetenz Art. 4 | Kennzeichnung „KI-Vorschlag", Kurz-Schulung im Onboarding |
| 4 | Schwärzung versagt | Art. 32 DSGVO | Lehrkraft-Check, 30-Tage-Löschung, DSFA für Schullizenz |
| 5 | Länderunterschiede | Schulgesetze/Datenschutzverordnungen der Länder (z. B. Bayern „Hinweise zum Einsatz von KI-Anwendungen") | Start nur in einem Land, Freigabe durch Schul-DSB |
| 6 | Konkurrenz durch telli/Landeslösung | Ministerien NRW/Bayern | Integration statt Konkurrenz |
| 7 | Urheberrecht Schülertexte | UrhG § 2, 15 ff. | kein Training, Löschung |
| 8 | Vergabe Schullizenz | Landesvergaberecht, Direktauftrag-Grenzen | Schullizenz unter Wertgrenze halten |

## 5. Was die Anwältin prüfen muss
1. Selbsteinschätzung nach Art. 6 Abs. 3/4 AI Act und aktueller Stand der Fristen
2. AV-Vertrag Schule und ob Einzellizenzen ohne Schulvertrag überhaupt zulässig sind (wahrscheinlich nur mit geschwärzten Texten)
3. Ob geschwärzte Aufsätze noch personenbezogen sind (Schreibstil, Inhalte)
4. AGB Schullizenz

Budget: 1.200–2.000 € (Schätzung), da AI-Act-Fragen neu sind.

## 6. Ehrlicher Stand
Kein Gespräch mit Schul-Datenschutzbeauftragten bisher. Die Frage aus Punkt 5.2 entscheidet, ob das Einzel-Abo (Haupterlös Jahr 1) überhaupt trägt.

Quellen: schulministerium.nrw/node/26651; uni-bremen.de Leitfragen 13 (KI-Verordnung, Bewertung); ai-act-service-desk.ec.europa.eu Annex III; km.bayern.de Hinweise zum Einsatz von KI-Anwendungen an Schulen.
