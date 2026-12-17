# CRA-Ready: Vertiefung: Kundengespräche vorbereiten

# CRA-Ready – Kundengespräche vorbereiten

## Lage seit dem 11. September 2026
- Seit dem **11.09.2026** gelten die CRA-Meldepflichten (24-Stunden-Frühwarnung, 72-Stunden-Meldung bei aktiv ausgenutzten Schwachstellen). Volle Anforderungen ab **11.12.2027** (PwC, Bitkom).
- **PwC Product Security Survey 2026** (100 Industrieunternehmen, Frühjahr 2026): nur **3 %** sehen sich vollständig CRA-konform; **50 %** haben keinen externen Meldekanal für Sicherheitshinweise, obwohl der CRA einen öffentlich erreichbaren verlangt; **27 %** haben keinen internen Prozess für Produktsicherheitsvorfälle. Kleinere Firmen (<500 Beschäftigte) liegen deutlich zurück: **34 %** haben nicht begonnen (große: 13 %), nur 41 % managen SBOMs (große: 56 %), 46 % haben einen Meldekanal.
- **Bitkom** (10.09.2026): 67 % kennen den CRA, aber nur 29 % verstehen, was er für das eigene Unternehmen bedeutet.
- **Folge:** Unser Einstiegsprodukt sollte mit dem schnellsten sichtbaren Ergebnis beginnen: **öffentlicher Meldekanal + Melde-Playbook in 2 Wochen** (das fehlt der Hälfte), dann SBOM und Monitoring. Das testen wir in den Gesprächen als „Einstiegspaket“.

**Hypothesen:**
- **H1:** Hersteller mit 10–250 Beschäftigten haben seit September keinen geübten Meldeprozess und wissen das.
- **H2:** Sie zahlen 290 €/Monat plus Onboarding, wenn das Ergebnis prüffähig dokumentiert ist; die Kaufentscheidung liegt bei Geschäftsführung oder Leitung Entwicklung.
- **H3:** IHK-Veranstaltungen und IT-Rechtskanzleien liefern Erstgespräche schneller als Kaltakquise.

## 1. Interviewleitfaden (12 Fragen)

Zielgruppe: 10 Geschäftsführungen oder Leitungen Entwicklung/Qualität bei Herstellern vernetzter Produkte (Maschinenbau-Steuerungen, Gebäudetechnik, Medizin-/Laborgeräte ohne MDR-Doppelregime, Consumer-IoT), dazu 3 IT-Rechtskanzleien. 30 Minuten, nach dem tatsächlichen Stand fragen, keine Angst machen.

1. Welche Ihrer Produkte haben digitale Elemente oder Netzwerkverbindung, und wie viele Produktlinien sind das?
2. Wer ist bei Ihnen für den CRA verantwortlich? Seit wann, und mit wie viel Zeit pro Woche?
3. Wie würde heute eine Schwachstellenmeldung von außen bei Ihnen ankommen, und wer würde sie in 24 Stunden bearbeiten?
4. Haben Sie seit dem 11. September schon einen Fall gehabt oder geübt? Was ist passiert?
5. Wissen Sie, welche Open-Source-Komponenten in Ihrer Firmware stecken? Gibt es eine SBOM, und wie wird sie aktuell gehalten?
6. Liefern Ihre Zulieferer SBOMs oder Sicherheitsinformationen? Fragen Ihre Kunden danach?
7. Was haben Sie bisher ausgegeben oder angefragt (Berater, Kanzlei, Tool)? Was war zu teuer oder zu groß?
8. Was wäre die schlimmste Folge, wenn Sie bis Dezember 2027 nicht konform sind (Marktzugang, Kundenverlust, Bußgeld)?
9. (Einstiegspaket zeigen: Meldekanal + Playbook in 2 Wochen, dann SBOM + Monitoring) Was davon hätte für Sie zuerst Wert?
10. Was wäre ein angemessener Monatspreis für eine Produktlinie? Ab wann zu teuer? Wie sehen Sie ein Onboarding von 1.500 €?
11. Wer muss bei Ihnen zustimmen, und aus welchem Budget (IT, Qualität, Entwicklung)?
12. Würden Sie einen 8-Wochen-Pilot zum halben Preis machen, wenn Sie am Ende eine prüffähige Dokumentation haben?

**Kanzlei-Zusatzfragen:** Wie viele Mandanten fragen nach CRA-Umsetzung? Was übernehmen Sie selbst, was verweisen Sie weiter? Wäre eine Umsatzbeteiligung von 15 % oder ein gegenseitiges Empfehlungsmodell passender (berufsrechtlich prüfen)?

**Erfolgsschwellen:** H1 bestätigt, wenn 6 von 10 keinen geübten Meldeprozess haben. H2 bestätigt, wenn 3 von 10 einem Pilot zum halben Preis zustimmen und 5 von 10 290 €/Monat für angemessen halten. H3 bestätigt, wenn aus 2 Webinaren mindestens 5 Erstgespräche entstehen (Abbruchkriterium aus dem Launch-Plan).

## 2. Zielkontakte (20 Organisationen und Rollen)

| # | Organisation / Rolle | Zweck | Öffentliche Quelle |
|---|---|---|---|
| 1 | IHK Nürnberg, Digitalisierung (Meldung CRA-Meldepflichten) | Veranstaltung, Mitglieder | ihk-nuernberg.de, Meldung 11.09.2026 |
| 2 | IHK Aschaffenburg, Fachbereich Kommunikationstechnik (Webinar-Reihe CRA) | Webinar-Teilnahme | ihk.de/aschaffenburg |
| 3 | IHK Schwaben / BIHK-Reihe IT-Sicherheit | Webinar-Teilnahme | ihk.de/schwaben |
| 4 | IHK Hagen, Digitalrecht (CRA-Seite) | NRW-Zugang | ihk.de/hagen |
| 5 | IHK Köln, Digitalisierung (ITS 5 CRA) | NRW-Zugang | ihk.de/koeln |
| 6 | IHK München, Informationssicherheit | Ratgeber, Veranstaltungen | ihk-muenchen.de |
| 7 | IHK Dresden / BSI-Umfrage zum CRA | Kontakt zum BSI-Umfrageteam, Marktdaten | ihk.de/dresden |
| 8 | BSI, Referat Cyber Resilience Act | offizielle Auslegung | bsi.bund.de |
| 9 | ZVEI, Fachbereich Cybersecurity (Positionspapier CRA 2026) | Elektroindustrie-Hersteller | zvei.org, Positionspapier 18.03.2026 |
| 10 | VDMA, Industrial Security | Maschinenbau-Hersteller | VDMA-Handout CRA (DGUV-Fachausschuss) |
| 11 | Bitkom, Arbeitskreis Security | Netzwerk, Studie | bitkom.org, Positionspapier CRA 15 Szenarien |
| 12 | VDE TIC (Prüfstelle, News „CRA erster Meilenstein“) | Partner für Konformitätsbewertung | vde.com/tic-de |
| 13 | usd AG (CRA-Beratung) | Wettbewerber/Partner für Pentests | usd.de |
| 14 | PwC Product Cyber Security (Survey-Team) | Daten, mögliche Weiterleitung kleiner Fälle | pwc.de |
| 15 | KPMG Österreich (Insight CRA-Meldepflichten) | Marktsicht DACH | kpmg.com/at |
| 16 | Protiviti (Whitepaper CRA) | Marktsicht | protiviti.com |
| 17 | IT-Rechtskanzleien mit CRA-Schwerpunkt (3 Kanzleien, über Fachanwalt-IT-Recht-Suche) | Partnerkanal | Anwaltssuche der Kammern |
| 18 | Mittelstand-Digital Zentren (z. B. Mittelstand-Digital Zentrum Ruhr-OWL) | kostenlose Workshops für KMU | mittelstand-digital.de |
| 19 | Geschäftsführungen von Herstellern vernetzter Produkte, 10–250 Beschäftigte (10 Firmen, aus Aussteller-/Mitgliederlisten) | Interviews | ZVEI/VDMA-Mitgliederverzeichnisse, Messe-Ausstellerlisten |
| 20 | Fachpresse: borncity, it-daily, heise Security | Sichtbarkeit mit Fallstudie | Websites |

## 3. Anschreiben

### E-Mail an Hersteller
**Betreff:** CRA-Meldepflicht seit September: Haben Sie einen öffentlichen Meldekanal? 20 Minuten Austausch

Guten Tag,

seit dem 11. September 2026 müssen Hersteller aktiv ausgenutzte Schwachstellen binnen 24 Stunden melden. Laut PwC Product Security Survey 2026 hat die Hälfte der Industrieunternehmen noch keinen externen Meldekanal, bei kleineren Firmen hat ein Drittel noch nicht begonnen.

Ich bin David und baue CRA-Ready, ein Pflichtenpaket für kleine Hersteller: Meldekanal und Playbook in 2 Wochen, danach SBOM und Schwachstellen-Monitoring. Bevor wir Piloten starten, möchte ich verstehen, wo Sie stehen. Hätten Sie 20 Minuten? Sie bekommen eine kurze Checkliste zu Ihrem Stand.

Viele Grüße, David – CRA-Ready

### LinkedIn (an Leitung Entwicklung/Produktsicherheit)
Hallo, ich spreche mit kleineren Herstellern vernetzter Produkte darüber, wie sie die CRA-Meldepflicht seit September praktisch umsetzen. Hätten Sie 20 Minuten für einen Erfahrungsaustausch? Ich teile die Ergebnisse anonymisiert. David

### Telefon-Leitfaden (nach IHK-Webinar)
1. „Guten Tag, David von CRA-Ready. Wir waren beide im CRA-Webinar der IHK. Haben Sie 2 Minuten?“
2. „Wie weit sind Sie mit der Meldepflicht? Gibt es einen Meldekanal und eine zuständige Person?“
3. „Was war für Sie im Webinar die größte offene Frage?“
4. „Darf ich Ihnen in 20 Minuten zeigen, wie wir das für kleine Hersteller in 2 Wochen aufsetzen?“
5. Einwand „Machen wir mit unserer Kanzlei“: „Sehr gut. Wer übernimmt die technische Seite, also SBOM und Monitoring? Da arbeiten wir mit Kanzleien zusammen.“
6. Notiz: Produktlinien, Stand Meldekanal/SBOM, Budgetträger, Pilotinteresse.

## 4. Menschen-Checkliste
- Zu 2 IHK-Webinaren anmelden (Anweisung Superagent): Aschaffenburg-Reihe und BIHK-Reihe.
- Vermögensschadenhaftpflicht-Angebot einholen, bevor Piloten starten.
- Muster-Meldekanal (security.txt + Formular) als Demo aufsetzen.

## Quellen
- PwC: Pressemitteilung „Nur 3 Prozent der deutschen Industrieunternehmen sind vollständig auf den CRA vorbereitet“ (11.09.2026)
- Bitkom: Presseinformation „Cyber Resilience Act: 3 von 10 Unternehmen vorbereitet“ (10.09.2026)
- IHK Nürnberg, Aschaffenburg, Schwaben, Hagen, Köln, München, Dresden: CRA-Seiten 2026
- ZVEI Positionspapier CRA (18.03.2026); VDE TIC „CRA erster Meilenstein“

