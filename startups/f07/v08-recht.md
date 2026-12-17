# SchnellZusage: Vertiefung: Rechtstexte und Risiken

## Was v2 anders macht

v1 hatte vier Stichworte (DSGVO, SMS, Betriebsrat, AGG). v2 übersetzt sie in Produktregeln mit Quelle.

### Fund 1: Löschfrist ist 6 Monate – und das Produkt sollte sie erzwingen
Dr. Datenschutz fasst die herrschende Praxis zusammen: Bewerberdaten dürfen **bis zu sechs Monate** nach Abschluss des Verfahrens aufbewahrt werden. Grund: Ansprüche nach § 15 Abs. 1 AGG müssen binnen **zwei Monaten** nach Zugang der Absage geltend gemacht werden (§ 15 Abs. 4 AGG), Klagefrist danach **drei Monate** (§ 61b Abs. 1 ArbGG), plus ein Monat Abwicklung. Talentpool nur mit vorheriger informierter Einwilligung.

**Produktregel:** SchnellZusage löscht im Postfach-Modus automatisch **6 Monate nach Absage**, mit Warnung 14 Tage vorher. Im JOIN-Add-on löschen wir unsere Kopien (Status, Zeitstempel) zum selben Termin; Original bleibt bei JOIN. Talentpool-Einwilligung als eigener Klick in der Absagemail.

Das ist für kleine Betriebe ohne Bewerbermanagement ein echter Mehrwert, weil Bewerbungen dort heute oft jahrelang im Postfach liegen.

### Fund 2: AGG-Beweislast verlangt Dokumentation, aber neutrale
Wer abgelehnt wird und Indizien für Benachteiligung zeigt, kehrt die Beweislast um (§ 22 AGG). Der Betrieb muss dann zeigen, warum er ablehnte. Ein Ein-Klick-„Nein" per SMS ist dafür zu dünn.

**Produktregel:** Beim „Nein" wählt die Fachabteilung einen Grund aus festen, neutralen Kategorien (z. B. „Qualifikation X fehlt laut Anforderungsprofil", „Stelle anderweitig besetzt", „Verfügbarkeit passt nicht"). **Kein Freitext in der SMS-Antwort**, weil Freitexte das größte AGG-Risiko sind („zu alt", „passt nicht ins Team"). Freitext nur im geschützten Webformular mit Hinweis.

### Fund 3: Betriebsrat
Die SLA-Ampel zeigt, welche Fachabteilung Bewerbungen liegen lässt. Ein technisches System, das objektiv **geeignet** ist, Verhalten oder Leistung zu überwachen, ist mitbestimmungspflichtig (§ 87 Abs. 1 Nr. 6 BetrVG), auch ohne Überwachungsabsicht. Meine Zielbetriebe (20–200 Mitarbeitende) haben teils einen Betriebsrat.

**Produktregel:** Ampel auf **Ebene Stelle/Abteilung**, nicht Person; keine Rangliste von Mitarbeitenden; Auswertungen nur aggregiert. Dazu liefern wir eine **einseitige Muster-Betriebsvereinbarung** (Zweck, Datenarten, keine Leistungskontrolle, Löschung). Das senkt die Einführungshürde.

### Fund 4: Entgelttransparenz
Die EU-Entgelttransparenzrichtlinie (RL (EU) 2023/970) war bis **7. Juni 2026** umzusetzen; Art. 5 verlangt u. a., dass Bewerbende vor dem Gespräch Informationen zum Einstiegsgehalt erhalten, und verbietet die Frage nach dem bisherigen Gehalt. CMS (Mai 2026) hielt ein deutsches Umsetzungsgesetz für unwahrscheinlich; gegenüber privaten Arbeitgebern wirkt die Richtlinie ohne Gesetz nicht unmittelbar. Den aktuellen Gesetzesstand muss die Anwältin bestätigen.

**Produktregel:** Optionales Feld „Gehaltsspanne" in Eingangsbestätigung und Terminmail; kein Feld „bisheriges Gehalt". Verkaufsargument erst, wenn das Gesetz gilt.

### AI Act
SchnellZusage rankt und filtert keine Kandidaten. KI-Systeme zur Analyse, Filterung und Bewertung von Bewerbungen wären Hochrisiko (Anhang III Nr. 4 lit. a). Das schließen wir in den AGB aus und bauen es nicht.

## 1. Impressum (Entwurf, § 5 DDG)
```
SchnellZusage – [Vorname Nachname], [Straße Nr.], [PLZ Ort]
hallo@[domain].de · [Telefon] · Einzelunternehmen · USt-IdNr. [folgt]
Keine Teilnahme an Verbraucherschlichtung (§ 36 VSBG); nur Geschäftskunden.
```

## 2. Datenschutzerklärung (Gliederung)
1. Rollen: Arbeitgeber Verantwortlicher, SchnellZusage Auftragsverarbeiter (Art. 28 DSGVO)
2. Daten: Name, Kontakt, Unterlagen (Postfach-Modus), Status und Zeitstempel, Absagegrund-Kategorie, Telefonnummern der Fachabteilung
3. Rechtsgrundlage beim Kunden: Art. 6 Abs. 1 lit. b DSGVO / § 26 BDSG (Anbahnung Beschäftigungsverhältnis)
4. **SMS ohne Bewerberdaten:** nur „Neue Bewerbung Stelle Elektriker, Kürzel B-14, Link"; Inhalt erst nach Login
5. Unterauftragsverarbeiter: SMS-Dienst mit Sitz in der EU, Hosting EU, JOIN-Schnittstelle
6. Löschung: automatisch 6 Monate nach Absage; Talentpool nur mit Einwilligung (max. 24 Monate)
7. Rechte, Aufsichtsbehörde

## 3. AGB-Kernpunkte (B2B)
- Leistung: Erinnerungen, SLA-Ampel, Ein-Klick-Entscheidung, Terminbuchung, Status-Mails
- Preise 49 € (Postfach, bis 10 Stellen), 79 € (ATS-Add-on) je Monat
- **Ausschluss:** keine automatisierten Entscheidungen, kein Kandidaten-Ranking (Art. 22 DSGVO, AI Act)
- Kunde verantwortet Inhalte der Absagen und Mitbestimmung
- AV-Vertrag, Muster-Betriebsvereinbarung als Anlage; Haftung begrenzt

## 4. Rechtliche Risiken

| # | Risiko | Quelle | Umgang |
|---|---|---|---|
| 1 | Zu lange Speicherung | Art. 5 Abs. 1 e DSGVO; § 15 Abs. 4 AGG; § 61b ArbGG | Auto-Löschung 6 Monate |
| 2 | Diskriminierende Freitexte | §§ 7, 22 AGG | neutrale Kategorien, kein SMS-Freitext |
| 3 | Mitbestimmung | § 87 Abs. 1 Nr. 6 BetrVG | Ampel je Stelle, Muster-BV |
| 4 | Bewerberdaten in SMS | Art. 5, 32 DSGVO | nur Kürzel + Link |
| 5 | Entgelttransparenz | RL (EU) 2023/970 Art. 5 | Gehaltsspannen-Feld, keine Frage nach Altgehalt |
| 6 | Hochrisiko-KI | AI Act Anhang III Nr. 4 | kein Ranking |
| 7 | JOIN-Partnerbedingungen | JOIN Integrationsbedingungen | Schnittstelle nur wie dokumentiert |
| 8 | Fehlversand einer Absage | §§ 280 BGB | Bestätigungsschritt |

## 5. Was die Anwältin prüfen muss
1. Muster-Betriebsvereinbarung
2. Absagegrund-Kategorien auf AGG-Tauglichkeit
3. Aktueller Stand des deutschen Entgelttransparenzgesetzes
4. AV-Vertrag und AGB

Budget: 900–1.500 € (Schätzung).

## 6. Ehrlicher Stand
Kein Gespräch mit Betrieb oder Betriebsrat. Ob die Muster-Betriebsvereinbarung die Einführung tatsächlich beschleunigt, ist eine Annahme.

Quellen: dr-datenschutz.de „Aufbewahrungsfrist: Wann sind Bewerbungen zu löschen?"; cms.law „Entgelttransparenz ohne Umsetzungsgesetz" (05/2026); AGG §§ 15, 22; ArbGG § 61b; BetrVG § 87; AI Act Anhang III.
