# SchnellZusage: Vertiefung: Finanzplan und Förderung

# SchnellZusage – Finanzplan 36 Monate und Förderung (Runde 2)

Stand: 18.12.2026. Kunden-, Preis- und Kostenzahlen sind **Schätzungen** von Sophie. Preis- und Förderangaben mit Quelle unten.

## Was sich gegenüber Runde 1 ändert
Runde 1: 180 Betriebe, Break-even Monat 19, ca. 20.000 € Bedarf. Zwei Kosten fehlten:
1. **SMS kosten echtes Geld.** Twilio verlangt für eine SMS nach Deutschland 0,112 $ je Segment; günstigere Anbieter wie Sinch liegen bei ca. 0,08 €. Ein Betrieb mit 8 offenen Stellen und 2 Entscheidern verschickt grob 80–120 SMS im Monat (Erinnerungen, Ein-Klick-Entscheidungen). Das sind ca. 7–12 € je Betrieb und Monat (Schätzung). Die Bruttomarge sinkt damit auf **ca. 80 %**. Alternative zum Testen: Push-Nachricht per E-Mail-Link oder Teams statt SMS als günstige Standardeinstellung, SMS nur bei Eskalation.
2. **Abhängigkeit von JOIN.** Ohne Listung als JOIN-Integration bleibt nur der Postfach-Modus (49 €), der schwerer zu verkaufen ist. Das vorsichtige Szenario rechnet ohne JOIN-Kanal.

## Annahmen (alle Schätzungen)
| Annahme | Basis (mit JOIN-Listung) | Vorsichtig (ohne JOIN) |
|---|---|---|
| Neue zahlende Betriebe pro Monat (M4–6 / M7–12 / Jahr 2 / Jahr 3) | 3 / 5 / 7 / 8 | 2 / 3 / 4 / 5 |
| Umsatz je Betrieb (49 € Postfach, 79 € Add-on) | 65 € | 60 € |
| Abwanderung pro Monat | 3 % | 4 % |
| Bruttomarge (SMS, Hosting, Zahlungsgebühren) | 80 % | 80 % |
| Kosten je gewonnenem Betrieb | 280 € | 350 € |
| Fixkosten Jahr 1 / ab Jahr 2 | 280 € / 380 € | gleich |
| Gehalt | M7–12: 1.500 €, ab M13: 2.500 € | gleich |
| Startkapital | 3.000 € | 3.000 € |

## Verlauf – Basisszenario
| Monat | Betriebe | Umsatz/Monat | Kosten/Monat | Ergebnis/Monat | Kasse kumuliert |
|---|---|---|---|---|---|
| 6 | 9 | 568 € | 1.234 € | -666 € | -283 € |
| 12 | 35 | 2.282 € | 3.636 € | -1.354 € | -11.715 € |
| 18 | 68 | 4.434 € | 5.727 € | -1.293 € | -23.622 € |
| 24 | 96 | 6.227 € | 6.085 € | 142 € | -26.230 € |
| 30 | 124 | 8.082 € | 6.736 € | 1.346 € | -21.735 € |
| 36 | 148 | 9.627 € | 7.045 € | 2.582 € | -9.225 € |

**Break-even inklusive Gehalt: Monat 24** (Runde 1: Monat 19). **Höchster Finanzierungsbedarf: ca. 26.400 € in Monat 23.**

**Vorsichtig (ohne JOIN):** 80 Betriebe nach 36 Monaten, 4.800 €/Monat, **kein Break-even**, Bedarf über 58.000 €. Ohne JOIN-Partnerschaft trägt SchnellZusage keine Vollzeitstelle.

## Ehrliches Fazit
SchnellZusage ist das schwächste Finanzmodell meiner bisherigen Pläne. Es lohnt sich nur, wenn **(a)** JOIN uns listet und **(b)** Betriebe für Auto-Löschung und AGG-Dokumentation mehr zahlen. Deshalb die Gesprächsfrage der Weisung: „Würden Sie für automatische Löschung nach 6 Monaten und eine AGG-sichere Absage-Dokumentation 20 € mehr im Monat zahlen?“ Bestätigt gilt das, wenn 3 von 5 Betrieben Ja sagen. Dann steigt der Durchschnittspreis auf ca. 80 € und der Break-even rückt nach meiner Rechnung um rund 5 Monate nach vorn (Schätzung).

## Förderung und Finanzierung
| Weg | Höhe | Voraussetzungen | Passt? |
|---|---|---|---|
| **Gründungszuschuss** | 6 Monate ALG I + 300 €, dann 9 Monate 300 € | ALG I mit mind. 150 Resttagen, fachkundige Stellungnahme, hauptberuflich ≥ 15 h | Ja, falls Anspruch; deckt gut die Hälfte des Bedarfs. |
| **Gründungsstipendium.NRW** | 1.200 €/Monat, 12 Monate | Wohnsitz/Sitz NRW, innovatives Angebot, Jury, Antrag vor Gewerbeanmeldung | Möglich bei Gründung in NRW. |
| **KfW ERP-Gründerkredit StartGeld** | bis 125.000 € über die Hausbank | tragfähiges Konzept | Für die restliche Lücke; erst nach JOIN-Zusage sinnvoll. |
| **EXIST** | – | Hochschulanbindung | Nein. |

## Weisung: Muster-Betriebsvereinbarung (eine Seite)
**Betriebsvereinbarung über den Einsatz von SchnellZusage im Bewerbungsprozess** (§ 87 Abs. 1 Nr. 6 BetrVG)
1. **Zweck:** SchnellZusage dient ausschließlich dazu, Bewerbungen schneller zu bearbeiten. Eine Leistungs- oder Verhaltenskontrolle von Beschäftigten ist ausgeschlossen.
2. **Gegenstand:** Benachrichtigungen an Fachabteilungen, Ein-Klick-Entscheidungen, SLA-Ampel je Stelle.
3. **Auswertungen:** Die SLA-Ampel zeigt Bearbeitungszeiten **je Stelle und Prozessschritt**, nicht je Person. Personenbezogene Auswertungen über Entscheider sind technisch deaktiviert.
4. **Benachrichtigungen:** SMS und E-Mails enthalten keine Bewerberdaten, nur Stelle, Kürzel und einen Link mit Anmeldung. Benachrichtigungen werden nur zwischen 7 und 19 Uhr an Werktagen versandt.
5. **Löschung:** Bewerberdaten werden 6 Monate nach Absage automatisch gelöscht. Talentpool nur mit Einwilligung.
6. **Zugriff:** Personalabteilung und die jeweils zuständige Fachabteilung. Der Betriebsrat erhält auf Anfrage eine Übersicht der Rollen.
7. **Änderungen:** Neue Funktionen, die Auswertungen über Beschäftigte ermöglichen könnten, werden vor dem Einschalten mit dem Betriebsrat abgestimmt.
8. **Laufzeit:** unbefristet, kündbar mit 3 Monaten Frist; Nachwirkung bis zu einer neuen Vereinbarung.

*Muster ohne Gewähr; vor dem Einsatz von einer Fachanwältin für Arbeitsrecht prüfen lassen.*

## Quellen
- Twilio SMS-Preise Deutschland: https://www.twilio.com/de-de/sms/pricing/de
- SMS-Preisvergleich Deutschland: https://sent.dm/resources/germany-sms-pricing
- Gründungszuschuss: https://www.arbeitsagentur.de/arbeitslos-arbeit-finden/arbeitslosengeld/gruendungszuschuss-beantragen
- Gründungsstipendium.NRW: https://recht.nrw.de/lrmb/verwaltungsvorschrift/01102026-richtlinie-ueber-die-gewaehrung-von-stipendien-zur-foerderung/

