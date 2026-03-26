---
name: analyzing-ui-references
description: Analysiert vom User vorgegebene Referenz-URLs (z.B. Awwwards-Seiten), extrahiert das Layout und Design-System und erstellt eine ui-blueprint.md Bauanleitung unter Einhaltung der globalen Performance/SEO-Regeln. Use when the user asks to analyze URLs, says "Analysiere diese Referenz", "Schau dir diese Seite an als Vorlage", or "Erstelle eine Blueprint aus diesen Links".
argument-hint: [url-1] [url-2]
---

# UI Reference Analysis Protocol

Dieser Skill wird **nur manuell aufgerufen**, wenn der User spezifische URLs zur Design-Analyse übergibt. Er nutzt den Web-Browser, um Layouts, Typografie und Spacing zu extrahieren, und übersetzt diese in eine technische "Awwwards-Level" Bauanleitung, die strikt den globalen Performance-Regeln (`agent.md`) folgt.

## Execution Workflow

### Schritt 1: URLs verifizieren
1. **Prüfe die Argumente:** Gibt es übergebene URLs? (z.B. `$ARGUMENTS`)
2. Wenn keine URLs vorhanden sind, stoppe und frage den User: *"Welche Referenz-Webseiten soll ich analysieren? Bitte schicke mir 1-3 Links."*

### Schritt 2: Visuelle Analyse (Browser Subagent)
1. Starte den `browser_subagent` für jede übergebene URL.
2. **Task für den Subagent:** *"Navigiere zur Seite, scrolle langsam durch, achte auf das Webdesign (Grid, Farben, Typografie, Spacing) und erstelle Screenshots der Hero-Sektion und markanter Inhalts-Sektionen."*
3. Lies den Report des Subagents und analysiere die generierten Screenshots (WebP/Bilder).

### Schritt 3: Design-System Dekonstruktion
Extrahiere folgende Kernelemente aus den Referenzen:
- **Layout & Grid:** (Asymmetrisch? Bento-Box? Huge Whitespace? Split-Screen?)
- **Typografie-Hierarchie:** (Größe der Headlines in `vw`/`rem`, Font-Weight, Letter-Spacing).
- **Farbeinsatz:** (Wie wird Kontrast erzeugt? Monochrom mit Neon-Akzenten? Dark Mode?)
- **UI-Elemente:** (Button-Styling, Border-Radius, Hover-Effekte).

### Schritt 4: Die "Gold Standard" Transformation (Regeln anwenden)
Die Referenz-Seite sieht vielleicht gut aus, ist aber technisch oft schlecht (schlechtes LCP, unsemantisches HTML). 
**Transformiere das Design in unsere `agent.md` Standards:**
1. **LCP-Sicherung:** Wenn die Referenz eine fette WebGL-Animation im Hero hat, notiere: *"Hero-Animation wird in natives CSS/Video umgeschrieben für perfekten LCP"*.
2. **SEO-Check:** Wenn die Referenz `<div>` als Headlines nutzt, notiere: *"Wird als saubere `<h1>`/`<h2>` Struktur mit semantischem HTML aufgebaut"*.
3. **Motion Design:** Wenn die Referenz schwer scrollt, notiere: *"Wir nutzen GSAP ScrollTrigger für client:visible Islands und koppeln es an Lenis Smooth Scroll"*.

### Schritt 5: Blueprint generieren
Erstelle die Datei `.agent/ui-blueprint.md` im aktuellen Projektordner.

Nutze folgendes Template:

```markdown
# UI Blueprint: [Namen der Referenzen]

> Analysiert am [Datum] via analyzing-ui-references Skill
> **Regel-Check:** Diese Blueprint wurde auf Kompatibilität mit den globalen `agent.md` Standards (Performance, SEO, DSGVO) geprüft.

---

## 🎨 Visuelle DNA (Extrahiert aus Referenzen)

- **Vibe:** [z.B. Brutalism, Clean Corporate, Editorial, Dark Immersive]
- **Spacing:** [z.B. Extrem loose, Sektionen haben min. 10rem Padding]
- **Typografie:** [z.B. Massive H1 (8vw) in GROSSBUCHSTABEN mit tightem Tracking]
- **Shapes:** [z.B. Scharfe Kanten (0px Radius) oder Pill-Shapes (999px Radius)]

## 🏗️ Layout Architektur

### 1. Hero Sektion
- **Optik (Referenz):** [Wie es aussieht]
- **Technische Umsetzung (Awwwards-Standard):** [Wie wir es bauen: z.B. LCP-freundliches WebP-Hero-Image mit CSS `clip-path` Reveal. KEIN blockierendes JS.]

### 2. Typische Content-Sektion (Bento / Grid)
- **Optik:** [Beschreibung]
- **Technische Umsetzung:** [z.B. CSS Grid mit `gap: 2rem`, Hover-Effekte via CSS `transition: transform 0.3s ease`.]

### 3. Spezielle UI-Komponenten
- **Buttons:** [Beschreibung z.B. Magnetic Button Effekt]
- **Navigation:** [Beschreibung z.B. Sticky Glassmorphism Header]

## ⚡ Motion & Interactions
*Hinweis: Alle Animationen müssen sich DSGVO-konform lokal ausführen lassen und via `prefers-reduced-motion` abschaltbar sein.*

- **On Load:** [Subtile CSS Fade-Ins für Hero]
- **On Scroll:** [GSAP ScrollTrigger für Sektion-Reveals, isoliert in Astro-Islands (`client:visible`)]
- **Hover-States:** [Micro-Interactions]

## 🔗 Kontext-Verknüpfung
- Diese Blueprint dient als **Layout-Anleitung**.
- Die **konkreten Farben, Kundeninhalte und Keywords** werden weiterhin aus der `PROJECT.md` bezogen.
```

### Schritt 6: Zusammenfassung
- Melde dem User: *"Die `ui-blueprint.md` wurde erfolgreich basierend auf [URL] erstellt und für unsere Performance-Standards optimiert."*
- Frage den User: *"Soll ich versuchen, auf Basis dieser Blueprint und der `PROJECT.md` nun direkt die Startseite zu coden?"*

---

## Wichtige Regeln
1. **Kein blindly copy-paste:** Übernimm nie schlechten Code. Filtere das *Design* heraus und plane den *Code* nach unseren 100/100 Lighthouse-Regeln.
2. **Subagent Pflicht:** Nutze zwingend den `browser_subagent`, um die Seiten real anzusehen.
3. **Nur auf Zuruf:** Dieser Skill startet NIE automatisch beim Onboarding. Er muss vom User explizit mit einer URL aufgerufen werden.
