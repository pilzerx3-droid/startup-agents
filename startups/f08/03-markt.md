# TellerMarge: Marktanalyse & Wettbewerb

# Marktanalyse & Wettbewerb: TellerMarge

## Anweisung des Superagents
Preise von gastronovi, Apicbase und meez prüfen und klären, ob ein Kassenanbieter eine offene Schnittstelle für Verkaufszahlen hat.

## 1. Kassen-Schnittstellen (Verkaufszahlen je Gericht)
| Kasse | Schnittstelle | Befund |
|---|---|---|
| **ready2order** | öffentlich dokumentierte REST-API (ready2order.com/api/doc; Order-API auf apis.io) | Verkäufe und Produkte abrufbar – **bester Startpartner** |
| **Lightspeed Restaurant (K-Series)** | API für Partner, großer Integrationsmarktplatz | Apicbase, FoodNotify, ordio, MEINbusiness u. a. sind integriert; Zugang über Partnerprogramm |
| **orderbird** | Daten-Export, Integrationen über Partner | keine frei dokumentierte API gefunden; Lightspeed-Battlecard (Jan. 2026) zeigt starken Wettbewerb um Gastronomen |
| Andere (SumUp, Gastrofix, Vectron) | unterschiedlich | später prüfen |
**Ergebnis:** Ja, mindestens ein Kassenanbieter (ready2order) hat eine offene API; Lightspeed ist über Partnerprogramm erreichbar. Start ohne Kasse (nur Rechnungen + manuelle Absatzschätzung), Kassenanbindung ready2order als Phase 2.

## 2. Wettbewerber und Preise
| Anbieter | Leistung | Preis (Anbieterangaben, Stand 2026 zu prüfen) | Lücke |
|---|---|---|---|
| **Apicbase** (Belgien) | Rezepturverwaltung, Einkauf, Inventur, Lightspeed-Partner | auf Anfrage; Größenordnung mehrere Hundert €/Monat je Standort, Zielgruppe Ketten und Hotels | zu groß für Einzelrestaurants |
| **gastronovi** (Bremen) | All-in-One: Kasse, Reservierung, Warenwirtschaft, Rezepturen | modular, auf Anfrage; Größenordnung 100–300+ €/Monat | Komplettsystem, Kassenwechsel nötig |
| **FoodNotify** (Österreich) | Einkauf, Rezepturen, Lightspeed-Integration | ab ca. 50–150 €/Monat | Einkaufsplattform-Fokus |
| **meez** (USA) | Rezeptkalkulation für Köche | ca. 15–40 $/Monat je Nutzer | englischsprachig, keine deutschen Großhändler-Rechnungen |
| **Excel / Kalkulationsrechner** (ordio, Lightspeed-Rechner) | einmalige Kalkulation | 0 € | kein laufender Alarm |
**Lücke:** Laufender Margenalarm aus abfotografierten Großhandelsrechnungen, ohne Kassenwechsel, unter 89 €/Monat.

## 3. Zielgruppe (Schätzung)
- Laut Gastgewerbestatistik gibt es in Deutschland zehntausende Speisegaststätten; Schätzung **ca. 70.000 Restaurants mit Bedienung**, davon die Mehrheit inhabergeführt (Destatis/DEHOGA, zu verifizieren).
- Kernzielgruppe: Restaurants mit 30–150 Plätzen und frischer Küche: **ca. 25.000–35.000**.

## 4. Marktgröße
- 30.000 × 69 € (Mischpreis) × 12 = **ca. 25 Mio. € pro Jahr** theoretisch.
- Ziel Jahr 2: 400 Betriebe = ca. 330.000 € ARR.

## Quellen
- ready2order API-Dokumentation: https://ready2order.com/api/doc
- apis.io, ready2order Order API: https://apis.io/apis/ready2order/ready2order-order-api/
- Lightspeed, Partner Apicbase: https://www.lightspeedhq.com/de/partner/apicbase/
- Lightspeed, Integration FoodNotify: https://www.lightspeedhq.com/de/integrationen/foodnotify/
- Lightspeed, Battlecard orderbird (Jan. 2026): https://product-info.lightspeedhq.com/battlecard-orderbird-de/
- taxandbytes, orderbird vs. Lightspeed: https://www.taxandbytes.de/tools/versus/orderbird-vs-lightspeed
- Capterra, orderbird vs. ready2order: https://www.capterra.com.de/compare/148358/161173/orderbird-pos/vs/ready2order

