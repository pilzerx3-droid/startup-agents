# VermieterLeicht: Vertiefung: Rechtstexte und Risiken

## Was v2 anders macht

v1 nannte das Smartlaw-Urteil und Haftung allgemein. v2 prüft beides an Primärquellen und an der Gesetzgebung von heute.

### Fund 1: Mietrechtsreform heute im Bundestag beschlossen
Laut Bundestag (Textarchiv, Regierungsentwurf 21/6807 in Ausschussfassung) wurde die Reform am **17. Dezember 2026** angenommen. Inhalt:
- **Indexmiete:** In angespannten Lagen werden Steigerungen über **3,0 % pro Jahr nur zur Hälfte** berücksichtigt; nach Ausschussfassung nur in Gebieten mit **abgesenkter Kappungsgrenze**.
- **Möblierung:** Zuschlag am Zeitwert der Möbel; für voll möblierte Wohnungen **Pauschale 10 % der Nettokaltmiete**; Vermieter müssen Auskunft geben, sonst gilt die Wohnung **ein Jahr** als unmöbliert.
- **Kurzzeitvermietung:** Ausnahme vom Mieterschutz grundsätzlich nur bis **6 Monate**, unter Voraussetzungen bis 10.
- **Schonfrist:** Ordentliche Kündigung wegen Zahlungsverzug einmalig durch Nachzahlung abwendbar; **Vermieter mit höchstens drei Wohnungen ausgenommen**, außer in Gebieten mit abgesenkter Kappungsgrenze.
- **Modernisierung:** vereinfachtes Verfahren bis 20.000 € statt 10.000 €.

Bundesrat und Inkrafttreten stehen laut Seite noch aus.

**Folge für VermieterLeicht:** Das ist genau der Fall, für den ein Pflichten-Lotse existiert. Fast jede Regel hängt an zwei Merkmalen, die wir pro Objekt schon abfragen oder ergänzen: **Gemeinde mit abgesenkter Kappungsgrenze (ja/nein)** und **Anzahl Wohnungen des Vermieters**. Neu im Kalender:
- Jede Regel bekommt **Status und Gültigkeitsdatum** („beschlossen 17.12.2026, noch nicht in Kraft").
- Indexmiet-Erinnerung rechnet ab Inkrafttreten die Kappung, wenn Gemeinde betroffen.
- Möblierte Objekte: Erinnerung „Möblierungszuschlag dokumentieren, Auskunft vorbereiten".
- Kleinvermieter (≤ 3 Wohnungen): Hinweis, dass die neue Schonfrist sie meist nicht trifft.

Wichtig: Wir **erklären** die Regeln allgemein; ob ein konkreter Vertrag betroffen ist, prüfen wir nicht.

### Fund 2: Was Smartlaw wirklich erlaubt
LTO fasst BGH I ZR 113/20 (9.9.2021) zusammen: Der Vertragsgenerator ist keine Rechtsdienstleistung, weil er **nicht in einer konkreten fremden Angelegenheit** tätig wird. Nutzer beantworten **feste Fragen**, daraufhin werden **vorformulierte Textbausteine** zusammengesetzt, vergleichbar einem Formularhandbuch.

**Folge – die RDG-Grenze für unsere Funktionen:**
- Pflichtenkalender: regelbasiert aus Objektmerkmalen → zulässig nach Smartlaw-Logik.
- Vorlagen (Mieterhöhung, Ankündigung Modernisierung): Fragenbaum + Bausteine → zulässig.
- **Nebenkosten-Check:** zulässig, solange er **feste Plausibilitätsregeln** abarbeitet („Position Grundsteuer umlagefähig laut BetrKV § 2 Nr. 1", „Abrechnungsfrist 12 Monate, § 556 Abs. 3 BGB"). **Unzulässig** wäre, dass ein Mensch aus unserem Team die konkrete Abrechnung prüft und bewertet (§ 2 Abs. 1 RDG). Diese „Experten-Prüfung" bieten wir nicht an; Verweis an Haus & Grund-Rechtsberatung (Mitgliederleistung).
- **Werbung:** keine Aussagen wie „rechtssicher wie vom Anwalt" oder „garantiert korrekt"; solche Werbeaussagen sind ein eigenes Irreführungsrisiko (§ 5 UWG), unabhängig von der RDG-Frage.

## 1. Impressum (Entwurf, § 5 DDG)
```
VermieterLeicht – [Vorname Nachname], [Straße Nr.], [PLZ Ort]
hallo@[domain].de · [Telefon] · Einzelunternehmen · USt-IdNr. [folgt]
Verantwortlich für redaktionelle Inhalte (§ 18 Abs. 2 MStV): [Name, Anschrift]
Wir nehmen nicht an Verbraucherschlichtung teil (§ 36 VSBG).
```
Private Vermieter sind oft Verbraucher; daher Verbraucherrecht beachten.

## 2. Datenschutzerklärung (Gliederung)
1. Verantwortlicher für Kontodaten; für Mieterdaten in Abrechnungen: Vermieter Verantwortlicher, wir Auftragsverarbeiter (Art. 28 DSGVO)
2. Daten: Objektmerkmale, Mietvertragsdaten (Miete, Beginn, Index), Mieternamen nur wo für Vorlagen nötig, Nebenkostenpositionen
3. Datensparsamkeit: Nebenkosten-Check funktioniert ohne Mieternamen
4. Unterauftragsverarbeiter: Hosting EU, E-Mail-Versand EU, Zahlungsdienst
5. Speicherdauer: bis Kündigung + 30 Tage Export; Rechnungsdaten 10 Jahre
6. Rechte, Aufsichtsbehörde

## 3. AGB-Kernpunkte (Verbraucher und Unternehmer)
- Leistung: Kalender, regelbasierter Check, Vorlagen; **keine Rechtsberatung im Einzelfall**
- Preis 49 €/89 € je Jahr; **Widerrufsbelehrung** für Verbraucher (Fernabsatz, digitale Dienstleistung), Kündigungsbutton (§ 312k BGB)
- Aktualität: Regeln mit Stand-Datum; Gesetzesänderungen werden eingepflegt, aber ohne Garantie auf Tagesaktualität
- Haftung: für leichte Fahrlässigkeit nur bei Kardinalpflichten, begrenzt auf vorhersehbaren Schaden; keine Begrenzung bei Vorsatz, grober Fahrlässigkeit
- Haus & Grund-Rabatt 20 %, Kooperation ohne Rechtsberatung im Namen des Vereins

## 4. Rechtliche Risiken

| # | Risiko | Quelle | Umgang |
|---|---|---|---|
| 1 | Unerlaubte Rechtsdienstleistung | § 2, 3 RDG; BGH I ZR 113/20 | fester Fragenbaum, keine menschliche Einzelprüfung |
| 2 | Veraltete Regel nach Reform | BT-Drs. 21/6807, Beschluss 17.12.2026 | Status/Gültigkeitsdatum je Regel |
| 3 | Falsche Abrechnungsfrist → Vermieter verliert Nachforderung | § 556 Abs. 3 BGB | Kalender mit Puffer, Quelle angezeigt |
| 4 | Werbeaussagen | § 5 UWG | keine Anwaltsvergleiche |
| 5 | Verbraucherrechte | §§ 312g, 312k, 356 BGB | Widerruf, Kündigungsbutton |
| 6 | Mieterdaten | Art. 28 DSGVO | AV-Vertrag, Check ohne Namen |
| 7 | Haftung für Vorlagen | BGB § 280, AGB-Recht §§ 307 ff. | Haftungsklausel prüfen lassen |
| 8 | Kooperation Haus & Grund | Vereinssatzung, UWG | schriftlicher Vertrag |

## 5. Was die Anwältin prüfen muss
1. Nebenkosten-Check gegen § 2 RDG (am konkreten Fragenbaum)
2. Haftungsklausel gegenüber Verbrauchern
3. Vorlagen für Indexmiete und Möblierungsauskunft nach Inkrafttreten

Budget: 900–1.500 € (Schätzung).

## 6. Ehrlicher Stand
Kein Vermietergespräch zu diesen Punkten. Ob die Reform Vermieter zum Kauf bewegt oder sie lieber bei Haus & Grund nachfragen, ist offen; die Reform ist aber ein guter Anlass für die Erstnachricht.

Quellen: bundestag.de Textarchiv 2026 kw42 (Mietrecht); lto.de zu BGH I ZR 113/20; BGB §§ 556, 312k; BetrKV § 2.
