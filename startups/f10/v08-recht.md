# CRA-Ready: Vertiefung: Rechtstexte und Risiken

## Was v2 anders macht

v1 schrieb zur Kanzlei-Provision nur „Modell prüfen". Für v2 habe ich die Rechtsprechung gelesen. Ergebnis: Das Modell muss sich ändern.

### Fund 1: Provisionsverbot für Anwälte ist streng
§ 49b Abs. 3 Satz 1 BRAO verbietet die Abgabe oder Entgegennahme eines Teils der Gebühren **oder sonstiger Vorteile für die Vermittlung von Aufträgen**. Der BGH hat im Urteil vom 18.04.2024 (IX ZR 89/23, „geblitzt.de", berichtet von beck-aktuell) entschieden:
- „Sonstiger Vorteil" wird **weit** ausgelegt.
- Zahlungen, die an **einzelne Mandate** anknüpfen, sind unzulässig; der Vertrag ist nach § 134 BGB **nichtig**, der Vermittler bekam nichts (§ 817 S. 2 BGB).
- **Zulässig** sind pauschale Entgelte für eine Plattform oder Software, solange sie nicht an konkrete Mandate anknüpfen.

**Was das für CRA-Ready heißt:** Mein Kreislauf war: Kanzlei empfiehlt CRA-Ready → bekommt 15 % → CRA-Ready schickt Kunden für die Rechtsprüfung an die Kanzlei. Das ist ein gegenseitiges Empfehlungsgeschäft, in dem kundenbezogenes Geld fließt. Selbst wenn die Provision rechtlich für die Software-Empfehlung gezahlt wird, sieht es wie ein Vorteil für zugeführte Mandate aus. Zusätzlich müsste eine Kanzlei Provisionen, die sie im Zusammenhang mit einem Mandat erhält, in der Regel an den Mandanten herausgeben (§ 667 BGB). Das Modell ist zu riskant.

**Neues Kanzleimodell:**
- **Keine Zahlung** in irgendeine Richtung, die an einzelne Kunden anknüpft.
- Kanzleien erhalten eine **kostenlose Berater-Ansicht** auf die CRA-Akte ihrer Mandanten (mit Freigabe des Kunden). Das ist Produktnutzen, kein Vermittlungsvorteil; muss die Anwältin bestätigen.
- CRA-Ready nennt Kunden **mindestens drei** Kanzleien mit CRA-Schwerpunkt, ohne Gegenleistung.
- Finanzplan: CAC über Kanzleien steigt vermutlich, weil der finanzielle Anreiz fehlt. Ich rechne vorsichtig mit 1.300 € statt 900 € (Schätzung).

### Fund 2: CRA-Meldepflicht läuft seit 11.09.2026
Laut Noerr (Single Reporting Platform gestartet) gelten seit **11. September 2026**: Frühwarnung binnen **24 Stunden**, Meldung binnen **72 Stunden**, Abschlussbericht nach **14 Tagen** (Schwachstelle) bzw. **einem Monat** (schwerer Vorfall). Gemeldet wird über die **ENISA-Plattform** an ENISA und die nationale CSIRT-Koordinierungsstelle. Die Pflicht gilt **auch für bereits verkaufte Produkte**; nicht rückwirkend für Ausnutzungen, die vor dem Stichtag bekannt waren.

**Folge für das Produkt:**
- Schwachstellenprozess mit **Countdown** ab Kenntnis der aktiven Ausnutzung; Entwurf der Frühwarnung in 10 Minuten.
- Bestandsprodukte gehören ins Inventar, nicht nur neue Releases. Das ist ein konkreter Verkaufsanlass für Hersteller, die „erst 2027" denken.
- **Die Meldung selbst gibt der Hersteller ab.** CRA-Ready liefert Entwurf, Fristen und Nachweis, ist aber nicht Melder.

## 1. Impressum (Entwurf, § 5 DDG)
```
CRA-Ready – [Vorname Nachname], [Straße Nr.], [PLZ Ort]
hallo@[domain].de · [Telefon] · Einzelunternehmen (später GmbH) · USt-IdNr. [folgt]
Keine Teilnahme an Verbraucherschlichtung (§ 36 VSBG); nur Geschäftskunden.
```

## 2. Datenschutzerklärung (Gliederung)
1. Verantwortlicher für Kontodaten; für Personendaten in Tickets/SBOM (Entwicklernamen) Auftragsverarbeiter
2. Daten: SBOMs, Komponentenlisten, Schwachstellenbefunde, Kontakte der Sicherheitsverantwortlichen
3. Besondere Vertraulichkeit: Schwachstellen vor Veröffentlichung sind Geschäftsgeheimnisse (GeschGehG) und sicherheitskritisch – Verschlüsselung at rest, Zugriff nur für benannte Personen, Protokollierung
4. Unterauftragsverarbeiter: Hosting EU (deutsches Rechenzentrum), Schwachstellen-Datenbanken (nur Abfrage, keine Übermittlung von Kundendaten)
5. Speicherdauer: Technische Dokumentation muss der Hersteller **10 Jahre** bzw. für den Unterstützungszeitraum aufbewahren (CRA); Export jederzeit
6. Rechte, Aufsichtsbehörde

## 3. AGB-Kernpunkte (B2B)
- Leistung: SBOM-Erzeugung, Monitoring, Meldeentwürfe, Dokumentvorlagen
- **Keine Rechtsberatung**, keine Konformitätsbewertung, keine Meldung im Namen des Kunden
- Verfügbarkeit: Countdown-Warnungen per E-Mail und SMS; Ausfall entbindet den Hersteller nicht
- Preise 290 €/590 € je Monat, Onboarding 1.500 €; Laufzeit 12 Monate
- Haftung begrenzt auf Jahresentgelt (außer Vorsatz, grobe Fahrlässigkeit); Cyber-Vermögensschadenhaftpflicht abschließen
- Geheimhaltungsvereinbarung als Anlage

## 4. Rechtliche Risiken

| # | Risiko | Quelle | Umgang |
|---|---|---|---|
| 1 | Kanzleiprovision nichtig/berufswidrig | § 49b Abs. 3 BRAO; BGH IX ZR 89/23 | gestrichen, Berater-Ansicht statt Geld |
| 2 | Versäumte 24-h-Frühwarnung | VO (EU) 2024/2847 Art. 14 | Countdown, Hersteller meldet |
| 3 | Anschein der Rechtsberatung | § 2 RDG | Vorlagen + technische Umsetzung, Einordnung durch Kanzlei |
| 4 | Leck von Schwachstellendaten | GeschGehG; Art. 32 DSGVO | Verschlüsselung, Zugriffskonzept |
| 5 | Falsche SBOM (fehlende Komponente) | BGB § 280 | Prüfprotokoll, Haftungsgrenze |
| 6 | Falsche Produktkategorie | CRA Anhang III/IV | Einordnung immer durch Kanzlei bestätigen |
| 7 | Eigene Software als Produkt mit digitalen Elementen | CRA | CRA-Ready selbst CRA-konform bauen |
| 8 | Haftung gegenüber Marktaufsicht | CRA Sanktionen Art. 64 | vertraglich beim Hersteller |

## 5. Was die Anwältin prüfen muss
1. Kanzlei-Berater-Ansicht gegen § 49b Abs. 3 BRAO
2. Haftungsbegrenzung bei verpasster Meldefrist
3. Ob CRA-Ready selbst unter den CRA fällt
4. AGB und NDA

Budget: 1.200–2.000 € (Schätzung).

## 6. Ehrlicher Stand
Kein Kanzlei- oder Herstellergespräch zum neuen Modell. Ob Kanzleien ohne Provision empfehlen, ist die wichtigste offene Frage.

Quellen: beck-aktuell zu BGH IX ZR 89/23; gesetze-im-internet.de/brao/__49b.html; noerr.com „CRA: Single Reporting Platform gestartet"; VO (EU) 2024/2847.
