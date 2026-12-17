# RetourRadar: Vertiefung: Rechtstexte und Risiken

## Was v2 anders macht

v1 nannte „Shopify-Bedingungen" und „UWG" als Stichworte. Für v2 habe ich die Primärquellen gelesen.

### Fund 1: Shopify-Pflichten sind konkret und technisch
Laut Shopify-Entwicklerdoku „Privacy law compliance" muss jede App im App Store drei **Pflicht-Webhooks** abonnieren: `customers/data_request`, `customers/redact`, `shop/redact`. Jeder Webhook wird mit 200 bestätigt, die Aktion binnen **30 Tagen** erledigt. `shop/redact` kommt 48 Stunden nach Deinstallation; Händlerdaten müssen binnen 30 Tagen gelöscht werden, soweit kein Gesetz Aufbewahrung verlangt.

**Folge:** Ich baue RetourRadar so, dass die beste Antwort auf diese Webhooks lautet: „Wir haben keine Kundendaten." Konkret:
- Abgefragt werden nur **Bestellposition, Artikel, Variante (Größe), Retourengrund, Datum**. Keine Namen, keine Adressen, keine E-Mail.
- Bestell-IDs werden beim Import gehasht; Rückschluss auf Personen nur im Shop selbst möglich.
- Bei `customers/redact` löschen wir trotzdem alle Zeilen zu dieser Kunden-ID.
- Damit braucht die App voraussichtlich keinen Zugriff auf geschützte Kundenfelder (Name, Adresse), was die Freigabe im App Store vereinfacht. Das muss ich beim Einreichen bestätigen lassen.

Im CSV-Pilot (vor der App) gilt dasselbe: Ich bitte Händler, nur diese Spalten zu exportieren, und gebe eine Exportanleitung mit.

### Fund 2: Vernichtungsverbot ist für meine Zielgruppe (noch) kein Thema
Laut Umweltbundesamt gilt das Vernichtungsverbot der Ökodesign-Verordnung (VO (EU) 2024/1781) für unverkaufte Textilien und Schuhe bei **großen Unternehmen seit 19. Juli 2026**, bei **mittleren ab 19. Juli 2030**; **kleine und Kleinstunternehmen sind ausgenommen**. Retouren werden nur als möglicher Grund für Ausnahmen (Beschädigung) erwähnt.

**Ehrliche Korrektur:** Meine Zielshops (0,5–5 Mio. € Umsatz, meist unter 50 Mitarbeitende) sind klein. Das Vernichtungsverbot ist für sie kein Pflicht-Argument. Ich nehme es aus Pitch und Landingpage; bleibt nur als Ausblick für wachsende Shops.

### Fund 3: Fit-Hinweise und UWG
Ein Hinweis wie „Fällt eine Nummer kleiner aus" ist eine Tatsachenbehauptung über das Produkt. Er muss stimmen (§ 5 UWG, Irreführung). Deshalb:
- Hinweise nur ab **mindestens 30 Retouren** je Artikel mit dem Grund „zu klein/zu groß" und klarer Richtung (> 60 % in eine Richtung).
- Formulierung beschreibend („Viele Kund:innen empfanden das Modell als klein"), nicht als Garantie.
- **Händler gibt jeden Hinweis frei**; RetourRadar schreibt nicht automatisch in den Shop.

## 1. Impressum (Entwurf, § 5 DDG)
```
RetourRadar – [Vorname Nachname], [Straße Nr.], [PLZ Ort]
hallo@[domain].de · [Telefon] · Einzelunternehmen · USt-IdNr. [folgt]
Keine Teilnahme an Verbraucherschlichtung (§ 36 VSBG); nur Geschäftskunden.
```
Das Impressum muss auch im Shopify-App-Listing und in der App erreichbar sein.

## 2. Datenschutzerklärung (Gliederung)
1. Rollen: Händler ist Verantwortlicher für Bestelldaten, RetourRadar Auftragsverarbeiter (Art. 28 DSGVO); für Händler-Kontodaten sind wir Verantwortlicher
2. Daten: Artikel, Variante, Retourengrund, Datum, gehashte Bestell-/Kunden-ID; Händler: Shop-Domain, Kontakt-E-Mail
3. Zweck: Auswertung von Retourengründen, Fit-Hinweise
4. Unterauftragsverarbeiter: Hosting EU, E-Mail-Versand EU; Shopify als Plattform (eigene Verantwortlichkeit)
5. Löschung: Pflicht-Webhooks; 30 Tage nach Deinstallation alles gelöscht; Rechnungen 10 Jahre
6. Kein Tracking von Endkunden, keine Weitergabe, kein Verkauf von Daten
7. Rechte, Aufsichtsbehörde

## 3. AGB-Kernpunkte (B2B)
- Leistung: Dashboard Retourengründe, Problem-Artikel-Warnung, Hinweisvorschläge
- Preis: Starter 79 €, Pro 149 €, Scale 299 € je Monat (Abrechnung über Shopify Billing API im App-Store-Fall)
- **Kein Erfolgsversprechen** zur Retourenquote; Pilotwerte als Beispiel gekennzeichnet
- Händler verantwortet Inhalte auf Produktseiten
- AV-Vertrag als Anlage; Haftung begrenzt

## 4. Rechtliche Risiken

| # | Risiko | Quelle | Umgang |
|---|---|---|---|
| 1 | Ablehnung im App Store / Sperre | Shopify Privacy law compliance; Partner Program Agreement | Pflicht-Webhooks, Datenminimierung |
| 2 | Endkundendaten | Art. 28 DSGVO | nur Artikel/Größe/Grund, Hashing |
| 3 | Irreführende Fit-Hinweise | § 5 UWG | Mindestdaten, Freigabe durch Händler |
| 4 | Versprochene Einsparung tritt nicht ein | § 5 UWG (Werbung), BGB | Rechnerwerte als Schätzung markieren |
| 5 | Falsches Verkaufsargument Vernichtungsverbot | VO (EU) 2024/1781; UBA | aus Werbung gestrichen |
| 6 | Abhängigkeit von Shopify | Partner Terms (Kündigung, Gebühren) | CSV-Weg erhalten |
| 7 | Drittland bei Tools | Art. 44 DSGVO | EU-Hosting |
| 8 | KI-Hinweistexte | AI Act Art. 50 nur bei Interaktion; Händler-Freigabe | interne Kennzeichnung |

## 5. Was die Anwältin prüfen muss
1. AV-Vertrag und ob gehashte IDs als pseudonym gelten (dann weiter DSGVO)
2. Musterformulierungen für Fit-Hinweise
3. AGB inkl. Shopify-Billing

Budget: 700–1.200 € (Schätzung).

## 6. Ehrlicher Stand
Kein Händlergespräch zu diesen Punkten. Offen ist, ob Händler den Export der Retourengründe überhaupt pflegen; viele Shops erfassen Gründe nur als Freitext.

Quellen: shopify.dev „Privacy law compliance"; umweltbundesamt.de „Vernichtungsverbot und Transparenzpflicht"; VO (EU) 2024/1781; UWG § 5.
