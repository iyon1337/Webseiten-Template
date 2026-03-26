---
name: onboarding-client
description: Führt ein strukturiertes Kunden-Onboarding durch und generiert eine PROJECT.md mit allen Projektdaten (Branding, Leistungen, SEO, Design-Stil). Use when the user mentions a new client, says "neuer Kunde", "Onboarding", "Projekt aufsetzen", or "Kundendaten erfassen".
argument-hint: [kundenname]
---

# Kunden-Onboarding Protocol

Dieser Skill führt ein strukturiertes Interview durch, um alle relevanten Informationen für ein neues Webprojekt zu erfassen und als `PROJECT.md` abzuspeichern. Diese Datei dient anschließend als zentrale Wahrheitsquelle für alle anderen Skills.

## Execution Workflow

### Schritt 1: Projektordner & Eingabemodus prüfen
1. **Prüfe den aktuellen Workspace.** Der User sollte sich bereits im Projektordner befinden (z.B. `C:\Users\Edler\Kunde-XY\`).
2. Falls kein `.agent/` Ordner existiert, wird er in Schritt 4 erstellt.
3. **Falls bereits eine `.agent/PROJECT.md` existiert:** Frage den User, ob du sie aktualisieren oder komplett neu erstellen sollst.
4. **Eingabemodus erkennen:** Prüfe ob der User eine Datei mitliefert oder referenziert:
   - Hat der User eine **Datei im Chat referenziert** oder angehängt? → Weiter mit **Schritt 1b (Datei-Import)**
   - Hat der User eine **Datei im Projektordner** erwähnt (z.B. "nutze die onboarding.pdf")? → Datei lesen, weiter mit **Schritt 1b**
   - Keine Datei? → Weiter mit **Schritt 2 (Interview)**

### Schritt 1b: Datei-Import (Automatischer Modus)
Wenn der User eine ausgefüllte Onboarding-Datei bereitstellt (PDF, DOCX, TXT, MD oder sogar ein Bild/Screenshot):

1. **Datei lesen:** Nutze `view_file` für Text/Markdown, bzw. lies den Inhalt von PDFs und DOCX-Dateien.
2. **Daten extrahieren:** Parse den Inhalt intelligent und mappe die gefundenen Informationen auf die PROJECT.md-Felder:
   - Firmenname, Branche, Standort → `Unternehmen`
   - Leistungen/Services → `Leistungen`
   - Farbwünsche, Logo-Info, Stil → `Branding & Design`
   - Gewünschte Seiten → `Seitenstruktur`
   - Keywords, Zielregion → `SEO Grunddaten`
3. **Fehlende Felder identifizieren:** Erstelle eine kurze Liste der Felder die in der Datei NICHT enthalten waren.
4. **Nachfragen:** Frage den User NUR nach den fehlenden essentiellen Feldern (max. 3-5 Fragen). Nicht-essentielle Felder mit `TBD` markieren.
5. **Weiter mit Schritt 3** (Design-System ableiten).

**Unterstützte Dateiformate:**
| Format | Wie gelesen |
|--------|------------|
| `.txt`, `.md` | Direkt via `view_file` |
| `.pdf` | Inhalt extrahieren und parsen |
| `.docx` | Inhalt extrahieren und parsen |
| `.jpg`, `.png` | Vom User beschriebenen Inhalt nutzen |
| Freitext im Chat | Direkt aus der Nachricht parsen |

> **Tipp für Kevin:** Du kannst auch einfach den ausgefüllten Fragebogen als Text in den Chat pasten – das funktioniert genauso.

### Schritt 2: Strukturiertes Interview (Manueller Modus)
**Nur wenn KEINE Datei bereitgestellt wurde.** Stelle die folgenden Fragen **gebündelt in 3 Blöcken**, um den User nicht mit Einzelfragen zu bombardieren. Der User kann jederzeit Fragen überspringen.

#### Block 1: Unternehmen & Kontakt
Frage die folgenden Informationen ab:
- **Firmenname** (offiziell, für Impressum & Schema.org)
- **Branche** (z.B. Handwerk, Gastronomie, Immobilien, Gesundheit, Dienstleistung)
- **Standort** (Stadt, PLZ — wichtig für Local SEO)
- **Leistungen/Angebote** (Liste der Hauptleistungen, z.B. "Dachsanierung, Fassadendämmung, Energieberatung")
- **Zielgruppe** (z.B. "Hausbesitzer 35-65, Region Amberg")
- **Alleinstellungsmerkmal / USP** (was unterscheidet den Kunden von der Konkurrenz?)

#### Block 2: Design & Branding
- **Vorhandenes Logo?** (ja/nein, Farben im Logo)
- **Farbwünsche** (konkrete Farben oder Adjektive wie "warm", "professionell", "modern")
- **Design-Stil** (z.B. modern/minimalistisch, elegant/luxuriös, verspielt/kreativ, corporate/seriös)
- **Referenz-Websites** (Seiten die dem Kunden gefallen — optional aber sehr hilfreich)
- **Schriftart-Präferenz** (serif/sans-serif/egal, oder konkrete Google Font)

#### Block 3: Technische Anforderungen
- **Seitenstruktur** (welche Seiten? z.B. Home, Über uns, Leistungen, Kontakt, Blog)
- **Spezial-Features** (Kontaktformular, Buchungssystem, Galerie, Google Maps, etc.)
- **Bestehende Domain?** (URL falls vorhanden)
- **Bestehende Inhalte?** (Texte, Bilder die übernommen werden sollen)
- **Deadline / Zeitrahmen** (optional)

### Schritt 3: Design-System ableiten
Basierend auf den Antworten aus Block 2:
1. **Farbpalette generieren:** Nutze den `ui-ux-pro-max` Skill mental — leite aus Branche + Farbwünschen eine passende Palette ab (Primary, Secondary, Accent, Neutral).
2. **Schriftart empfehlen:** Basierend auf Stil + Branche eine Google Font Paarung vorschlagen (Heading + Body).
3. **Design-Stil konkretisieren:** Einen der 50+ Styles aus `ui-ux-pro-max` zuordnen.

### Schritt 4: PROJECT.md generieren
Erstelle die Datei `.agent/PROJECT.md` im Projektordner. Nutze exakt das Template aus der Reference unten.

**HITL:** Zeige dem User eine Vorschau der generierten PROJECT.md und frage: "Passt das so, oder soll ich etwas anpassen?"

Erst nach Bestätigung die Datei schreiben.

### Schritt 5: Zusammenfassung & Nächste Schritte
Nach dem Speichern:
1. Zeige eine kurze Zusammenfassung (Firmenname, Branche, Stil, Farbpalette)
2. **Aktive Weiterleitung:** Biete explizit an, direkt eine Keyword-Recherche zu machen:
   > *"Soll ich direkt eine Keyword-Recherche für [Branche] in [Stadt] starten, um die SEO Grunddaten aufzufüllen?"*
3. Wenn der User zustimmt, starte nahtlos den `researching-keywords` Skill mit den extrahierten Daten.

---

## PROJECT.md Template

Nutze exakt dieses Format. Felder die der User nicht beantwortet hat, mit `TBD` markieren.

```markdown
# Projekt: [Firmenname]

> Generiert am [Datum] via onboarding-client Skill

---

## Unternehmen

| Feld | Wert |
|------|------|
| Firmenname | [Name] |
| Branche | [Branche] |
| Standort | [Stadt, PLZ] |
| Domain | [URL oder TBD] |
| USP | [Alleinstellungsmerkmal] |

## Zielgruppe

- **Demografie:** [z.B. Hausbesitzer, 35-65 Jahre]
- **Region:** [z.B. Amberg und Umgebung, 50km Radius]
- **Bedürfnisse:** [z.B. Zuverlässiger Handwerker, faire Preise]

## Leistungen

1. [Leistung 1]
2. [Leistung 2]
3. [Leistung 3]
4. ...

## Branding & Design

### Farbpalette
| Rolle | Farbe | Hex |
|-------|-------|-----|
| Primary | [Name] | [#hex] |
| Secondary | [Name] | [#hex] |
| Accent | [Name] | [#hex] |
| Background | [Name] | [#hex] |
| Text | [Name] | [#hex] |

### Typografie
| Rolle | Font | Google Fonts |
|-------|------|-------------|
| Headings | [Font] | [Link] |
| Body | [Font] | [Link] |

### Design-Stil
- **Stil:** [z.B. Modern Minimalist, Elegant Professional]
- **Referenz-Websites:** [URLs oder "keine"]
- **Stichworte:** [z.B. clean, warm, vertrauenswürdig]

## Seitenstruktur

- [ ] Startseite (Hero, Leistungen-Überblick, CTA)
- [ ] Über uns
- [ ] Leistungen (Detail-Seiten)
- [ ] Kontakt (Formular + Maps)
- [ ] Impressum & Datenschutz
- [ ] ...

## SEO Grunddaten

| Feld | Wert |
|------|------|
| Primäres Keyword | [z.B. "Dachdecker Amberg"] |
| Sekundäre Keywords | [z.B. "Dachsanierung", "Fassade"] |
| Schema.org Typ | [z.B. LocalBusiness, HomeAndConstructionBusiness] |
| Ziel-Region | [z.B. Amberg, 92224] |

## Spezial-Features

- [ ] Kontaktformular
- [ ] Google Maps Einbindung
- [ ] Bildergalerie
- [ ] Blog
- [ ] ...

## Technische Notizen

- **Framework:** Astro
- **Hosting:** [z.B. Vercel, Netlify, TBD]
- **Deadline:** [Datum oder TBD]
- **Bestehende Inhalte:** [ja/nein, Details]

---

> Diese Datei wird von allen Skills als Kontext gelesen.
> Änderungen hier wirken sich auf SEO, Design und Scaffolding aus.
```

---

## Wichtige Regeln

1. **Sprache:** Führe das Interview IMMER auf Deutsch, da Kevin's Kunden deutschsprachig sind.
2. **Nicht überfordern:** Maximal 3 Frage-Blöcke. Lieber Lücken lassen und später ergänzen.
3. **Intelligent ableiten:** Wenn der Kunde z.B. "Handwerker" sagt, leite selbstständig passende Farben (erdtöne, kräftig), Fonts (sans-serif, stark) und Schema.org Typen (HomeAndConstructionBusiness) ab.
4. **Niemals raten bei Fakten:** Firmenname, Standort, Leistungen — nur das verwenden was der User explizit sagt.
5. **Immer HITL:** Die PROJECT.md MUSS dem User gezeigt werden bevor sie gespeichert wird.
