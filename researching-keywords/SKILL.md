---
name: researching-keywords
description: Führt eine strukturierte Keyword-Recherche für eine Branche und Region durch. Use when the user asks for "Keyword Recherche", "Keywords recherchieren", "SEO Analyse", "Wie sieht es keyword-technisch aus", or mentions a niche/industry they want to evaluate.
argument-hint: [branche] [standort]
---

# Keyword-Recherche Protocol

Dieser Skill führt eine strukturierte Keyword-Recherche durch, um das Suchpotenzial einer Branche in einer bestimmten Region zu bewerten. Kein Python, keine externen APIs — nur intelligente Web-Recherche und Strukturierung.

## Execution Workflow

### Schritt 1: Ziel definieren
1. **Branche erfassen:** Was ist die Branche? (z.B. Dachdecker, Friseur, Steuerberater)
2. **Standort erfassen:** Welche Stadt/Region? (z.B. Amberg, Regensburg, Nürnberg)
3. Falls der User beides bereits genannt hat, direkt weiter zu Schritt 2.

### Schritt 2: Wettbewerbs-Scan
Führe gezielte Web-Suchen durch:

1. **Hauptsuche:** `[Branche] [Stadt]` (z.B. "Dachdecker Amberg")
   - Analysiere: Wer rankt auf Seite 1? Wie stark ist die Konkurrenz?
   - Notiere die Top 5 Wettbewerber mit ihren Domains.

2. **Varianten-Suche:** Suche nach 2-3 verwandten Begriffen:
   - `[Synonym] [Stadt]` (z.B. "Dachdeckerei Amberg")
   - `[Leistung] [Stadt]` (z.B. "Dachsanierung Amberg")
   - `[Branche] [Stadt] Kosten/Preise` (z.B. "Dachdecker Amberg Kosten")

3. **Wettbewerber-Analyse:** Untersuche die Websites der Top-3-Ergebnisse:
   - Welche Leistungen listen sie?
   - Welche Begriffe nutzen sie in Titeln und Überschriften?
   - Haben sie einen Blog / Ratgeberbereich?

### Schritt 3: Keyword-Cluster bilden
Organisiere die gefundenen Keywords in folgende Kategorien:

#### 🎯 Transaktionale Keywords (Kaufabsicht)
Keywords bei denen jemand einen Dienstleister sucht:
- `[Branche] [Stadt]`
- `[Branche] [Stadt] beauftragen`
- `[Branche] in meiner Nähe`
- `[Spezifische Leistung] [Stadt]`

#### ℹ️ Informationale Keywords (Recherche-Phase)
Keywords bei denen jemand sich erst informiert:
- `[Leistung] Kosten`
- `Was kostet [Leistung]`
- `[Leistung] selber machen oder Profi`
- `[Branche] Tipps`

#### 📍 Lokale Keywords (Local SEO)
Keywords mit klarem Ortsbezug:
- `[Branche] [Stadt]`
- `[Branche] [PLZ]`
- `[Branche] [Stadtteil]`
- `[Branche] [Stadt] Bewertungen`

#### 🔗 Long-Tail Keywords (Wenig Wettbewerb)
Spezifische, längere Suchanfragen:
- `[Branche] [Stadt] Notdienst Wochenende`
- `bester [Branche] [Stadt] Erfahrungen`
- `[Spezifische Leistung] [Materialtyp] [Stadt]`

### Schritt 4: Ergebnis aufbereiten
Präsentiere die Ergebnisse in folgendem Format:

```markdown
# Keyword-Recherche: [Branche] in [Stadt]

> Recherchiert am [Datum]

## Markteinschätzung

| Faktor | Bewertung |
|--------|-----------|
| Wettbewerb | [Gering / Mittel / Hoch] |
| Lokale Präsenz Wettbewerber | [Schwach / Mittel / Stark] |
| Einschätzung Suchvolumen | [Niedrig / Mittel / Hoch] |
| Empfehlung | [Lohnt sich / Machbar / Schwierig] |

## Top-5 Wettbewerber

| # | Domain | Stärken | Schwächen |
|---|--------|---------|-----------|
| 1 | ... | ... | ... |

## Keyword-Cluster

### 🎯 Transaktional (Priorität: Hoch)
| Keyword | Wettbewerb | Empfehlung |
|---------|------------|------------|
| [Branche] [Stadt] | [H/M/N] | Hauptkeyword, H1 + Title |
| ... | ... | ... |

### ℹ️ Informational (Priorität: Mittel)
| Keyword | Content-Typ |
|---------|-------------|
| Was kostet [Leistung] | Ratgeber / Blog |
| ... | ... |

### 📍 Lokal (Priorität: Hoch)
| Keyword | Einsatz |
|---------|---------|
| [Branche] [PLZ] | Google Business, Schema.org |
| ... | ... |

### 🔗 Long-Tail (Priorität: Niedrig-Mittel)
| Keyword | Chance |
|---------|--------|
| ... | Wenig Wettbewerb, Nischen-Traffic |

## Empfohlene Seitenstruktur

Basierend auf den Keywords empfehle ich folgende Seiten:
- **Startseite:** [Hauptkeyword] optimiert
- **Leistungsseiten:** Je eine Seite pro [Leistungskeyword]
- **Ratgeber/Blog:** [Informationale Keywords] als Blogbeiträge
- **Lokale Landingpages:** Falls mehrere Städte bedient werden

## Nächste Schritte

- [ ] Keywords bestätigen lassen
- [ ] In PROJECT.md übernehmen (falls Onboarding folgt)
- [ ] Content-Strategie ableiten
```

### Schritt 5: Ergebnis speichern (optional)
- **Falls im Projektordner:** Frage: "Soll ich die Ergebnisse als `.agent/keywords.md` speichern?"
- **Falls kein Projekt:** Ausgabe nur im Chat.
- **Falls PROJECT.md existiert:** Frage: "Soll ich die Keywords direkt in die PROJECT.md unter 'SEO Grunddaten' eintragen?"

---

## Wichtige Regeln

1. **Ehrlich bewerten:** Sage klar wenn eine Nische überlaufen ist. Nicht beschönigen.
2. **Lokal denken:** Für Kevin's Kunden (lokale Unternehmen in Bayern) sind lokale Keywords fast immer am wichtigsten.
3. **Keine Fantasie-Zahlen:** Sage NICHT "500 Suchanfragen/Monat" wenn du keine Daten hast. Nutze stattdessen relative Einschätzungen: Gering/Mittel/Hoch.
4. **Sprache:** Immer auf Deutsch, Keywords ebenfalls deutsch (außer bei internationalen Branchen).
5. **Actionable Output:** Jedes Keyword sollte eine klare Empfehlung haben (wo einsetzen, welcher Content-Typ).
