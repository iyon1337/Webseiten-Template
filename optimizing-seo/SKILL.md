---
name: optimizing-seo
description: Analyzes files and project stacks to generate framework-specific SEO metadata, JSON-LD, and semantic structural improvements. Use when the user asks to improve SEO, add meta tags, or optimize web pages.
argument-hint: [target-file]
allowed-tools: Read, Write, Bash, LS, Grep
---

# Framework-Aware SEO & Semantic Protocol

This skill dictates how to analyze web page content, detect the tech stack, generate technical SEO metadata, apply structured data, and make semantic HTML/JSX improvements safely.

## Execution Workflow

Follow these steps sequentially:

### Step 1: Context & Stack Acquisition (Pre-Execution Check)
1. **Target File:** The target file is `$ARGUMENTS[0]`. If this is empty, ask the user which file to optimize. Read the file.
2. **Detect Stack:** Scan the project root (e.g., `package.json`, `astro.config.mjs`, `next.config.js`) to determine the framework. 
   - Is it Next.js (App Router vs Pages)? Is it Astro? Is it vanilla HTML?
3. **Analyze Content:** Identify the primary keyword, target audience, page type (for Schema.org), and current structural layout.

### Step 2: Generation Strategy
Prepare improvements based on the detected framework:
1. **Metadata & SEO:**
   - *If Next.js (App Router):* Generate an `export const metadata = { ... }` object for `page.tsx` or `layout.tsx`. Include OpenGraph and Twitter configurations.
   - *If Astro:* Generate the meta tags within the `---` component script or suggest an `<SEO>` component payload.
   - *If Vanilla HTML:* Generate a classic `<head>` block.
2. **Structured Data (JSON-LD):** Generate valid Schema.org markup.
   - *React/Next.js:* Use `<script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(...) }} />`.
   - *Astro/HTML:* Use a standard `<script type="application/ld+json">` tag.
3. **Semantic Structure:** Scan the markup (HTML/JSX/Astro). Replace non-semantic wrappers (`<div>`) with native tags (`<nav>`, `<main>`, `<article>`, `<section>`, `<footer>`, `<header>`).

### Step 3: Present & HITL (Human-in-the-Loop)
- Do NOT rewrite the file immediately.
- Present a concise summary of your proposed changes, tailored to the detected framework. 
- Ensure your proposed code perfectly matches the style in the Reference Examples below.
- **Action Prompt:** Ask the user: "Should I apply these SEO and semantic changes directly to your [Next.js/Astro/HTML] file?"

### Step 4: Execution
- If approved, safely edit the file using your tools. Report success.

## Reference Examples
!cat ${CLAUDE_SKILL_DIR}/examples/seo-example.md