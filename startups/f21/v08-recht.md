# KanzleiKompass: Vertiefung: Rechtstexte und Risiken

## Was v2 anders macht

v1 nannte § 62a StBerG und § 203 StGB richtig, aber nur als Zeile. Weil Berufsrechtskonformität mein Hauptversprechen ist, habe ich die Pflichten vollständig erfasst und einen Punkt gefunden, der die Einführung in der Kanzlei verändert.

### Fund 1: § 62a StBerG ist ein eigener Pflichtenkatalog neben der DSGVO
Deubner (Fachbeitrag KI in der Steuerkanzlei, Stand August 2026) fasst § 62a StBerG zusammen:
- **Abs. 2:** Kanzlei muss den Dienstleister **sorgfältig auswählen** und die Zusammenarbeit **unverzüglich beenden**, wenn die Vorgaben nicht eingehalten werden (laufende Kontrolle).
- **Abs. 3:** Vertrag in **Textform**; Dienstleister wird zur **Verschwiegenheit verpflichtet, unter Belehrung über die strafrechtlichen Folgen**; Kenntnisnahme nur, **soweit für die Leistung nötig**; Regelung, ob **Unterauftragnehmer** (Cloud, Hosting, Sprachmodell) einbezogen werden dürfen, die dann **ebenfalls in Textform** zu verpflichten sind.
- **Abs. 4:** Dienstleister im **Ausland** nur, wenn das Schutzniveau **vergleichbar** ist; eigener Prüfpunkt neben der DSGVO.
- **Abs. 5:** Dient die Dienstleistung **unmittelbar einem einzelnen Mandat**, braucht es zusätzlich die **Einwilligung des Mandanten**.
- **Abs. 8:** § 62a und DSGVO gelten **nebeneinander**; ein AV-Vertrag allein reicht nicht.

**Produktfolge – das „62a-Paket":** Jede Kanzlei bekommt bei Vertragsschluss automatisch (in Textform, elektronisch bestätigt):
1. Verschwiegenheitsverpflichtung mit Strafbelehrung (§ 203 StGB), unterschrieben von KanzleiKompass und allen Mitarbeitenden mit Zugriff
2. AV-Vertrag nach Art. 28 DSGVO
3. Liste der Unterauftragnehmer mit Sitz, Rechenzentrum und deren Verschwiegenheitsverpflichtung in Textform
4. Erklärung: Verarbeitung ausschließlich in der EU/Deutschland, Sprachmodell ohne Training und ohne Speicherung
5. Kurzprotokoll für die Kanzlei-Akte „Auswahl und Kontrolle nach § 62a Abs. 2"

Das ist zugleich das beste Verkaufsargument gegenüber generischen KI-Werkzeugen.

### Fund 2: Mandanteneinwilligung wohl nötig
IWW (Kanzleiführung: „Wann muss die Zustimmung der Mandanten zum Einsatz von KI eingeholt werden?") vertritt: Werden **nicht anonymisierte Mandatsdaten** in die KI gegeben, damit sie die **konkrete Akte** auswertet oder bearbeitet, greift § 62a **Abs. 5** – Einwilligung nötig. Keine Einwilligung bei öffentlichen Quellen, anonymisierten Daten, reinen internen Prozessen oder **reiner technischer Infrastruktur**. Andere Stimmen (u. a. DAV für Anwälte) sehen es anders.

KanzleiKompass liest Mandantenmails und erkennt fehlende Belege und Fristen im konkreten Mandat. Das spricht eher für Abs. 5. Man könnte argumentieren, ein Posteingang sei Infrastruktur wie ein E-Mail-Dienst; darauf verlasse ich mich nicht.

**Produktfolge:**
- **Muster-Einwilligungsklausel** für die Mandatsvereinbarung bzw. Mandanteninformation („Wir setzen zur Bearbeitung Ihrer E-Mails einen in Deutschland betriebenen, zur Verschwiegenheit verpflichteten KI-Dienst ein …").
- **Einwilligungsstatus je Mandant** im System: Ohne Einwilligung werden Mails dieses Mandanten **nicht** an das Sprachmodell gegeben, nur regelbasiert sortiert.
- Onboarding-Hilfe: Serienbrief an Bestandsmandanten.

Das verlängert die Einführung um einige Wochen. Ehrlich: Das kann die 39-€-Entscheidung bremsen; dafür ist es ein Grund, warum Kanzleien nicht einfach ein allgemeines KI-Werkzeug nehmen.

### Weitere Punkte
- **Keine Steuerberatung durch die KI:** Antworten sind Entwürfe, Versand nur nach Freigabe durch Kanzleipersonal; Berufsträger verantwortet Inhalte. Da Mandanten nicht direkt mit der KI interagieren, greift Art. 50 Abs. 1 AI Act nicht; KI-Kompetenzpflicht (Art. 4) erfüllt die Pflichtschulung.
- **DATEV-Marktplatz:** Bedingungen des Partnerprogramms erst lesen, bevor Schnittstellen beworben werden.

## 1. Impressum (Entwurf, § 5 DDG)
```
KanzleiKompass – [Vorname Nachname], [Straße Nr.], [PLZ Ort]
hallo@[domain].de · [Telefon] · Einzelunternehmen (später GmbH) · USt-IdNr. [folgt]
Wir nehmen nicht an Verbraucherschlichtung teil (§ 36 VSBG); Kunden sind Kanzleien.
```

## 2. Datenschutzerklärung (Gliederung)
1. Rollen: Kanzlei Verantwortliche; KanzleiKompass Auftragsverarbeiter und nach § 62a StBerG verpflichteter Dienstleister
2. Daten: Mandantenmails inkl. Anhänge, Mandantenstammdaten (Name, Mandantennummer), Fristen, Einwilligungsstatus
3. Verarbeitung nur in Deutschland/EU; Sprachmodell ohne Training/Speicherung
4. Unterauftragsverarbeiter mit Verschwiegenheitsverpflichtung in Textform
5. Speicherdauer: Mailkopien 30 Tage, Metadaten bis Vertragsende; Aufbewahrung bleibt bei der Kanzlei
6. Rechte, Aufsichtsbehörde

## 3. AGB-Kernpunkte (B2B)
- Leistung: Sortierung, Belegerkennung, Fristerkennung, Antwortentwürfe, Pflichtschulung
- 62a-Paket als Vertragsbestandteil; Sonderkündigungsrecht der Kanzlei bei Verstoß
- Preis 39 € je Arbeitsplatz/Monat, mind. 99 €; DStV-Mitgliederrabatt 15 %
- Keine Steuerberatung; Entwürfe ohne Gewähr; Fristen sind Hinweise, Fristenkontrolle bleibt bei der Kanzlei
- Haftung begrenzt, Vermögensschadenhaftpflicht

## 4. Rechtliche Risiken

| # | Risiko | Quelle | Umgang |
|---|---|---|---|
| 1 | Unvollständige 62a-Verpflichtung | § 62a Abs. 3 StBerG | 62a-Paket in Textform |
| 2 | Fehlende Mandanteneinwilligung | § 62a Abs. 5 StBerG (IWW-Auffassung) | Musterklausel, Status je Mandant |
| 3 | Unterauftragnehmer im Ausland | § 62a Abs. 4 StBerG; Art. 44 DSGVO | nur EU/DE |
| 4 | Geheimnisverrat | § 203 StGB | Belehrung, Zugriffskonzept |
| 5 | Verpasste Frist durch Erkennungsfehler | BGB § 280 | Fristen nur als Hinweis |
| 6 | KI-Antwort als Steuerberatung | StBerG | nur Entwürfe mit Freigabe |
| 7 | KI-Kompetenz | AI Act Art. 4 | Pflichtschulung |
| 8 | DATEV-Bedingungen | DATEV-Marktplatz-Partnerprogramm | vor Werbung prüfen |

## 5. Was die Anwältin prüfen muss
1. 62a-Paket und Musterklausel zur Mandanteneinwilligung
2. Ob Posteingangs-KI als Infrastruktur ohne Abs.-5-Einwilligung vertretbar ist (zusätzlich Kammeranfrage)
3. AGB, Haftung für Fristenhinweise

Budget: 1.200–2.000 € (Schätzung).

## 6. Ehrlicher Stand
Kein Kanzleigespräch zu diesen Punkten. Ob Kanzleien die Einwilligungsrunde mit Mandanten auf sich nehmen, ist die wichtigste neue Frage.

Quellen: deubner-steuern.de „§ 62a StBerG – KI in der Steuerkanzlei" (08/2026); iww.de/kp „KI in der Kanzlei: Wann muss die Zustimmung der Mandanten eingeholt werden?"; StBerG § 62a; StGB § 203; AI Act Art. 4, 50.
