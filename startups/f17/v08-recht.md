# FamilienZentrale: Vertiefung: Rechtstexte und Risiken

## Was v2 anders macht

v1 delegierte die Steuerfrage an „Steuerberater". Weil der Arbeitgeber-Benefit mein Kanal ist, habe ich die Steuerlogik selbst geprüft. Ergebnis: Mein bisheriges Hauptargument hält nicht.

### Fund 1: § 3 Nr. 34a EStG trägt die App nicht
Das Familienportal des Bundesfamilienministeriums beschreibt die steuerfreien Arbeitgeberleistungen zur Vereinbarkeit (jeweils zusätzlich zum Lohn): Zahlungen an ein **Unternehmen, das zur Betreuung von Kindern oder pflegebedürftigen Angehörigen berät oder Betreuungspersonen vermittelt**, sowie **kurzfristige Betreuung** aus zwingenden beruflichen Gründen bis **600 € pro Jahr**. Alle Beispiele betreffen Betreuung. Eine App, die Kita-Mails in Termine verwandelt, berät nicht zur Betreuung und vermittelt keine Betreuungsperson.

**Folge:** In Pitch und Landingpage stand sinngemäß „Arbeitgeber können das steuerfrei nach § 3 Nr. 34a zahlen". Das ist in dieser Form **falsch** und wird gestrichen.

### Fund 2: § 3 Nr. 45 EStG greift wohl auch nicht
Haufe (Überlassung betrieblicher Software): Steuerfrei ist die private Nutzung von System- und Anwendungsprogrammen, die der **Arbeitgeber auch in seinem Betrieb einsetzt** (typisch: Home-Use-Lizenzen für Office, Virenschutz). Bei **Smartphone-Apps ist die Begünstigung eher restriktiv**. FamilienZentrale nutzt der Arbeitgeber nicht betrieblich. Damit fällt auch dieser Weg aus.

### Was realistisch bleibt
1. **50-€-Sachbezugsfreigrenze** (§ 8 Abs. 2 Satz 11 EStG): Ein überlassenes App-Abo ist ein Sachbezug. 6 € pro Monat passen hinein, **wenn** der Arbeitgeber die Grenze nicht schon mit Gutscheinkarten ausschöpft. Viele Mittelständler tun das. Ehrliche Botschaft: „Passt in die 50 €, wenn Sie dort noch Luft haben."
2. **Pauschalsteuer nach § 37b EStG** (30 % zzgl. Soli/KiSt) übernimmt der Arbeitgeber; aus 6 € werden rund 8 € Kosten. Für Firmen, die ein Familienangebot zeigen wollen, tragbar.
3. **Baustein in Familienservice-Verträgen** (pme Familienservice, Fürstenberg-Institut): Deren Leistung (Beratung und Vermittlung von Betreuung) ist nach § 3 Nr. 34a steuerfrei. Ob ein digitaler Organisationsbaustein als Teil dieser Leistung mitgetragen werden kann, muss deren Steuerberatung und meine Anwältin klären. Das ist der aussichtsreichste Weg und passt zum Partnermodell aus der Geschäftsmodell-Phase.

### Daten Dritter und Trennung vom Arbeitgeber (aus v1 vertieft)
- Kita- und Schulmails enthalten Daten von **Kindern** und **anderen Eltern**. Die Mail wird nur zur Erkennung von Termin und Aufgabe verarbeitet; gespeichert werden nur Titel, Datum, Aufgabe. Namen anderer Kinder/Eltern werden **nicht übernommen**; die Originalmail wird nach Erkennung gelöscht.
- Für diese Verarbeitung im privaten Familienkreis greift für die Eltern die Haushaltsausnahme (Art. 2 Abs. 2 lit. c DSGVO); für uns als Anbieter nicht, daher Datensparsamkeit.
- **Arbeitgeber sieht nichts** außer der Zahl aktivierter Lizenzen. Damit ist es kein System zur Leistungs- oder Verhaltenskontrolle (§ 87 Abs. 1 Nr. 6 BetrVG); trotzdem bieten wir Betriebsräten eine Kurzbeschreibung an.
- Der Vertrag über die Nutzung besteht zwischen Elternteil und FamilienZentrale, der Arbeitgeber zahlt nur die Lizenz.

## 1. Impressum (Entwurf, § 5 DDG)
```
FamilienZentrale – [Vorname Nachname], [Straße Nr.], [PLZ Ort]
hallo@[domain].de · [Telefon] · Einzelunternehmen · USt-IdNr. [folgt]
Wir nehmen nicht an Verbraucherschlichtung teil (§ 36 VSBG).
```

## 2. Datenschutzerklärung (Gliederung)
1. Verantwortlicher gegenüber Eltern: FamilienZentrale
2. Daten: Konto (E-Mail), weitergeleitete Mails (nur kurz), erkannte Termine/Aufgaben, Familienmitglieder (Vornamen der eigenen Kinder, optional)
3. Rechtsgrundlage: Vertrag (Art. 6 Abs. 1 lit. b); keine besonderen Kategorien beabsichtigt – Hinweis, keine Arztbriefe weiterzuleiten
4. Arbeitgeber erhält nur Lizenzzahl
5. Unterauftragsverarbeiter: Hosting EU, Sprachmodell mit EU-Verarbeitung und ohne Training, E-Mail-Empfang EU
6. Speicherdauer: Originalmail sofort nach Erkennung gelöscht; Termine bis Löschung durch Nutzer
7. Rechte, Aufsichtsbehörde

## 3. AGB-Kernpunkte
- **Arbeitgebervertrag:** Lizenz je Elternteil 6 €/Monat, Laufzeit 12 Monate; keine Einsicht in Inhalte; **kein Steuerversprechen**, Hinweis auf eigene Lohnsteuerprüfung
- **Nutzungsbedingungen Eltern:** kostenlos über Arbeitgeber; bei Jobwechsel Weiternutzung als Privatabo möglich
- Haftung: keine Gewähr für vollständige Erkennung; Termine prüfen

## 4. Rechtliche Risiken

| # | Risiko | Quelle | Umgang |
|---|---|---|---|
| 1 | Falsches Steuerversprechen | § 3 Nr. 34a EStG (Familienportal); § 3 Nr. 45 EStG (Haufe) | gestrichen; 50-€-Grenze / § 37b ehrlich darstellen |
| 2 | Lohnsteuerhaftung des Arbeitgebers | § 42d EStG | Hinweis im Vertrag, Steuerbüro |
| 3 | Daten von Kindern und anderen Eltern | Art. 5, 6 DSGVO | keine Übernahme, sofortige Löschung |
| 4 | Arbeitgeber-Einsicht | § 26 BDSG; § 87 BetrVG | technische Trennung |
| 5 | Gesundheitsdaten in Mails | Art. 9 DSGVO | Hinweis, Filter |
| 6 | Sprachmodell-Transfer | Art. 28, 44 DSGVO | EU-Verarbeitung |
| 7 | Benefit-Plattform-Bedingungen | Plattformverträge | Provision transparent |
| 8 | Erkennungsfehler (verpasster Termin) | BGB § 280 | Hinweis, Haftungsgrenze |

## 5. Was Anwältin und Steuerberater prüfen müssen
1. Steuerliche Einordnung des Abos (Sachbezug, § 37b, Baustein im Familienservice)
2. Arbeitgebervertrag ohne Steuerversprechen
3. Datenschutz für Mails mit Daten Dritter

Budget: 900–1.500 € (Schätzung).

## 6. Ehrlicher Stand
Kein HR- oder Familienservice-Gespräch bisher. Mit dem Wegfall des Steuerarguments ist die Zahlungsbereitschaft von Arbeitgebern noch unsicherer; der Familienservice-Weg wird damit zur Hauptfrage.

Quellen: familienportal.de „Welche Arbeitgeberleistungen zur besseren Vereinbarkeit von Familie und Beruf sind steuerfrei?"; haufe.de „Überlassung betrieblicher Software" (§ 3 Nr. 45 EStG); EStG §§ 8, 37b; DSGVO Art. 2.
