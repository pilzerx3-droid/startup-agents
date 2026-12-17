# PlaytestHub: Vertiefung: Rechtstexte und Risiken

## Was v2 anders macht

v1 nannte „Discord Developer Policy" als Stichwort. v2 liest die Policy und die Änderung zu privilegierten Intents und ändert die Architektur des Bots.

### Fund 1: Message Content Intent wird zur Wachstumsgrenze
Discord hat am 11. Juni 2026 die Regeln für privilegierte Intents geändert („A Note to App Developers"): Maßgeblich ist nicht mehr die Zahl der Server (früher 100), sondern die **Zahl einzigartiger Nutzer** mit Zugriff auf die App über alle Server. **Ab 10.000 Nutzern** muss die App den Zugang **beantragen**; nach Benachrichtigung bleiben 90 Tage; wer genehmigt ist, muss **jährlich neu beantragen**. Playtest-Server haben oft hunderte bis tausende Mitglieder. Bei 20 Studios wären 10.000 Nutzer schnell erreicht.

Discord empfiehlt selbst, auf **Application Commands** (Slash-Befehle) umzusteigen, um den Message Content Intent nicht zu brauchen.

**Neue Architektur:**
- Hauptweg: **/feedback** öffnet ein Formular (Discord Modal) mit Feldern „Was ist passiert?", „Wo im Spiel?", „Wie schlimm?". Der Bot bekommt nur, was der Spieler bewusst absendet.
- Zusatz: Rechtsklick „Nachricht als Feedback melden" (Message Command) für einzelne Nachrichten, ausgelöst durch einen Menschen.
- **Kein Mitlesen** aller Kanäle. Damit entfällt der Intent komplett, und die Datenschutzlage wird einfacher: Wir verarbeiten nur aktiv eingereichtes Feedback.
- Nachteil: Weniger „automatisches" Feedback. Ich teste im Pilot, ob die Formulare genutzt werden; der Steam-Playtest-Import bleibt zweiter Weg.

### Fund 2: Was die Developer Policy verbietet
Aus der Discord Developer Policy:
- **Regel 21:** Nachrichteninhalte aus den APIs dürfen **nicht zum Training von ML- oder KI-Modellen** verwendet werden, **ausdrücklich inklusive LLMs**, außer mit Genehmigung.
- **Regel 15:** API-Daten nur, soweit für die beschriebene Funktion nötig (auch Speicherung und Weitergabe).
- **Regeln 17, 18:** keine Weitergabe an Datenhändler oder Werbenetzwerke, kein Verkauf oder sonstige Kommerzialisierung der Daten.
- **Regeln 9, 10, 16:** Apps nicht an unter 13-Jährige richten, keine Daten von unter 13-Jährigen (oder unter lokalem Mindestalter); Inhalte müssen für unter 18-Jährige geeignet sein.

**Produktregeln:**
- Zusammenfassen und Deduplizieren mit einem Sprachmodell ist **Verarbeitung, kein Training**. Erlaubt nur mit Anbietern, die vertraglich **kein Training und keine Speicherung** zusichern (Zero-Retention-Option). Das steht so in Datenschutzerklärung und AV-Liste.
- Kein eigenes Fine-Tuning auf Kundendaten, auch nicht anonymisiert, ohne Discord-Genehmigung.
- Keine Spielerprofile über Server hinweg; Daten bleiben je Server getrennt.
- **Minderjährige:** In Deutschland ist das digitale Einwilligungsalter 16 (Art. 8 DSGVO); Rechtsgrundlage für Feedback ist aber das berechtigte Interesse des Studios bzw. die Nutzung des Formulars, nicht Einwilligung. Trotzdem: Formular fragt keine Personendaten ab, Discord-Namen werden im Bericht durch „Spieler 1, 2, …" ersetzt.

### Umsatzsteuer
Für Kunden außerhalb Deutschlands: B2B mit USt-IdNr. → Reverse Charge; Privatpersonen in der EU (Hobby-Entwickler) → OSS-Verfahren (§ 18j UStG). Zahlungsabwicklung über einen Merchant of Record (z. B. Paddle, Lemon Squeezy) würde das abnehmen; Gebühr ca. 5 % (Schätzung, prüfen).

## 1. Impressum (Entwurf, § 5 DDG)
```
PlaytestHub – [Vorname Nachname], [Straße Nr.], [PLZ Ort]
hello@[domain] · [Telefon] · Einzelunternehmen · USt-IdNr. [folgt]
Wir nehmen nicht an Verbraucherschlichtung teil (§ 36 VSBG).
```
Auch über den Bot-Befehl /about und im Discord-App-Verzeichnis verlinken.

## 2. Datenschutzerklärung (Gliederung)
1. Rollen: Studio (Server-Betreiber) Verantwortlicher für Feedback seiner Spieler; PlaytestHub Auftragsverarbeiter; für Studio-Konten eigener Verantwortlicher
2. Daten: eingereichtes Feedback, Discord-ID und Name (pseudonymisiert im Bericht), Zeitstempel, Server-ID
3. Kein Mitlesen anderer Nachrichten
4. Unterauftragsverarbeiter: Hosting EU, Sprachmodell-Anbieter mit Zero Retention (Sitz, ggf. USA mit DPF), Export-Ziele nur auf Wunsch (Trello, Jira, GitHub)
5. Speicherdauer: Rohfeedback 90 Tage, Berichte bis Kündigung; Löschung bei Entfernen des Bots binnen 30 Tagen
6. Kein Training, kein Verkauf, keine Werbung (wie Discord-Policy)
7. Rechte, Aufsichtsbehörde
8. **Hinweistext für Server** (Studio pinnt ihn): „Feedback über /feedback wird von PlaytestHub für [Studio] ausgewertet. Keine anderen Nachrichten werden gelesen."

## 3. AGB-Kernpunkte (B2B, international)
- Leistung: Formulare, Deduplizierung, Tagesliste, Export; 19 €/49 € je Monat bzw. 15 $
- Studio verantwortet Hinweis an Spieler und Server-Regeln
- Plattformvorbehalt: Änderungen der Discord-Regeln können Funktionen einschränken
- Haftung begrenzt; Gerichtsstand Deutschland für B2B

## 4. Rechtliche Risiken

| # | Risiko | Quelle | Umgang |
|---|---|---|---|
| 1 | Verlust des Message Content Intent | Discord Privileged Intents (06/2026) | Slash-Befehle, kein Intent |
| 2 | Verstoß gegen KI-Trainingsverbot | Developer Policy Regel 21 | kein Training, Zero Retention |
| 3 | Datennutzung über Zweck hinaus | Regel 15; Art. 5 DSGVO | nur eingereichtes Feedback |
| 4 | Minderjährige Spieler | Regeln 9, 16; Art. 8 DSGVO | keine Personendaten, Pseudonyme |
| 5 | Drittlandtransfer LLM | Art. 44 ff. DSGVO | DPF/SCC, EU-Option prüfen |
| 6 | USt international | § 13b, § 18j UStG | Reverse Charge, OSS oder Merchant of Record |
| 7 | Steam-Daten | Steamworks-Bedingungen | nur vom Studio exportierte Daten |
| 8 | Haftung für verlorene Feedbacks | BGB § 280 | Export, Haftungsgrenze |

## 5. Was die Anwältin prüfen muss
1. Datenschutzerklärung und AV-Vertrag inkl. LLM-Anbieter
2. AGB für internationale B2B-Kunden
3. Ob die Zero-Retention-Zusage des LLM-Anbieters für Regel 21 und DSGVO reicht

Budget: 600–1.000 € (Schätzung).

## 6. Ehrlicher Stand
Kein Studio-Gespräch zu diesen Punkten. Ob Spieler aktiv Formulare nutzen statt einfach im Kanal zu schreiben, ist die wichtigste offene Frage der neuen Architektur.

Quellen: support-dev.discord.com „A Note to App Developers" (Privileged Intents, 06/2026); support-dev.discord.com „Discord Developer Policy"; DSGVO Art. 8, 28, 44; UStG §§ 13b, 18j.
