# RetourRadar: Vertiefung: Landingpage verbessern

# Landingpage v3 – RetourRadar

## Ausgangslage
Die v2-Seite erklärte das Produkt, zeigte aber kein Ergebnis. Der Superagent hat zwei Dinge verlangt: einen **Beispiel-Report mit 10 Problemartikeln und Retourenkosten in Euro** und eine **klare Abgrenzung zu günstigen Größentabellen-Apps** (Kiwi Size Chart kostet 0–26,99 $/Monat). Dazu kamen aus dem Finanzplan zwei Korrekturen: Das Vernichtungsverbot ist für unsere Zielshops kein Argument, und der Preisdruck im App Store verlangt, dass wir Geld in Euro zeigen.

## Recherche dieser Runde
- **EHI-Studie Retourenmanagement 2026** (Retail-News, 30.09.2026): 67,8 % der Fashion-Händler melden Retourenquoten über 20 % (Vorjahr 65,3 %); mehr Händler rutschen ins Band 36–50 %. Kosten je Retoure: etwa ein Drittel bis 5 €, je etwa ein Fünftel 5–10 € und 10–20 €. **Mehr als ein Viertel kann die Kosten je Retoure nicht genau angeben.** Gründe nennt der Bericht nicht.
- **Deloitte Consumer Briefing 2026** (Befragung von 1.000 Konsumenten, April 2026): 51 % haben einige bis viele Modeartikel zurückgeschickt; **zwei Drittel nennen vor allem die falsche Größe**, bei Älteren 76 %. 69 % wollen weniger retournieren. Fallbeispiele großer Anbieter mit bis zu 40 % weniger Retouren durch Größenhilfe sind Herstellerangaben – ich übernehme sie bewusst nicht auf die Seite.

## Was geändert wurde und warum
1. **Headline:** „Welche 10 Artikel kosten Sie die meisten Retouren? Wir zeigen es in Euro.“ Eine Frage, die jeder Händler beantworten möchte, und das Versprechen „in Euro“.
2. **Abgrenzung direkt in der Unterzeile:** „Keine Größentabelle für Ihre Kunden, sondern eine Ursachenanalyse für Sie.“ Größentabelle = Hilfe für den Käufer; RetourRadar = Diagnose für den Händler, inklusive Nicht-Größen-Gründen (Farbe, Stoff). Im FAQ zusätzlich: Beides lässt sich kombinieren – wir greifen Kiwi nicht an, wir ergänzen es.
3. **Kennzahlen im Hero:** 2 von 3 nennen Größe (Deloitte), 67,8 % über 20 % Quote (EHI), > 25 % kennen Kosten nicht (EHI), 79 €/Monat.
4. **Interaktiver Beispiel-Report:** Tabelle mit 10 Problemartikeln eines **ausdrücklich fiktiven** Shops (ca. 2.400 Bestellungen/Monat, 9 € je Retoure): Artikel, betroffene Größe, Retourenquote, Kosten pro Monat (71–212 €, Summe 1.282 €). Klick oder Enter auf eine Zeile zeigt Hauptgrund und Vorschlag zur Freigabe (z. B. „Leinenhemd Oversize, M: fällt 1 Nummer größer aus → Hinweis eine Größe kleiner“; „Strickcardigan: Farbe weicht ab → Tageslicht-Foto“). Zwei der zehn Artikel (Cardigan: Farbe, T-Shirt: Stoff) haben bewusst keinen Passform-Grund, um zu zeigen, dass wir mehr als Größen sehen.
5. **Kostenrechner:** Bestellungen, Quote, Kosten je Retoure (Vorgabe 9 €, begründet mit der EHI-Verteilung), Anteil Passform, erwartete Senkung (5/10/20 %). Ergebnis: Passform-Retourenkosten, mögliche Ersparnis, passender Tarif und Saldo. Beispiel 2.400 × 30 % × 60 % × 9 € = 3.888 € Passform-Kosten; 10 % = 389 € Ersparnis vs. 149 € Pro. Ist der Saldo negativ, sagt die Seite das.
6. **Preise sichtbar:** Starter 79 € (bis 300 Retouren), Pro 149 € (bis 1.000), Scale 299 €; erster Report kostenlos.
7. **FAQ mit den 5 häufigsten Einwänden:** eigene Daten-Leute? / Wir haben schon eine Größentabellen-App / Kunden geben keine Gründe an (Umtausch-Muster + Pflichtfeld) / Lohnt sich das? (unter ca. 150 Retouren/Monat meist nicht) / Wie schnell Ergebnisse?
8. **Vertrauen ohne erfundene Stimmen:** Datensparsamkeit mit Shopify-Pflicht-Webhooks, Messung mit Kontrollgruppe, Freigabe der Hinweise (UWG), öffentliche Quellen.
9. **SEO:** Title „Retouren wegen Passform senken – Retouren-Report für Shopify-Modehändler“, Keywords wie „Retourenquote senken Mode“, „Shopify Retouren Analyse“, „Größenberatung Shopify Alternative“, „Retourenkosten berechnen“.
10. **Formular:** Shop-URL, Retouren pro Monat, „Kennen Sie Ihre Kosten je Retoure?“ – die letzte Frage testet die EHI-Aussage direkt bei unseren Leads.

## Wie der Pilot den Rechner ersetzt
Der Rechner arbeitet mit Annahmen; der Pilot ersetzt sie durch Messwerte. In jedem der drei Pilot-Shops teilen wir die Problemartikel zufällig in zwei Hälften: Eine bekommt den freigegebenen Fit-Hinweis, die andere nicht. Nach 8 Wochen vergleichen wir die Retourenquote je Artikel. Erst wenn mindestens zwei Shops eine Senkung von 10 % oder mehr bei den Hinweis-Artikeln sehen, kommt eine Zahl auf die Seite – mit Shop-Erlaubnis und als Spanne.

## Was ich verworfen habe
- „Bis zu 40 % weniger Retouren“: Herstellerangabe großer Anbieter, nicht übertragbar.
- Ein Vergleich mit Preisen der Größen-Apps: Preisvergleich lädt zum Preiskampf ein; wir verkaufen Euro-Ersparnis.

## Was ein Mensch noch tun muss
- [ ] Formulardienst anbinden
- [ ] Shopify-Partnerkonto anlegen (für App-Entwicklung und Test-Shop)
- [ ] Impressum, Datenschutz, AV-Vertrag veröffentlichen
- [ ] Drei Modehändler für den Pilot ansprechen

## Quellen
- EHI-Studie 2026 via Retail-News: https://retail-news.de/ehi-retourenmanagement-2026-fashion-kosten/
- Deloitte Consumer Briefing 2026: https://www.deloitte.com/de/de/our-thinking/industry-thinking/blogs/2026/consumer-industry-briefing-weniger-fashion-retouren-dank-ki.html
