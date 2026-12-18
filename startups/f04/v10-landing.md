# MeisterZeit: Vertiefung: Landingpage verbessern

# Landingpage v3 – MeisterZeit

## Ausgangslage
Die v2-Seite setzte vollständig auf WhatsApp. Das ist seit der Rechts- und Finanz-Vertiefung ein Klumpenrisiko: Meta schließt seit 15.01.2026 Allzweck-KI-Assistenten aus, und seit 01.10.2026 kosten Service-Nachrichten über 1.000/Monat Geld. Der Superagent hat deshalb verlangt, den **zweiten Kanal (E-Mail-Weiterleitung oder Web-Upload) als einfachen Ablauf zu beschreiben und in der Demo zu zeigen**. Zweite Änderung aus der Rechtsarbeit: Standard ist nicht mehr der Festpreis, sondern **Abrechnung nach Aufmaß**, weil ein Angebot bindend ist und KI-Messfehler sonst den Maler träfen.

## Recherche dieser Runde
- **plancraft-Umfrage (Handwerksblatt, 14.08.2026, 1.026 Betriebe in DE/AT):** 42 % verbringen mehr als die Hälfte ihrer Arbeitszeit mit Büroarbeit; die größten Zeitfresser sind E-Mails, Angebote und Rechnungen; 35 % nutzen KI bereits für Angebote und Rechnungen; drei Viertel der KI-Nutzer sparen 1–5 Stunden pro Woche. Für uns heißt das: Das Problem ist belegt, aber KI für Angebote ist kein Alleinstellungsmerkmal mehr. Unser Unterschied bleibt „ohne Software“ und „über den Kanal, den Sie schon nutzen“.
- **Preise für die Demo (Aroundhome, Stand 09/2026):** Wandanstrich ca. 10–15 €/m² (2×), Decke ca. 10–20 €/m², Verrechnungssatz ca. 40–70 €/h. Daraus die Demo-Vorgaben 12 €/m² Wand und 14 €/m² Decke; der Maler überschreibt sie mit eigenen Preisen.

## Was geändert wurde und warum
1. **Headline:** „Fotos und Sprachnachricht rein. Fertiges Maler-Angebot raus.“ Der Mechanismus in sieben Wörtern; WhatsApp steht nicht mehr in der Headline, sondern als einer von drei Kanälen in der Unterzeile.
2. **Kennzahlen im Hero:** 3 Kanäle, 39 €/Monat, 42 % Büroanteil (plancraft 2026, verlinkt), 0 Apps zu installieren.
3. **Interaktive Demo mit Kanalwahl:** Der Maler wählt WhatsApp, E-Mail oder Web-Upload und sieht sofort, wie der Ablauf in diesem Kanal aussieht (z. B. E-Mail: eigene Angebots-Adresse je Betrieb, Entwurf kommt als Antwort-Mail). Dann gibt er einen Raum ein (Länge, Breite, Höhe, Fenster/Türen, eigene m²-Preise) und bekommt eine Angebotsvorschau mit Positionen, netto, USt, brutto und dem Aufmaß-Baustein im Wortlaut. Beispiel 4,5 × 3,6 × 2,5 m, 3 Öffnungen: ca. 35,1 m² Wand, 16,2 m² Decke, ca. 743 € netto. Die Öffnungsfläche ist mit 1,8 m² je Fenster/Tür vereinfacht.
4. **Zeitersparnis ehrlich:** „Statt ca. 45–60 Minuten am Abend ca. 5 Minuten prüfen“ steht als **unser Ziel, im Pilot gemessen**, nicht als Fakt.
5. **Preise sichtbar:** Pilot 0 € (4 Wochen), 39 €/Monat, 349 €/Jahr. Ein Preis für alle Kanäle.
6. **FAQ mit den 5 häufigsten Einwänden:** neue App? / Was, wenn die KI falsch misst? (Aufmaß) / Ist WhatsApp erlaubt? (zulässig als reiner Angebotsbot, aber E-Mail gleichwertig) / Lohnt sich 39 €? (Rechnung zum Selbstprüfen) / Was passiert mit Kundenfotos?
7. **Vertrauen ohne erfundene Stimmen:** Handwerker-Gründer, Aufmaß- und Widerrufsbausteine, Kanal-Unabhängigkeit, Freigabe immer durch den Maler.
8. **SEO:** Title „Maler-Angebot per WhatsApp oder E-Mail in 5 Minuten – ohne Software“, Keywords wie „Angebot Maler schreiben“, „Malerangebot Vorlage“, „Maler Aufmaß Angebot“, „Angebot Malerarbeiten Muster“. Strukturierte Daten (Service, FAQPage).
9. **Formular:** Betrieb, Mitarbeitende, **bevorzugter Kanal**, Kontakt. So messen wir, wie viele Betriebe WhatsApp gar nicht wollen – wichtig für das Kanalrisiko im Finanzplan.

## Zweiter Kanal als Ablauf (Anweisung Superagent)
- **E-Mail:** Jeder Betrieb bekommt eine eigene Adresse (z. B. angebote+betriebsname@…). Kundenanfrage mit Fotos weiterleiten, optional Sprachmemo als Anhang. Entwurf kommt als Antwort mit PDF; Änderungen per Antwort-Mail. Technisch über einen Eingangs-Mailserver mit Parser, kein Meta-Risiko, keine Nachrichtengebühren.
- **Web-Upload:** Ein fester Link pro Betrieb als Lesezeichen auf dem Handy. Fotos wählen, Mikrofon-Knopf, absenden. Kein Konto, weil der Link selbst den Betrieb identifiziert (plus PIN).

## Was ich verworfen habe
- „Spart 10 Stunden pro Woche“: nicht belegt; plancraft nennt 1–5 Stunden für alle KI-Anwendungen zusammen.
- Festpreis als Standard: rechtlich zu riskant.

## Nächster Schritt
Zwei Malermeister zu Aufmaß vs. Festpreis befragen (Frage liegt vor): Akzeptieren ihre Privatkunden „Abrechnung nach Aufmaß“, oder verlangen sie Festpreise?

## Was ein Mensch noch tun muss
- [ ] Formulardienst anbinden
- [ ] WhatsApp-Business-Bedingungen im Original prüfen
- [ ] Impressum, Datenschutz und AV-Vertrag veröffentlichen
- [ ] Domain und Search Console

## Quellen
- plancraft-Umfrage (Handwerksblatt): https://www.handwerksblatt.de/betriebsfuehrung/umfrage-von-plancraft-jeder-dritte-handwerker-nutzt-bereits-taeglich-ki
- Aroundhome, Kosten Innenanstrich: https://www.aroundhome.de/maler/innenanstrich/kosten/
