# FanKasse: Marktanalyse & Wettbewerb

# Marktanalyse & Wettbewerb: FanKasse

## Anweisung des Superagents
Zahlungsabwicklung klären (Vorautorisierung, SEPA) und Gebühren von Eventim Light, Pretix und tixly finden.

## 1. Ticketing-Wettbewerber und Gebühren (Anbieterseiten und Vergleiche 2026, Werte zu verifizieren)
| Anbieter | Modell | Gebühren-Größenordnung | Einordnung |
|---|---|---|---|
| **pretix** (Heidelberg, Open Source) | Self-Service-Ticketing, auch selbst hostbar | gebührenbasiert im **niedrigen einstelligen Prozentbereich je Ticket** (Preisseite pretix.eu), Self-Hosting kostenlos | bei kleinen Clubs beliebt, offene API |
| **Eventim Light** | Self-Service von CTS Eventim | Gebühr je Ticket, meist an Käufer weitergegeben (OMR Reviews: Preisseite) | Reichweite über Eventim |
| **tixly** | Ticketing für Kultur und Clubs | Gebühr je Ticket/Lizenz | Kultur-Fokus |
| **Ticket Tailor, Ticket Fairy, Eventbrite** | internationale Self-Service-Systeme | Festgebühr je Ticket (Ticket Tailor) bzw. Prozent + Fix | Vergleiche bei Rework und Ticket Fairy (2026) |
**Erkenntnis:** Ticketing ist **günstig, austauschbar und gut besetzt** (drweb „Event-Ticketing-Systeme Vergleich 2026“, vergleich.org). FanKasse darf kein weiteres Ticketing sein. Rolle: **Slot- und Schwellen-Modul**, das Fan-Reservierungen sammelt und bei Erreichen der Schwelle den Verkauf im bestehenden Ticketing (zuerst pretix wegen offener API) auslöst.

## 2. Zahlungsabwicklung
| Variante | Wie | Problem | Bewertung |
|---|---|---|---|
| Karten-Vorautorisierung | Betrag wird reserviert, bei Zusage eingezogen | Autorisierungen verfallen typischerweise nach etwa **7 Tagen**; Slots brauchen 3–6 Wochen | nur für kurze Fenster |
| SEPA-Lastschrift-Mandat | Fan erteilt Mandat, Einzug bei Zusage | Rücklastschriften möglich, Vertrauen nötig | machbar, Risiko |
| **Reservierung ohne Zahlung + Kaufaufforderung** | Fan reserviert kostenlos; bei Schwelle kommt ein Kauflink mit 48 h Frist | Teil der Reservierungen springt ab | **einfachste Lösung, Start damit** |
| Gutschein-Modell | Fan zahlt sofort, bei Absage automatische Rückerstattung | Rückerstattungsgebühren, Aufwand | später |
**Entscheidung:** Start mit kostenloser Reservierung und 48-h-Kaufaufforderung; Schwelle auf Basis „verbindlicher Käufe“ statt Reservierungen kalibrieren (z. B. 80 Reservierungen ≈ 50 Käufe, im Pilot messen). Damit entfällt das Zahlungsproblem, das Songkick Detour hatte.

## 3. Leipzig als Startmarkt
- Clubs und Spielstätten sind über die **LiveKomm** (Bundesverband der Musikspielstätten) und lokale Clubnetzwerke sowie das **Clubkataster** (Bestandserfassung von Spielstätten) auffindbar. Ziel: Liste aller Spielstätten mit 100–300 Plätzen in Leipzig erstellen und 10 ansprechen, um 5 zu gewinnen.

## 4. Marktgröße (Schätzung)
- Deutschland: mehrere Hundert kleine Clubs und Spielstätten; je Club 4 schwache Wochentage pro Monat.
- 300 Clubs × 4 Slots × 120 Tickets × 1 € = **ca. 1,7 Mio. € pro Jahr** an Fan-Gebühren (theoretisch).

## Quellen
- pretix, Preise: https://www.pretix.eu/about/en/pricing
- OMR Reviews, Eventim Light Preise: https://omr.com/en/reviews/product/eventim-light/pricing
- drweb, Event-Ticketing-Systeme Vergleich 2026: https://www.drweb.de/event-ticketing-systeme-vergleich/
- Rework, Eventbrite vs. Ticket Tailor 2026: https://resources.rework.com/de/tools/events/eventbrite-vs-ticket-tailor
- Ticket Fairy, Ticketing-Software-Vergleich 2026: https://www.ticketfairy.com/de/event-ticketing/event-ticketing-software-comparison
- Ticket Fairy, Eventim-Alternativen: https://www.ticketfairy.com/compare/ticketing/eventim-alternatives
- vergleich.org, Ticketportale: https://www.vergleich.org/ticketportale/

