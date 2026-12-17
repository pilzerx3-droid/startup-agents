# FanKasse: Vertiefung: Rechtstexte und Risiken

## Was v2 anders macht

v1 behandelte Verbraucherrecht, Datenschutz, Preisangaben und ZAG. Zwei Grundlagen fehlten: die Lizenz der Software, auf der FanKasse aufbaut, und die Zahlungslogik „Karte jetzt, Abbuchung später".

### Fund 1: Die pretix-Lizenz bestimmt das Geschäftsmodell
pretix steht unter AGPLv3 mit einer zusätzlichen pretix-Ausnahme. Laut Lizenz-FAQ (docs.pretix.eu):
- Eigene, geschlossene Plugins sind erlaubt, aber **nur für eigene Veranstaltungen** (eigenes Unternehmen/Konzern), mit pretix-Link im Footer.
- Wird ein Plugin in einer **SaaS-Umgebung** installiert oder pretix **für andere betrieben**, müssen Quellcode inklusive Änderungen und installierter Plugins **unter der pretix-Lizenz verfügbar** gemacht werden; der Link muss für Besucher leicht auffindbar sein. Für eigene Plugins empfiehlt pretix **Apache 2.0**.

FanKasse betreibt Vorverkäufe für **mehrere Clubs**. Das ist kein „eigene Veranstaltungen"-Fall.

**Entscheidung:** Das Schwellen-Plugin wird **offen unter Apache 2.0** veröffentlicht. Unser Geschäft ist nicht der Code (100–300 Zeilen Logik), sondern: Club-Netzwerk in Leipzig, Betrieb und Support, Fan-Kommunikation, die 1-€-Gebühr. Alternative wäre ein Vertrag mit der pretix GmbH (Enterprise-Lizenz bzw. Plugin im Hosted-Angebot); das frage ich parallel an, weil ein offizielles Plugin auf pretix Hosted Vertrieb an viele Clubs ohne eigenen Server ermöglicht.

### Fund 2: „Karte jetzt, abbuchen später" ist eine händlerinitiierte Zahlung
Stripe (Dokumentation „Save a card and charge it later") verlangt, die Karte mit erklärtem Verwendungszweck zu speichern (`setup_credential_usage = unscheduled`) und beim späteren Abbuchen ohne Kunde (`off_session`) den Zweck anzugeben. Jeder Verwendungsfall muss dem Kunden beim Speichern **offengelegt** werden. Unter PSD2 läuft die Speicherung mit starker Kundenauthentifizierung; die spätere Belastung gilt als händlerinitiiert. Die Bank kann trotzdem eine erneute Bestätigung verlangen.

**Produktregeln:**
- Reservierung = Karte speichern mit 3-D-Secure + Zustimmungstext: „Ich stimme zu, dass FanKasse im Auftrag von [Club] meine Karte mit [Preis] belastet, falls das Konzert bis [Datum] bestätigt wird. Wird es nicht bestätigt, wird nichts abgebucht und die Karte gelöscht."
- Bei Zusage: Abbuchung off-session. Verlangt die Bank Bestätigung, bekommt der Fan einen Link mit **48 Stunden** Frist; danach verfällt die Reservierung. Diese Ausfallquote (Schätzung 5–10 %) kommt in die Pilotrechnung zur No-Show-Annahme hinzu.
- **Kein Pre-Auth-Hold**: Kartenreservierungen laufen nach wenigen Tagen ab, unsere Schwellen-Fristen sind länger.
- Gelder fließen über Stripe Connect direkt an den Club; FanKasse verwahrt kein Geld (ZAG).

### Rollen und Verbraucherrecht
- **Veranstalter ist der Club**; FanKasse ist technischer Dienstleister und Vermittler und nennt den Veranstalter auf jeder Seite.
- Reservierung ist **noch kein Kaufvertrag**; Vertrag entsteht mit Bestätigung und Abbuchung. Widerrufsrecht entfällt für termingebundene Freizeitveranstaltungen (§ 312g Abs. 2 Nr. 9 BGB).
- **Gesamtpreis inkl. 1 € Servicegebühr** wird von Anfang an angezeigt (PAngV § 3).
- Absage nach Bestätigung: Erstattung durch den Club; im Club-Vertrag geregelt.

## 1. Impressum (Entwurf, § 5 DDG)
```
FanKasse – [Vorname Nachname], [Straße Nr.], [PLZ] Leipzig
hallo@[domain].de · [Telefon] · Einzelunternehmen · USt-IdNr. [folgt]
Wir nehmen nicht an Verbraucherschlichtung teil (§ 36 VSBG).
Software basiert auf pretix (Link), Quellcode des FanKasse-Plugins: [Link]
```

## 2. Datenschutzerklärung (Gliederung)
1. Rollen: Club Verantwortlicher für Ticketkauf; FanKasse Auftragsverarbeiter, für Fan-Konto und Erinnerungen eigener Verantwortlicher
2. Daten: Name, E-Mail, Karten-Token (keine Kartendaten bei uns, nur bei Stripe), Reservierungen
3. Weitergabe an Bands nur mit gesonderter Einwilligung (Newsletter der Band)
4. Unterauftragsverarbeiter: Hosting EU, Stripe (Zahlungen; teils USA, DPF), E-Mail EU
5. Speicherdauer: nicht bestätigte Reservierung → Karte nach Fristende gelöscht; Tickets 10 Jahre Buchhaltung beim Club
6. Rechte, Aufsichtsbehörde (Sachsen)

## 3. AGB-Kernpunkte
- **Fan-Bedingungen:** Reservierung, Schwelle, Frist, spätere Abbuchung, Bestätigungslink, Gebühr 1 €, Veranstalter = Club
- **Club-Vertrag:** Slots, Schwelle, Auszahlung über Stripe Connect, Absage/Erstattung, im Pilot 0 % Clubgebühr
- Haftung begrenzt; Ausfall von Stripe/pretix kein Mangel

## 4. Rechtliche Risiken

| # | Risiko | Quelle | Umgang |
|---|---|---|---|
| 1 | Lizenzverstoß pretix | AGPLv3 + pretix-Ausnahme, Lizenz-FAQ | Plugin offen (Apache 2.0) |
| 2 | Spätere Belastung scheitert | PSD2/SCA; Stripe CoF-Regeln | 3-D-Secure beim Speichern, 48-h-Link |
| 3 | Unklare Zustimmung zur Belastung | Kartennetzregeln, § 675j BGB | klarer Zustimmungstext |
| 4 | Gesamtpreis falsch | PAngV § 3 | Gebühr im Gesamtpreis |
| 5 | Verwahrung von Kundengeld | ZAG | Stripe Connect direkt an Club |
| 6 | Unklare Veranstalterrolle | BGB, Ticketrecht | Club als Veranstalter ausweisen |
| 7 | Fan-Daten an Bands | Art. 6, 7 DSGVO | getrennte Einwilligung |
| 8 | Absage nach Bestätigung | BGB §§ 275, 326 | Erstattung durch Club, Vertrag |

## 5. Was die Anwältin prüfen muss
1. Fan-Bedingungen inkl. Zustimmungstext
2. Club-Vertrag (Veranstalterrolle, Erstattung)
3. Lizenzhinweise (pretix-Pflichten)

Budget: 700–1.200 € (Schätzung).

## 6. Ehrlicher Stand
Kein Club- oder Fan-Gespräch zu diesen Punkten. Wie viele Fans eine Karte für ein noch unbestätigtes Konzert hinterlegen, ist die zentrale offene Annahme.

Quellen: docs.pretix.eu/trust/licensing/faq; docs.stripe.com „Save a card and charge it later"; BGB § 312g; PAngV § 3; ZAG.
