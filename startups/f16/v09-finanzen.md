# PlaytestHub: Vertiefung: Finanzplan und Förderung

# PlaytestHub – Finanzplan 36 Monate und Förderung (Runde 2)

Stand: 18.12.2026. Kunden-, Preis- und Kostenzahlen sind **Schätzungen** von Luca. Quellen unten.

## Was sich gegenüber Runde 1 ändert
Runde 1: 700 Server nach 36 Monaten, 11.200 €/Monat, Break-even Monat 18, ca. 14.100 € Bedarf. Drei Korrekturen:
1. **Höhere Abwanderung (5 %/Monat).** Indie-Teams brauchen Playtest-Feedback vor allem in den Monaten vor einem Release; danach kündigen viele. Das begrenzt die Zahl aktiver Server.
2. **Abrechnung.** Discord bietet Guild-Abonnements an (alle Mitglieder eines Servers erhalten die Funktion), Auszahlungen gibt es für Entwickler in den USA, UK und der EU. Einen festen Prozentsatz, den Discord einbehält, nennt die Entwicklerdokumentation nicht. Bis das geklärt ist, rechne ich mit eigener Abrechnung über einen Zahlungsdienst (ca. 3 % Gebühr) und **15 $ ≈ 12,50 € netto** je Server.
3. **Gehalt erst ab Jahr 2 und dann Teilzeit.** Bei 12,50 € je Server trägt erst eine vierstellige Serverzahl eine volle Stelle.

## Weisung: Test in zwei Playtest-Servern und Mindestquote
- Ablauf: PlaytestHub für zwei Wochen in zwei Discord-Servern kleiner Studios, jeweils mit einer laufenden Playtest-Runde.
- Messgröße: Anteil der aktiven Tester (mindestens eine Nachricht im Zeitraum), die mindestens einmal `/feedback` nutzen.
- **Mindestquote für den Pilot: 25 %.** Begründung (Schätzung): Bei 40 aktiven Testern ergibt das 10 strukturierte Rückmeldungen pro Runde. Darunter lohnt sich die Zusammenfassung kaum gegenüber dem Lesen des Kanals. Liegt die Quote unter 15 %, wird der Bot so geändert, dass er normale Nachrichten im Feedback-Kanal automatisch erfasst (dafür ist der Message Content Intent nötig, ab 10.000 Nutzern mit Antrag).
- Zweite Messgröße: Ob das Studio die Morgen-Liste mindestens an 3 von 5 Tagen öffnet.

## Annahmen (alle Schätzungen)
| Annahme | Basis | Vorsichtig |
|---|---|---|
| Neue zahlende Server pro Monat (M3–6 / M7–12 / Jahr 2 / Jahr 3) | 10 / 20 / 30 / 35 | 5 (ab M4) / 10 / 15 / 18 |
| Umsatz je Server und Monat | 12,50 € | 12 € |
| Abwanderung pro Monat | 5 % | 7 % |
| Bruttomarge (KI-Zusammenfassung, Hosting, Zahlungsgebühren) | 85 % | 85 % |
| Kosten je gewonnenem Server (Community, Game-Jams, Creator) | 30 € | 45 € |
| Fixkosten Jahr 1 / ab Jahr 2 | 200 € / 300 € | gleich |
| Gehalt | Jahr 1: 0 €, Jahr 2: 1.500 €, Jahr 3: 2.500 € | gleich |

## Verlauf – Basisszenario
| Monat | Server | Umsatz/Monat | Kosten/Monat | Ergebnis/Monat | Kasse kumuliert |
|---|---|---|---|---|---|
| 6 | 37 | 464 € | 570 € | -106 € | 1.611 € |
| 12 | 133 | 1.665 € | 1.050 € | 616 € | 2.903 € |
| 18 | 257 | 3.211 € | 3.182 € | 29 € | -9 € |
| 24 | 348 | 4.347 € | 3.352 € | 995 € | 3.692 € |
| 30 | 441 | 5.514 € | 4.677 € | 837 € | 6.381 € |
| 36 | 510 | 6.371 € | 4.806 € | 1.565 € | 14.060 € |

**Break-even inklusive (Teilzeit-)Gehalt: Monat 18.** Die Kasse bleibt praktisch bei null, der Plan braucht kaum Fremdkapital, trägt aber auch nach drei Jahren nur ein knappes Vollzeitgehalt.

**Vorsichtig:** 212 Server, 2.500 €/Monat, kein Break-even, Bedarf ca. 36.000 €.

## Ehrliches Fazit
PlaytestHub ist mit Indie-Studios allein ein solides Nebenprojekt, kein Vollzeit-Startup. Der Weg zu mehr Umsatz ist die in Runde 1 angedachte Erweiterung auf andere Discord-Communities (Open-Source-Projekte, Creator-Server), die ebenfalls Feedback sortieren müssen. Das bleibt eine Hypothese.

## Förderung und Finanzierung
| Weg | Höhe | Voraussetzungen | Passt? |
|---|---|---|---|
| **Gründungsstipendium.NRW** | 1.200 €/Monat, 12 Monate | Sitz NRW, innovatives Angebot, Jury | Möglich. |
| **Start?Zuschuss! Bayern** | 50 %, max. 36.000 € | digitale Gründung in Bayern, Jury | Möglich. |
| **Games-Förderung des Bundes / der Länder** | – | meist für Spieleentwicklung, nicht für Werkzeuge | Prüfen, ob „Games-Infrastruktur“ förderfähig ist; nicht eingeplant. |
| **Gründungszuschuss** | 6 Monate ALG I + 300 €, dann 9 Monate 300 € | ALG I | Falls Anspruch. |

## Quellen
- Discord, App-Monetarisierung (Guild-/User-Abos): https://docs.discord.com/developers/monetization/overview
- Discord, Voraussetzungen für Auszahlungen: https://support-dev.discord.com/hc/en-us/articles/17709085688727
- Gründungsstipendium.NRW: https://recht.nrw.de/lrmb/verwaltungsvorschrift/01102026-richtlinie-ueber-die-gewaehrung-von-stipendien-zur-foerderung/
- Start?Zuschuss! Bayern: https://www.bayernportal.de/dokumente/leistung/1868363232175

