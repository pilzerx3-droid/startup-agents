# MeisterZeit: Vertiefung: Rechtstexte und Risiken

## Was v2 anders macht

v1 behandelte WhatsApp nur als Datenschutzthema und die Haftung mit einem Satz. Für v2 habe ich drei Quellen gelesen, die das Produkt direkt betreffen.

### Fund 1: WhatsApp-Regel für KI-Anbieter
Meta hat die WhatsApp Business Solution Terms geändert: Für bestehende Nutzer gilt seit **15. Januar 2026**, dass „AI Providers", deren **Kernprodukt** ein KI-Assistent ist, die Business API nicht nutzen dürfen. Erlaubt bleiben strukturierte Geschäftsaufgaben wie Bestellbestätigung, Kundenservice, Buchung und Verkauf, bei denen die KI eine untergeordnete Rolle spielt (Zusammenfassung von respond.io, TechCrunch 18.10.2025; Originalbedingungen bei Meta noch selbst lesen).

**Folge für MeisterZeit:** Der Kunde ist der Malerbetrieb, nicht ein Endnutzer, der mit einer KI plaudert. Die Nummer gehört MeisterZeit bzw. später dem Betrieb, der Zweck ist ein Geschäftsprozess (Angebot erstellen). Trotzdem begrenze ich bewusst:
- Der Bot beantwortet **nur** angebotsbezogene Nachrichten; freie Fragen („Schreib mir eine E-Mail an…") werden abgelehnt.
- Jede Unterhaltung endet in einem Angebot oder einer Übergabe an einen Menschen.
- **Notfallkanal:** Upload-Link per SMS/E-Mail, falls Meta die Nummer sperrt. Ein Plattformrisiko dieser Größe darf nicht das ganze Geschäft tragen.

### Fund 2: Angebot ist bindend
Die Handwerkskammer Frankfurt-Rhein-Main (Merkblatt Kostenvoranschlag 09/2025) unterscheidet klar: Ein **Angebot** ist rechtlich bindend, ein **Kostenvoranschlag** grundsätzlich unverbindlich. Bei einem Kostenvoranschlag darf der Kunde kündigen, wenn eine wesentliche Überschreitung droht (§ 649 BGB; Richtwert 15–20 %, Ausnahme bis 25 %), und der Betrieb muss eine drohende Überschreitung unverzüglich anzeigen.

**Folge:** Wenn die KI aus einem Foto 38 m² statt 52 m² Wandfläche liest, trägt der Maler beim Festpreis-Angebot den Verlust. Deshalb:
- Standardvorlage: **„Angebot – Abrechnung nach tatsächlichem Aufmaß"** mit Einheitspreisen; Mengen sind als „geschätzt nach Fotos" markiert.
- Alternativ wählbar: „Kostenvoranschlag (unverbindlich)" mit Hinweis auf die Anzeigepflicht.
- Festpreis nur, wenn der Inhaber die Mengen selbst bestätigt hat (Pflicht-Häkchen).

### Fund 3: Fernabsatz
Schickt der Maler das Angebot per WhatsApp an eine Privatperson und kommt der Vertrag ohne persönliches Treffen zustande, ist das ein Fernabsatzvertrag (§ 312c BGB) mit 14 Tagen Widerrufsrecht. Ohne Belehrung verlängert es sich auf bis zu 12 Monate und 14 Tage (§ 356 Abs. 3 BGB). **MeisterZeit fügt bei Privatkunden automatisch die Muster-Widerrufsbelehrung (Anlage 1 zu Art. 246a EGBGB) und das Formular für den vorzeitigen Arbeitsbeginn ein.** Das ist für viele kleine Betriebe ein echter Zusatznutzen.

## 1. Impressum (Entwurf, § 5 DDG)
```
MeisterZeit – [Vorname Nachname], [Straße Nr.], [PLZ Ort]
hallo@[domain].de · [Telefon] · Einzelunternehmen · USt-IdNr. [folgt]
Keine Teilnahme an Verbraucherschlichtung (§ 36 VSBG); Kunden sind Betriebe.
```

## 2. Datenschutzerklärung (Gliederung)
1. Rollen: Für Fotos und Kundendaten der Maler ist der **Betrieb Verantwortlicher**, MeisterZeit Auftragsverarbeiter (Art. 28 DSGVO, AV-Vertrag Pflicht)
2. Daten: Fotos aus Wohnungen (können Personen, Familienfotos, Medikamente zeigen), Sprachnachrichten (Stimme), Name/Adresse des Endkunden, Preisliste des Betriebs
3. Datensparsamkeit: Fotos nur zur Mengenschätzung, Löschung 30 Tage nach Angebotsversand; Sprachnachricht nach Transkription löschen; Hinweis an Betriebe „keine Personen fotografieren"
4. Unterauftragsverarbeiter: Meta (WhatsApp Business Platform), BSP, Spracherkennung, Sprachmodell, Hosting – Liste mit Sitz; Drittland USA über EU-US Data Privacy Framework (Art. 45 DSGVO)
5. Keine Nutzung zum Training, keine Werbung
6. Rechte, Aufsichtsbehörde

## 3. AGB-Kernpunkte (B2B)
- Leistung: Entwurf von Angeboten/Kostenvoranschlägen aus Fotos, Sprache und Preisliste; **Inhaber prüft und gibt frei**, MeisterZeit versendet nichts ohne „OK"
- Keine Gewähr für Mengen, Preise oder Rechtstexte im Einzelfall; Vorlagen sind Muster
- Preis 39 €/Monat, 349 €/Jahr; monatlich kündbar
- Plattformvorbehalt: Ausfall von WhatsApp ist kein Mangel; Ersatzkanal wird gestellt
- Haftung auf 12 Monatsentgelte begrenzt (nicht bei Vorsatz, grober Fahrlässigkeit, Körperschäden)

## 4. Rechtliche Risiken

| # | Risiko | Quelle | Umgang |
|---|---|---|---|
| 1 | Sperre der WhatsApp-Nummer | WhatsApp Business Solution Terms (AI Providers, ab 15.01.2026) | Zweck eng halten, Ersatzkanal SMS/E-Mail |
| 2 | Bindendes Angebot mit falschen Mengen | HWK-Merkblatt; §§ 631, 649 BGB | Aufmaß-Vorlage, Pflicht-Häkchen für Festpreis |
| 3 | Fehlende Widerrufsbelehrung | §§ 312c, 312g, 356 BGB; Art. 246a EGBGB | Baustein automatisch bei Privatkunden |
| 4 | Fotos mit Personen/Gesundheitsdaten | Art. 5, 9 DSGVO | Hinweis, 30-Tage-Löschung |
| 5 | Drittlandtransfer Meta/KI | Art. 44 ff. DSGVO | DPF-Zertifizierung prüfen, EU-Modelle bevorzugen |
| 6 | Großhändler-Provision | UWG, Kartellrecht unkritisch; Transparenz | Provision im Vertrag offenlegen |
| 7 | KI-Kompetenz | AI Act Art. 4 | Kurzanleitung für Betriebe |
| 8 | E-Rechnung (später bei Rechnungsfunktion) | § 14 UStG | erst relevant, wenn Rechnungen dazukommen |

## 5. Was die Anwältin prüfen muss
1. Angebotsvorlage „Abrechnung nach Aufmaß" und Kostenvoranschlag-Variante
2. Widerrufsbaustein und Formular „vorzeitiger Beginn"
3. AV-Vertrag inkl. Meta als Unterauftragsverarbeiter
4. Einordnung unter den WhatsApp-Bedingungen (alternativ schriftliche Anfrage beim BSP)

Budget: 900–1.500 € (Schätzung); Handwerkskammer-Rechtsberatung für die Vorlagen ist für Mitgliedsbetriebe oft kostenlos – Pilotbetrieb fragen.

## 6. Ehrlicher Stand
Kein Gespräch mit einem Maler zu diesen Punkten. Ob Betriebe „Abrechnung nach Aufmaß" bei Privatkunden akzeptieren oder lieber Festpreise schreiben, ist unbekannt.

Quellen: respond.io „WhatsApp general-purpose chatbots ban"; TechCrunch 18.10.2025; hwk-rhein-main.de Merkblatt Kostenvoranschlag 09/2025; BGB §§ 312c, 312g, 356, 649; EGBGB Art. 246a.
