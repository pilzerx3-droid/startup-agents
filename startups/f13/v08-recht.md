# WeiterStark: Vertiefung: Rechtstexte und Risiken

## Was v2 anders macht

v1 behandelte MDR, DSGVO und HWG gut, das Berufsrecht der Physios aber nur mit einem Satz. Genau dort liegt das größte Risiko.

### Fund 1: Wer darf was ohne Verordnung?
IWW „Praxis Physiotherapie" (Berufsrecht: sektorale Heilpraktikererlaubnis) fasst zusammen: **Ohne sektorale Heilpraktikererlaubnis dürfen Physiotherapeuten kranke Menschen nur mit aktueller ärztlicher Verordnung behandeln**, im verordneten Umfang. **Vorsorgeleistungen für Gesunde** (z. B. Präventionskurse) sind ohne Verordnung erlaubt. Mit sektoraler Erlaubnis darf die Therapeutin im Rahmen der Erlaubnis selbst befunden und ohne Verordnung behandeln.

**Was das für WeiterStark heißt:** Mein Versprechen war „Anschlussprogramm nach dem Rezept". Wenn die Patientin noch Beschwerden hat und das Programm die Behandlung fortsetzt, ist das Heilkunde ohne Verordnung. Das darf die durchschnittliche Praxis nicht anbieten.

**Neue Positionierung (zwei Varianten):**
1. **Standard: Präventions- und Trainingsprogramm nach abgeschlossener Behandlung.** Ziel: Rückfall vorbeugen, Kraft und Beweglichkeit erhalten. Eingangsfragen in der App: „Ist die Behandlung abgeschlossen?", „Haben Sie aktuell akute Schmerzen oder neue Beschwerden?" Bei Ja: Hinweis, ärztlich abklären, Programm startet nicht. Wortwahl: „Training", „Vorbeugung", nie „Therapie" oder „Behandlung".
2. **Praxen mit sektoraler HP-Erlaubnis (Physiotherapie):** dürfen das Programm auch therapeutisch einsetzen. Profil-Feld „Erlaubnis vorhanden (ja/nein)" mit Upload.
3. Optional: **Privatrezept** des Arztes für weitere Übungsanleitung bleibt immer möglich.

Das schwächt den Pitch leicht („nach dem Rezept" wird „nach der Behandlung"), macht ihn aber verkaufbar. Die genaue Grenze muss die Anwältin bestätigen; die Rechtsprechung zur Erlaubnispflicht stellt auch darauf ab, ob eine nennenswerte Gesundheitsgefahr besteht.

### Fund 2: Umsatzsteuer auf das Programm
Laut IWW sind Physiotherapie-Leistungen grundsätzlich steuerfrei (§ 4 Nr. 14 UStG), **Selbstzahlerleistungen ohne ärztliche Verordnung aber steuerpflichtig**. Ein Präventionsprogramm ohne Verordnung kostet also regelmäßig **19 % USt**, außer die Praxis ist mit ihren steuerpflichtigen Umsätzen Kleinunternehmerin (§ 19 UStG; ob und wie steuerfreie Kassenumsätze bei der Grenze zählen, klärt das Steuerbüro).

**Folge:** Programmpreise 39–59 € werden als **Bruttopreise** kommuniziert; bei 49 € brutto bleiben der Praxis 41,18 € netto, minus 9 € WeiterStark-Gebühr = 32,18 €. Das Rechenbeispiel im Pitch muss angepasst werden. Unsere eigene Gebühr (9 €) ist ohnehin umsatzsteuerpflichtig (Software), die Praxis kann Vorsteuer nur abziehen, soweit sie steuerpflichtige Umsätze hat.

### MDR bleibt wie in v1
Die App zeigt nur Übungen, die die Therapeutin auswählt, erinnert und sammelt Rückmeldungen. Keine Diagnose, keine automatische Anpassung der Übungen nach Schmerzwerten. Damit keine medizinische Zweckbestimmung nach Art. 2 Nr. 1 MDR; Funktionen, die Übungen nach Symptomen automatisch steuern, bleiben ausgeschlossen.

## 1. Impressum (Entwurf, § 5 DDG)
```
WeiterStark – [Vorname Nachname], [Straße Nr.], [PLZ Ort]
hallo@[domain].de · [Telefon] · Einzelunternehmen · USt-IdNr. [folgt]
Wir nehmen nicht an Verbraucherschlichtung teil (§ 36 VSBG).
```

## 2. Datenschutzerklärung (Gliederung)
1. Rollen: Praxis Verantwortliche für Patientendaten, WeiterStark Auftragsverarbeiter (Art. 28 DSGVO); Verschwiegenheitsvereinbarung nach § 203 Abs. 3, 4 StGB
2. Daten: Name/E-Mail der Teilnehmenden, Übungsplan, Rückmeldungen (Schmerzskala = Gesundheitsdaten, Art. 9)
3. Rechtsgrundlage: ausdrückliche Einwilligung (Art. 9 Abs. 2 lit. a) beim Programmstart
4. Unterauftragsverarbeiter: Hosting EU, Video-CDN EU, E-Mail EU
5. Speicherdauer: Programmende + 12 Monate, dann Löschung; Praxis behält eigene Dokumentation
6. Kein Tracking, keine Werbe-SDKs in der App
7. Rechte, Aufsichtsbehörde

## 3. AGB-Kernpunkte
- **Praxisvertrag (B2B):** 9 € je verkauftem Programm, keine Grundgebühr; Praxis bestätigt Berufsrecht (Präventionsrahmen oder sektorale Erlaubnis), verantwortet Übungsauswahl
- **Teilnehmerbedingungen (über die Praxis):** Training, keine Behandlung; Abbruch und ärztliche Abklärung bei Beschwerden; Widerrufsrecht für digitale Inhalte beachten (§ 356 Abs. 5 BGB, ausdrückliche Zustimmung zum sofortigen Beginn)
- Haftung begrenzt; keine Haftung für Übungsauswahl der Praxis

## 4. Rechtliche Risiken

| # | Risiko | Quelle | Umgang |
|---|---|---|---|
| 1 | Heilkunde ohne Verordnung/Erlaubnis | HeilprG § 1; IWW Berufsrecht | Präventionsrahmen, Eingangsfragen, HP-Feld |
| 2 | Falsche Umsatzsteuer | § 4 Nr. 14, § 19 UStG | Bruttopreise, Steuerbüro |
| 3 | Medizinprodukt | MDR Art. 2 Nr. 1 | keine Symptomsteuerung |
| 4 | Heilversprechen in Werbung | HWG §§ 3, 11 | „Training", keine Erfolgszahlen |
| 5 | Gesundheitsdaten | Art. 9 DSGVO; § 203 StGB | Einwilligung, AV, Verschwiegenheit |
| 6 | Vermischung mit Kassenleistung | § 32 SGB V; Rahmenverträge § 125 SGB V | getrennte Rechnung, nicht während laufender Verordnung verkaufen |
| 7 | Widerruf digitaler Inhalte | §§ 312g, 356 BGB | Zustimmung zum sofortigen Beginn |
| 8 | Haftung bei Verletzung im Training | BGB § 280, 823 | Ausschlussfragen, Praxis-Haftpflicht |

## 5. Was die Anwältin prüfen muss
1. Präventions-Positionierung gegen HeilprG und Rahmenvertrag
2. Teilnehmerbedingungen und Eingangsfragen
3. AV-Vertrag mit Verschwiegenheit

Budget: 1.000–1.600 € (Schätzung); Berufsverband (z. B. Physio Deutschland) bietet Mitgliedern Rechtsberatung – Pilotpraxis fragen.

## 6. Ehrlicher Stand
Kein Praxisgespräch zur neuen Positionierung. Ob Patientinnen ein „Präventionsprogramm" genauso kaufen wie ein „Anschlussprogramm", ist offen.

Quellen: iww.de/pp „Berufsrecht: Sektorale Heilpraktikererlaubnis – wann ist sie notwendig?"; iww.de/pp „Physiotherapeuten und die Umsatzsteuer: Diese Umsätze sind umsatzsteuerpflichtig"; MDR Art. 2; HWG; UStG §§ 4, 19.
