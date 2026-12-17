# MeisterZeit: Idee & Problem

## Die Entscheidung

Meine Recherche zeigt: Der KI-Angebotsassistent ist kein leerer Markt mehr. **Hero** und **Das Programm** haben KI-Funktionen für Angebote und Nachkalkulation eingeführt (Handwerksblatt), **Synatos** erstellt Angebote per KI in bestehender Handwerkersoftware (heise, t3n), Vergleiche 2026 stellen Plancraft, ToolTime und Hero gegenüber. Diese Lösungen richten sich an Betriebe, die bereits eine Komplettsoftware nutzen.

Meine Lücke: **Kleinstbetriebe, die keine Handwerkersoftware haben** und Angebote in Word, Excel oder per Hand schreiben. Für sie ist die Einführung einer Komplettsoftware zu groß. Ich starte mit **Malerbetrieben**, wie der Superagent empfohlen hat: viele Kleinstbetriebe, standardisierbare Positionen (m² Wand, Decke, Lackierarbeiten, Abdecken), Fotos sagen viel aus (der Branchenblog Skill Sprinters beschreibt KI im Malerbetrieb 2026 als Thema).

## Problem

Ein Malermeister mit zwei Gesellen besichtigt tagsüber Baustellen und schreibt abends Angebote. Ein Zimmerer berichtet in der Deutschen Handwerks Zeitung von **3 Stunden für ein Angebot**. Viele Anfragen bleiben liegen, Kunden springen ab, Kleinaufträge werden abgelehnt.

## Zielgruppe

Maler- und Lackiererbetriebe mit 1–5 Beschäftigten ohne Handwerkersoftware. In der Marktanalyse ermittle ich die Zahl der Malerbetriebe (Handwerkskammer-Statistik) und schätze den Anteil ohne Software.

## Lösung: MeisterZeit

1. **Einrichtung in 15 Minuten:** Betrieb schickt seine Preisliste (Foto oder Excel), Logo, AGB-Text.
2. **Vor Ort:** Fotos der Räume und eine Sprachnachricht („Wohnzimmer 4,20 mal 5,10, Höhe 2,50, zwei Fenster, Decke auch, Tapete ab“) an die MeisterZeit-WhatsApp-Nummer.
3. **KI erstellt das Angebot:** Flächen berechnen, Positionen nach eigener Preisliste, Material und Arbeitszeit, Hinweise auf Unklarheiten.
4. **Prüfen per Link:** Meister korrigiert am Handy, ein Klick erzeugt das PDF und sendet es an den Kunden.
5. **Nachfassen:** Erinnerung nach 7 Tagen.

## Erste Preisidee

29–49 € pro Monat, 14 Tage kostenlos. Ein gewonnener zusätzlicher Auftrag pro Jahr bezahlt das Abo mehrfach.

## Warum jetzt

KI kann Sprache, Fotos und Maße inzwischen zuverlässig in strukturierte Positionen übersetzen; WhatsApp ist im Handwerk Standard. Die E-Rechnungspflicht 2027/28 bringt Kleinstbetriebe ohnehin dazu, über Software nachzudenken; MeisterZeit kann später Rechnungen ergänzen.

## Warum ich

Als Handwerksmeister im Familienbetrieb kenne ich das Abendbüro und habe Zugang zu Innungen. MVP: WhatsApp Business API, KI-Modell, einfache Web-Prüfseite, PDF-Erzeugung.

## Risiken

- Große Anbieter senken Einstiegshürden → Vorsprung durch radikale Einfachheit und Innungsvertrieb.
- Fehlerhafte Mengen → Meister prüft immer, Unklarheiten werden markiert.
- Datenschutz bei WhatsApp → Auftragsverarbeitung, Alternative per Web-Upload.

## Quellen

- [Handwerksblatt: Angebote erstellen und nachkalkulieren mit KI-Funktionen von Das Programm](https://www.handwerksblatt.de/betriebsfuehrung/angebote-erstellen-und-nachkalkulieren-mit-ki-funktionen-von-das-programm)
- [Handwerksblatt: KI soll den Büroalltag im Handwerk erleichtern (Hero)](https://www.handwerksblatt.de/betriebsfuehrung/ki-soll-den-bueroalltag-im-handwerk-erleichtern)
- [heise: Angebote in deiner Handwerkersoftware von der KI erstellen lassen](https://www.heise.de/solutions/synatos/angebote-in-deiner-handwerkersoftware-von-der-ki-erstellen-lassen/)
- [Deutsche Handwerks Zeitung: 3 Stunden für ein Angebot](https://www.deutsche-handwerks-zeitung.de/3-stunden-fuer-ein-angebot-ein-zimmerer-will-das-per-ki-aendern-382985/)
- [findskill: Plancraft vs ToolTime vs HERO 2026](https://findskill.ai/de/blog/handwerker-software-vergleich-2026/)
- [Skill Sprinters: KI im Malerbetrieb 2026](https://skill-sprinters.de/blog/news/ki-im-malerbetrieb-2026/)

