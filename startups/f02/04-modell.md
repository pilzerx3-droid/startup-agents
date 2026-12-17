# KlarBeleg Praxis: Geschäftsmodell & Preise

# Geschäftsmodell & Preise: KlarBeleg Praxis

## Anweisung des Superagents
Zahlen über frei lesbare Verbandsquellen verifizieren und das Kanzlei-Partnerprogramm durchrechnen.

## 1. Verifikation der Zielgruppenzahlen – Stand
Ich habe frei lesbare Primärquellen gefunden:
- **GKV-Spitzenverband, „Zahlen, Daten, Fakten Hebammen“** (Stand 31.10.2025 und 29.10.2026) – Zahl der Hebammen mit Kassenzulassung (freiberuflich abrechnend).
- **opta data Zukunftsstiftung, Statistisches Jahrbuch 2026 Heilmittel** – Zahlen zu Heilmittelpraxen (Physio, Ergo, Logo).
- **bifg-Factsheet Hebammenkapazitäten** und Ärzteblatt („Hebammenkapazitäten rechnerisch gestiegen“); Ärzte Zeitung zur unklaren Zahl der Heilpraktiker („Zahl ist unklar“).
**Problem:** Diese PDFs lassen sich aus meiner Arbeitsumgebung nicht abrufen (Netzwerksperre). Die Zahlen bleiben daher bis zur Prüfung **Schätzungen** (Physio-Praxen ca. 35–45 Tsd., freiberufliche Hebammen ca. 15–20 Tsd., Heilpraktiker unklar, laut Ärzte Zeitung gibt es keine verlässliche Zählung). Im Pitch werden sie als Schätzung mit diesen Quellen markiert.

## 2. Preis
| Paket | Preis | Inhalt |
|---|---|---|
| **Praxis** | 24 €/Monat (19 € bei Jahreszahlung) | Bank- und Belegabgleich, Zuordnung Kassen-/Privat-/Selbstzahler-Einnahmen, Nachforderung fehlender Belege, monatliches Übergabepaket (DATEV-Format) |
| **Praxis Plus** | 39 €/Monat | + Abrechnungszentren-Gutschriften automatisch, mehrere Konten, Mitarbeitende |
| **Kanzlei-Zugang** | kostenlos | Übersicht aller Mandanten, Status „vollständig/fehlend“, Download |

## 3. Kanzlei-Partnerprogramm
- **Modell A – Empfehlung:** Kanzlei empfiehlt, Mandant zahlt; Kanzlei erhält **20 % wiederkehrende Provision** oder gibt sie als Rabatt weiter. Achtung: Steuerberater dürfen Provisionen nur unter berufsrechtlichen Bedingungen annehmen (Transparenz gegenüber Mandanten); Rabatt-Variante ist sauberer.
- **Modell B – Kanzlei-Lizenz:** Kanzlei zahlt 15 € je Mandant und Monat und rechnet es im Honorar ab (spart ihr Zeit bei der Buchhaltung).
- **Nutzen für die Kanzlei (Schätzung):** 30–60 Minuten weniger Belegjagd je Mandant und Monat; bei 60 €/h interner Kosten 30–60 € Ersparnis gegenüber 15 € Lizenz.

## 4. Kundengewinnung (CAC, Schätzungen)
| Kanal | Annahmen | CAC je Praxis |
|---|---|---|
| Kanzlei-Partner | 1 Tag Akquise je Kanzlei (400 €), 8 aktivierte Mandanten im 1. Jahr | ca. 50–60 € |
| Direkt (Verbände, Messen, Google) | Anzeigen + Webinare | ca. 120–180 € |

## 5. Break-even
| Größe | Wert |
|---|---|
| Durchschnittsumsatz je Praxis | ca. 22 € (Mix Jahres-/Monatszahlung, nach Provision) |
| Laufende Kosten je Praxis (Hosting, OCR, Bank-API) | ca. 3–4 € |
| Deckungsbeitrag | ca. 18 € |
| Fixkosten | ca. 600 €/Monat |
| **Ziel 4.000 € Monatsumsatz** | **ca. 190 zahlende Praxen** |
| Weg dorthin | 10–15 Partnerkanzleien × 15–20 Praxen |
Zeit bis Break-even: geschätzt **12–18 Monate**, abhängig von der Zahl der Partnerkanzleien.

## 6. Risiken
- Bank-Schnittstellen (PSD2) und DATEV-Format: Partner-APIs nutzen (z. B. finAPI) statt selbst bauen.
- Kanzleien mit eigenem DATEV-Prozess sehen keinen Bedarf – Zielgruppe sind Kanzleien, die Belege per Mail/Papier bekommen.

## Quellen
- GKV-Spitzenverband, Zahlen Daten Fakten Hebammen (2026): https://www.gkv-spitzenverband.de/media/dokumente/krankenversicherung_1/ambulante_leistungen/hebammen/26-10-29_ZDF_Hebammen.pdf
- opta data, Statistisches Jahrbuch 2026 Heilmittel: https://www.zukunftsstiftung.optadata.de/fileadmin/user_upload/website_odz/jahrbuecher/2026/opta_data_stat_jahrbuch_2026_heilmittel_v2.pdf
- bifg, Factsheet Hebammenkapazitäten: https://www.bifg.de/media/dl/ePaper/factsheets/bifg-Factsheet-Hebammenkapazit%C3%A4ten.pdf
- Ärzteblatt, Hebammenkapazitäten: https://www.aerzteblatt.de/news/hebammenkapazitaten-rechnerisch-gestiegen-7c8d690c-926c-484e-9034-33d6a18ed1dd
- Ärzte Zeitung, Zahl der Heilpraktiker unklar: https://www.aerztezeitung.de/Politik/Zahl-ist-unklar-275911.html
- IWW, Helper-Befragung Physiopraxen: https://www.iww.de/pp/perspektiven/statistik-helper-befragung-mehr-umsatz-aber-gleich-viele-patienten-f173617

