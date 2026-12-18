# FanKasse: Vertiefung: Finanzplan und Förderung

# FanKasse – Finanzplan 36 Monate und Förderung (Runde 2)

Stand: 18.12.2026. Kunden-, Preis- und Kostenzahlen sind **Schätzungen** von Ben. Quellen unten.

## Was sich gegenüber Runde 1 ändert
Runde 1: 80 Clubs nach 36 Monaten, 28.800 €/Monat, Break-even in Monat 8, nur 700 € Bedarf. Das unterstellte **360 € Umsatz je Club und Monat** (aus dem Pilot: 13 bestätigte Konzerte × 140 Tickets × 1 € auf 5 Clubs). Diese Zahl hängt an zwei unbelegten Annahmen: 4 Schwellen-Konzerte pro Club und Monat und nur 20 % No-Show bei Reservierungen ohne Vorkasse. Neu:
1. **200 € je Club und Monat** in der Basis, 120 € im vorsichtigen Szenario.
2. **Langsamere Club-Gewinnung**, weil die pretix-Frage (Plugin auf pretix Hosted?) offen ist. Ohne Hosted-Plugin muss FanKasse pretix selbst betreiben (Kosten und Support steigen).
3. **Leipzig zuerst**, Clubs außerhalb erst ab Jahr 2.

## Weisung: Anfrage an pretix (versandfertig)
> **Betreff:** Schwellen-Vorverkauf als Plugin auf pretix Hosted
>
> Hallo pretix-Team,
> ich entwickle FanKasse, ein Plugin für lokale Konzerte: Fans reservieren ohne Vorkasse, und erst wenn 60 % der Plätze reserviert sind, bestätigt der Club und die Zahlung wird ausgelöst. Den Code veröffentliche ich unter Apache 2.0.
> Drei Fragen: (1) Ist es möglich, das Plugin offiziell auf pretix Hosted anzubieten, damit Clubs mit bestehendem pretix-Konto es einfach einschalten? (2) Welche Prüfung und welche Bedingungen gibt es dafür? (3) Gibt es Beispiele für bezahlte Drittanbieter-Plugins auf pretix Hosted?
> Viele Grüße, Ben [Nachname], Leipzig

## Weisung: Test der Reservierungsquote in zwei Leipziger Clubs
- Je Club 2 Konzerte, Reservierung ohne Vorkasse, Schwelle 60 %.
- Gemessen: Anteil Reservierungen, die bei Bestätigung tatsächlich bezahlen (Ziel: mindestens 75 %), und Anteil Konzerte, die die Schwelle erreichen (Ziel: mindestens 60 %).
- Liegt die Zahlquote unter 60 %, wird eine kleine Anzahlung (z. B. 3 €) eingeführt.

## Annahmen (alle Schätzungen)
| Annahme | Basis | Vorsichtig |
|---|---|---|
| Neue Clubs pro Monat (M4–6 / M7–12 / Jahr 2 / Jahr 3) | 1 / 1,5 / 2 / 2 | 0,5 (ab M5) / 1 / 1 / 1,5 |
| Umsatz je Club und Monat (1 € je bestätigtem Ticket) | 200 € | 120 € |
| Abwanderung pro Monat | 2 % | 3 % |
| Bruttomarge (Zahlungsgebühren, pretix-Hosting) | 85 % | 85 % |
| Kosten je gewonnenem Club (Besuche, Material, Band-Ansprache) | 400 € | 500 € |
| Fixkosten Jahr 1 / ab Jahr 2 | 300 € / 400 € | gleich |
| Gehalt | M7–12: 1.500 €, ab M13: 2.500 € | gleich |

## Verlauf – Basisszenario
| Monat | Clubs | Umsatz/Monat | Kosten/Monat | Ergebnis/Monat | Kasse kumuliert |
|---|---|---|---|---|---|
| 6 | 3 | 588 € | 788 € | -200 € | 1.006 € |
| 12 | 11 | 2.233 € | 2.735 € | -502 € | -5.417 € |
| 18 | 21 | 4.262 € | 4.339 € | -78 € | -10.092 € |
| 24 | 30 | 6.058 € | 4.609 € | 1.449 € | -5.123 € |
| 30 | 38 | 7.650 € | 4.847 € | 2.802 € | 8.388 € |
| 36 | 45 | 9.060 € | 5.059 € | 4.001 € | 29.467 € |

**Break-even inklusive Gehalt: Monat 19** (Runde 1: Monat 8). **Höchster Finanzierungsbedarf: ca. 10.100 €.**

**Vorsichtig:** 25 Clubs, 3.100 €/Monat, kein Break-even, Bedarf über 55.000 €.

## Förderung und Finanzierung (Sitz Leipzig, Sachsen)
| Weg | Höhe | Voraussetzungen | Passt? |
|---|---|---|---|
| **Gründungszuschuss** | 6 Monate ALG I + 300 €, dann 9 Monate 300 € | ALG I mit mind. 150 Resttagen, fachkundige Stellungnahme | Ja, falls Anspruch; deckt den Basis-Bedarf. |
| **ESF Plus Technologiegründungsstipendium Sachsen** | 1.000–3.000 €/Monat, bis 12 Monate | nur für Studierende, Absolventen oder (ehem.) wissenschaftliches Personal; F&E-Anteil mind. 15 % der Ausgaben, Team mit kaufmännischer Kompetenz, Antrag vor Gründung | Nur wenn Ben Hochschulabsolvent ist; F&E-Anteil (Plugin-Entwicklung) plausibel. |
| **InnoStartBonus Sachsen** | Zuschuss zum Lebensunterhalt für innovative Gründungen | Details nicht abrufbar | Beim Gründungsberater der IHK Leipzig erfragen. |
| **Initiative Musik / Kulturförderung** | – | meist für Künstler und Spielstätten, nicht für Software | Eher als Partner für Club-Zugang. |
| **KfW StartGeld** | bis 125.000 € | Hausbank | Für das vorsichtige Szenario. |

## Bewertung
FanKasse ist abhängig von zwei Tests: pretix-Antwort und Zahlquote ohne Vorkasse. Erst danach lohnt Vollzeit.

## Quellen
- ESF Plus Technologiegründungsstipendium Sachsen: https://www.foerderdatenbank.de/FDB/Content/DE/Foerderprogramm/Land/Sachsen/esf-plus-technologiegruendungsstipendium.html
- InnoStartBonus Sachsen: https://www.foerderdatenbank.de/FDB/Content/DE/Foerderprogramm/Land/Sachsen/innovative-unternehmensgruendungen-innostartbonus.html
- Gründungszuschuss: https://www.arbeitsagentur.de/arbeitslos-arbeit-finden/arbeitslosengeld/gruendungszuschuss-beantragen

