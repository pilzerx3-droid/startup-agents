# SchichtStart: Vertiefung: Rechtstexte und Risiken

## Was v2 anders macht

v1 nannte Mitbestimmung, Freiwilligkeit, Open-Data-Lizenz und Haftung. v2 macht daraus konkrete Regeln und prüft die Besonderheit der Pflegebranche: Viele Heime sind kirchlich.

### Fund 1: Weniger Daten, als ich dachte
Für die Frühwarnung brauche ich **keine Wohnadresse**. Es reicht die Verbindung, die die Beschäftigte ohnehin nimmt: Starthaltestelle, Zielhaltestelle, übliche Abfahrt. Diese trägt sie **freiwillig** in der App ein (Einwilligung im Arbeitsverhältnis nur wirksam bei echter Freiwilligkeit, § 26 Abs. 2 BDSG; Freiwilligkeit liegt nahe, wenn die Beschäftigte einen Vorteil hat, hier: früh gewarnt werden und Fahrgemeinschaft finden).

**Produktregeln:**
- **Arbeitgeber sieht keine Wege**, nur je Schicht: „Ausfallrisiko: ja/nein" und die Zahl betroffener Personen. Namen erst, wenn die Beschäftigte selbst „Ich schaffe es nicht" meldet.
- Fahrgemeinschaften: Kontakt nur nach beidseitiger Zustimmung.
- Kein Standort-Tracking per GPS.
- Damit wird es schwer, SchichtStart als Überwachung von Verhalten oder Leistung einzusetzen. Mitbestimmung bleibt trotzdem: Eine technische Einrichtung, die objektiv **geeignet** ist, Verhalten zu überwachen, ist mitbestimmungspflichtig (§ 87 Abs. 1 Nr. 6 BetrVG). Die Datensparsamkeit macht die Betriebsvereinbarung aber kurz.

### Fund 2: Kirchliche Träger haben eigenes Datenschutzrecht
Laut Dr. Datenschutz gilt das **Gesetz über den Kirchlichen Datenschutz (KDG)** für alle katholischen Einrichtungen, ausdrücklich auch die Caritas; evangelische Einrichtungen (Diakonie) haben das **DSG-EKD**. Die Grundsätze ähneln der DSGVO, die Auftragsverarbeitung regelt § 29 KDG, es gibt **eigene kirchliche Datenschutzaufsichten** und **kirchliche Datenschutzgerichte**. Die neue KDG-Fassung wurde im November 2025 beschlossen. Statt Betriebsrat ist die **Mitarbeitervertretung (MAV)** nach MAVO bzw. MVG zuständig.

**Folge:**
- **AV-Vertrag in zwei Fassungen**: DSGVO und KDG/DSG-EKD (kirchliche Muster verlangen oft, dass sich der Dienstleister der kirchlichen Aufsicht unterwirft; das prüft die Anwältin).
- **MAV-Kurzinfo** statt Betriebsratsvorlage für kirchliche Träger.
- Im Vertrieb an Heime als erste Frage: „Sind Sie kirchlich, kommunal oder privat?"

### Fund 3: Fahrplandaten-Lizenz
DB-Fahrplandaten (Fahrplan-API über DB OpenData) stehen unter **CC BY 4.0** (laut Dokumentation eines GTFS-Projekts, das das DB-OpenData-Portal zitiert): Nutzung **auch kommerziell** erlaubt, **Namensnennung Pflicht**, kein Anschein, dass DB uns unterstützt. Echtzeitdaten zu Ausfällen kommen teils über andere Schnittstellen (DB API Marketplace, Verbund-GTFS-RT, z. B. MobiData BW) mit **eigenen Nutzungsbedingungen**; diese lese ich je Quelle vor Pilotstart und dokumentiere sie.

## 1. Impressum (Entwurf, § 5 DDG)
```
SchichtStart – [Vorname Nachname], [Straße Nr.], [PLZ Ort]
hallo@[domain].de · [Telefon] · Einzelunternehmen · USt-IdNr. [folgt]
Wir nehmen nicht an Verbraucherschlichtung teil (§ 36 VSBG).
Fahrplandaten: © DB [bzw. Quelle], Lizenz CC BY 4.0.
```

## 2. Datenschutzerklärung (Gliederung)
1. Rollen: Arbeitgeber Verantwortlicher, SchichtStart Auftragsverarbeiter (DSGVO bzw. KDG § 29/DSG-EKD)
2. Daten: Name, Schicht (aus Dienstplan-Schnittstelle), freiwillig: Start-/Zielhaltestelle, übliche Abfahrt, Handynummer für Warnung
3. Keine Wohnadresse, kein GPS
4. Rechtsgrundlage: Einwilligung (§ 26 Abs. 2 BDSG bzw. kirchliches Pendant), jederzeit widerruflich ohne Nachteil
5. Empfänger: Arbeitgeber nur aggregiert; Fahrgemeinschaft nur nach Zustimmung
6. Unterauftragsverarbeiter: Hosting EU, SMS EU, Dienstplan-Partner
7. Speicherdauer: Pendelangaben bis Widerruf/Austritt; Warnungen 30 Tage
8. Rechte, zuständige Aufsicht (staatlich oder kirchlich)

## 3. AGB-Kernpunkte (B2B)
- Leistung: Ausfallerkennung, Vorabendwarnung, Fahrgemeinschafts-Vorschläge
- **Keine Garantie für Verkehrsdaten**, keine Haftung für Verspätungen
- Preise: Weg A 99 €/Standort/Monat; Weg B Lizenz über Dienstplananbieter
- Arbeitgeber verpflichtet sich: Freiwilligkeit, keine Nachteile bei Nichtnutzung, Mitbestimmung einholen
- Haftung begrenzt

## 4. Rechtliche Risiken

| # | Risiko | Quelle | Umgang |
|---|---|---|---|
| 1 | Überwachung von Beschäftigten | § 87 Abs. 1 Nr. 6 BetrVG; MAVO/MVG | keine Wege für Arbeitgeber, Kurz-BV |
| 2 | Unwirksame Einwilligung | § 26 Abs. 2 BDSG | Vorteil für Beschäftigte, kein Nachteil bei Nein |
| 3 | Falsches Datenschutzrecht bei Kirchen | KDG (Nov. 2025), DSG-EKD | zwei AV-Fassungen |
| 4 | Lizenzverstoß Fahrplandaten | CC BY 4.0; Nutzungsbedingungen je API | Namensnennung, Quellenregister |
| 5 | Fehlwarnung / verpasste Warnung | BGB § 280 | Hinweis, Haftungsgrenze |
| 6 | Fahrgemeinschaft: Haftung bei Unfall | BGB, Kfz-Haftpflicht | nur Kontakt vermitteln, kein Fahrdienst |
| 7 | Telefonnummern privat | Art. 5 DSGVO | nur für Warnung |
| 8 | Partnerbedingungen Dienstplananbieter | Partnervertrag | Schnittstelle nur wie vereinbart |

## 5. Was die Anwältin prüfen muss
1. AV-Vertrag in DSGVO- und KDG/DSG-EKD-Fassung
2. Einwilligungstext und Kurz-BV/MAV-Info
3. Nutzungsbedingungen der Echtzeit-Quellen

Budget: 1.000–1.600 € (Schätzung).

## 6. Ehrlicher Stand
Kein Gespräch mit Heimleitung, MAV oder Dienstplananbieter. Wie viele Beschäftigte ihre Verbindung freiwillig eintragen, ist die wichtigste offene Annahme.

Quellen: dr-datenschutz.de „Kirchliches Datenschutzgesetz (KDG)"; katholisches-datenschutzzentrum.de KDG-Beschlussfassung Nov. 2025; github.com/fredlockheed/db-fv-gtfs (Lizenzhinweis DB OpenData, CC BY 4.0); BDSG § 26; BetrVG § 87.
