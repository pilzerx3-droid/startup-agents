# TellerMarge: Vertiefung: Rechtstexte und Risiken

## Was v2 anders macht

v1 nannte „Preisvorschläge sind Empfehlungen" und „PAngV beachten". Für v2 habe ich geprüft, was das für die Kalkulation konkret heißt.

### Fund 1: 7 % auf Speisen, 19 % auf Getränke – dauerhaft seit 1.1.2026
Laut IHK Dresden („Dauerhafte Steuersenkung auf Speisen seit 1. Januar in Kraft") und Grant Thornton gilt seit 1. Januar 2026 für Speisen in der Gastronomie der ermäßigte Satz von 7 %, Getränke bleiben bei 19 %, unabhängig von der Betriebsart. Bei Kombiangeboten („Mittagsmenü inkl. Getränk") ist eine saubere Aufteilung nötig.

**Folge für TellerMarge:**
- Wareneinsatz und Zielmarge werden **netto** gerechnet; der Preisvorschlag rechnet erst danach den richtigen Steuersatz auf.
- Jede Position bekommt ein Kennzeichen „Speise 7 %" oder „Getränk 19 %". Bei Menüs mit Getränk rechnen wir die Bestandteile getrennt und zeigen den Hinweis, die Aufteilung mit dem Steuerbüro abzustimmen. Keine eigene Aufteilungsmethode als „richtig" verkaufen (keine Steuerberatung).
- Viele Wirte haben die Senkung nicht an Gäste weitergegeben (ZDF heute berichtet über die Debatte). Für sie ist die Netto-Marge 2026 höher als ihr Bauchgefühl; TellerMarge zeigt das transparent.

### Fund 2: Speisekarte braucht Endpreise
IHK Rheinhessen: Auf Speise- und Getränkekarten sind **Endpreise inkl. Mehrwertsteuer und aller Zuschläge** anzugeben; „ca.", „von/bis" und „ab"-Preise sind unzulässig; am Eingang muss eine Karte mit den wesentlichen Angeboten aushängen (PAngV, Gaststättenregeln).

**Folge:** Preisvorschläge kommen als **glatte Endpreise** (z. B. 18,90 €) mit dem Hinweis, Karte und Aushang gleichzeitig zu ändern. Kein Vorschlag wie „ab 17 €".

### Fund 3: Kein Preisalgorithmus über Kunden hinweg
Wenn TellerMarge viele Restaurants einer Stadt hat und Preise aus den Preisen anderer Kunden ableitet („die anderen nehmen 19,50 €"), kann das als Abstimmung über einen gemeinsamen Dienstleister gelten (Art. 101 AEUV, § 1 GWB; Kartellbehörden diskutieren „Hub-and-Spoke" bei Preisalgorithmen).

**Produktregel:** Vorschläge entstehen **nur aus eigenen Kosten und eigener Zielmarge** des Betriebs. Keine Anzeige von Preisen anderer Kunden, keine Durchschnittspreise der Region. Diese Grenze steht in den AGB.

### Fund 4: E-Rechnung statt Foto
Seit 1.1.2025 müssen Unternehmen E-Rechnungen empfangen können; große Großhändler stellen zunehmend strukturierte Rechnungen (XRechnung/ZUGFeRD) aus. Das XML ist genauer als jedes Foto. TellerMarge liest beides; Fotos bleiben Notlösung. Wir sind **kein GoBD-Archiv**: Das Original bleibt beim Betrieb bzw. Steuerbüro.

## 1. Impressum (Entwurf, § 5 DDG)
```
TellerMarge – [Vorname Nachname], [Straße Nr.], [PLZ Ort]
hallo@[domain].de · [Telefon] · Einzelunternehmen · USt-IdNr. [folgt]
Keine Teilnahme an Verbraucherschlichtung (§ 36 VSBG); nur Geschäftskunden.
```

## 2. Datenschutzerklärung (Gliederung)
1. Verantwortlicher; für Rechnungsinhalte sind wir eigener Verantwortlicher im Rahmen des Vertrags (Art. 6 Abs. 1 lit. b)
2. Daten: Rechnungspositionen, Preise, Lieferant; auf Rechnungen ggf. Namen von Fahrern/Ansprechpartnern – werden nicht übernommen
3. Kassendaten (Plus-Tarif): nur Artikelumsätze, keine Gästedaten, keine Kartendaten
4. Unterauftragsverarbeiter: Hosting EU, Dokumenten-KI mit EU-Verarbeitung, Kassenschnittstelle (ready2order)
5. Speicherdauer: Positionsdaten solange Vertrag läuft; Rechnungsbilder 90 Tage
6. Rechte, Aufsichtsbehörde

## 3. AGB-Kernpunkte (B2B)
- Leistung: Auslesen von Rechnungen, Rezepturkalkulation, Margenalarm, Preisvorschläge
- **Keine Steuerberatung**, keine Gewähr für Steuersätze im Einzelfall; Satzlogik mit Datum
- Preisvorschläge sind unverbindliche Rechenergebnisse; Betrieb entscheidet
- **Kartellklausel:** keine Nutzung fremder Kundendaten für Preise
- Preise 49 €/89 € je Monat, Einrichtung 149 € optional; monatlich kündbar
- Haftung begrenzt (nicht bei Vorsatz, grober Fahrlässigkeit)

## 4. Rechtliche Risiken

| # | Risiko | Quelle | Umgang |
|---|---|---|---|
| 1 | Falscher Steuersatz in Kalkulation | § 12 Abs. 2 UStG (7 % Speisen ab 2026) | Kennzeichen je Position, Netto-Logik |
| 2 | Unzulässige Preisangaben auf Karte | PAngV; IHK-Merkblatt | nur Endpreise |
| 3 | Preisabstimmung über Plattform | Art. 101 AEUV, § 1 GWB | nur eigene Kosten |
| 4 | Lesefehler OCR → falsche Marge | BGB §§ 280 | Plausibilitätsprüfung, Bestätigung bei großen Sprüngen |
| 5 | Steuerberatung | §§ 2, 5 StBerG | Satzlogik informativ, Verweis Steuerbüro |
| 6 | Kassen-API-Bedingungen | ready2order Partnerbedingungen | dokumentierte Schnittstelle |
| 7 | Provision an Vertriebspartner | Transparenz | im Partnervertrag offenlegen |
| 8 | Personennamen auf Rechnungen | Art. 5 DSGVO | nicht übernehmen |

## 5. Was die Anwältin prüfen muss
1. Kartellklausel und Produktgrenze
2. Abgrenzung zur Steuerberatung bei Menü-Aufteilung
3. AGB und Partnervertrag ready2order

Budget: 700–1.200 € (Schätzung).

## 6. Ehrlicher Stand
Kein Wirtsgespräch zu diesen Punkten; ob Großhändler-XML bei kleinen Betrieben ankommt oder im Kundenportal liegen bleibt, ist offen.

Quellen: ihk.de/dresden „Dauerhafte Steuersenkung auf Speisen seit 1. Januar in Kraft"; grantthornton.de „Gastronomie ab 2026: 7 Prozent für Speisen, 19 Prozent für Getränke"; ihk.de/rheinhessen „Preisangaben auf Getränke- und Speisekarten"; Art. 101 AEUV; § 1 GWB.
