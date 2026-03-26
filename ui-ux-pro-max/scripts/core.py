#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
UI/UX Pro Max Core - BM25 search engine for UI/UX style guides
"""

import csv
import re
from pathlib import Path
from math import log
from collections import defaultdict
from functools import lru_cache
import warnings

# ============ CONFIGURATION ============
DATA_DIR = Path(__file__).parent.parent / "data"
MAX_RESULTS = 3

CSV_CONFIG = {
    "style": {
        "file": "styles.csv",
        "search_cols": ["Style Category", "Keywords", "Best For", "Type", "AI Prompt Keywords"],
        "output_cols": ["Style Category", "Type", "Keywords", "Primary Colors", "Effects & Animation", "Best For", "Performance", "Accessibility", "Framework Compatibility", "Complexity", "AI Prompt Keywords", "CSS/Technical Keywords", "Implementation Checklist", "Design System Variables"]
    },
    "color": {
        "file": "colors.csv",
        "search_cols": ["Product Type", "Notes"],
        "output_cols": ["Product Type", "Primary (Hex)", "Secondary (Hex)", "CTA (Hex)", "Background (Hex)", "Text (Hex)", "Notes"]
    },
    "chart": {
        "file": "charts.csv",
        "search_cols": ["Data Type", "Keywords", "Best Chart Type", "Accessibility Notes"],
        "output_cols": ["Data Type", "Keywords", "Best Chart Type", "Secondary Options", "Color Guidance", "Accessibility Notes", "Library Recommendation", "Interactive Level"]
    },
    "landing": {
        "file": "landing.csv",
        "search_cols": ["Pattern Name", "Keywords", "Conversion Optimization", "Section Order"],
        "output_cols": ["Pattern Name", "Keywords", "Section Order", "Primary CTA Placement", "Color Strategy", "Conversion Optimization"]
    },
    "product": {
        "file": "products.csv",
        "search_cols": ["Product Type", "Keywords", "Primary Style Recommendation", "Key Considerations"],
        "output_cols": ["Product Type", "Keywords", "Primary Style Recommendation", "Secondary Styles", "Landing Page Pattern", "Dashboard Style (if applicable)", "Color Palette Focus"]
    },
    "ux": {
        "file": "ux-guidelines.csv",
        "search_cols": ["Category", "Issue", "Description", "Platform"],
        "output_cols": ["Category", "Issue", "Platform", "Description", "Do", "Don't", "Code Example Good", "Code Example Bad", "Severity"]
    },
    "typography": {
        "file": "typography.csv",
        "search_cols": ["Font Pairing Name", "Category", "Mood/Style Keywords", "Best For", "Heading Font", "Body Font"],
        "output_cols": ["Font Pairing Name", "Category", "Heading Font", "Body Font", "Mood/Style Keywords", "Best For", "Google Fonts URL", "CSS Import", "Tailwind Config", "Notes"]
    },
    "icons": {
        "file": "icons.csv",
        "search_cols": ["Category", "Icon Name", "Keywords", "Best For"],
        "output_cols": ["Category", "Icon Name", "Keywords", "Library", "Import Code", "Usage", "Best For", "Style"]
    },
    "react": {
        "file": "react-performance.csv",
        "search_cols": ["Category", "Issue", "Keywords", "Description"],
        "output_cols": ["Category", "Issue", "Platform", "Description", "Do", "Don't", "Code Example Good", "Code Example Bad", "Severity"]
    },
    "web": {
        "file": "web-interface.csv",
        "search_cols": ["Category", "Issue", "Keywords", "Description"],
        "output_cols": ["Category", "Issue", "Platform", "Description", "Do", "Don't", "Code Example Good", "Code Example Bad", "Severity"]
    }
}

STACK_CONFIG = {
    "html-tailwind": {"file": "stacks/html-tailwind.csv"},
    "react": {"file": "stacks/react.csv"},
    "nextjs": {"file": "stacks/nextjs.csv"},
    "astro": {"file": "stacks/astro.csv"},
    "vue": {"file": "stacks/vue.csv"},
    "nuxtjs": {"file": "stacks/nuxtjs.csv"},
    "nuxt-ui": {"file": "stacks/nuxt-ui.csv"},
    "svelte": {"file": "stacks/svelte.csv"},
    "swiftui": {"file": "stacks/swiftui.csv"},
    "react-native": {"file": "stacks/react-native.csv"},
    "flutter": {"file": "stacks/flutter.csv"},
    "shadcn": {"file": "stacks/shadcn.csv"},
    "jetpack-compose": {"file": "stacks/jetpack-compose.csv"}
}

# Common columns for all stacks
_STACK_COLS = {
    "search_cols": ["Category", "Guideline", "Description", "Do", "Don't"],
    "output_cols": ["Category", "Guideline", "Description", "Do", "Don't", "Code Good", "Code Bad", "Severity", "Docs URL"]
}

AVAILABLE_STACKS = list(STACK_CONFIG.keys())


# ============ BM25 IMPLEMENTATION ============
class BM25:
    """BM25 ranking algorithm for text search"""

    def __init__(self, k1=1.5, b=0.75):
        self.k1 = k1
        self.b = b
        self.corpus = []
        self.doc_lengths = []
        self.avgdl = 0
        self.idf = {}
        self.doc_freqs = defaultdict(int)
        self.N = 0

    SHORT_TERMS_ALLOWLIST = {"ui", "ux", "bg", "h1", "h2", "h3", "px", "py", "lg", "md", "sm", "2xl", "3xl", "4xl", "xs", "xl"}

    def tokenize(self, text):
        """Lowercase, split, remove punctuation, filter short words but keep important terms"""
        text = re.sub(r'[^\w\s]', ' ', str(text).lower())
        return [w for w in text.split() if len(w) > 2 or w in self.SHORT_TERMS_ALLOWLIST]

    def fit(self, documents):
        """Build BM25 index from documents"""
        self.corpus = [self.tokenize(doc) for doc in documents]
        self.N = len(self.corpus)
        if self.N == 0:
            return
        self.doc_lengths = [len(doc) for doc in self.corpus]
        self.avgdl = sum(self.doc_lengths) / self.N
        
        # Precompute term frequencies for each document
        self.term_freqs = [defaultdict(int) for _ in self.corpus]

        for idx, doc in enumerate(self.corpus):
            seen = set()
            for word in doc:
                self.term_freqs[idx][word] += 1
                if word not in seen:
                    self.doc_freqs[word] += 1
                    seen.add(word)

        for word, freq in self.doc_freqs.items():
            self.idf[word] = log((self.N - freq + 0.5) / (freq + 0.5) + 1)

    def score(self, query):
        """Score all documents against query"""
        query_tokens = self.tokenize(query)
        scores = []

        for idx, doc_len in enumerate(self.doc_lengths):
            score = 0
            doc_term_freqs = self.term_freqs[idx]

            for token in query_tokens:
                if token in self.idf:
                    tf = doc_term_freqs[token]
                    idf = self.idf[token]
                    numerator = tf * (self.k1 + 1)
                    denominator = tf + self.k1 * (1 - self.b + self.b * doc_len / self.avgdl)
                    score += idf * numerator / denominator

            scores.append((idx, score))

        return sorted(scores, key=lambda x: x[1], reverse=True)


# ============ SEARCH FUNCTIONS ============
def _load_csv(filepath):
    """Load CSV and return list of dicts"""
    with open(filepath, 'r', encoding='utf-8') as f:
        return list(csv.DictReader(f))


@lru_cache(maxsize=32)
def _load_and_index(filepath_str, search_cols_tuple):
    """Load CSV and build BM25 index - cached for performance"""
    data = _load_csv(Path(filepath_str))
    documents = [" ".join(str(row.get(col, "")) for col in search_cols_tuple) for row in data]
    bm25 = BM25()
    bm25.fit(documents)
    return data, bm25


def _search_csv(filepath, search_cols, output_cols, query, max_results):
    """Core search function using BM25"""
    if not filepath.exists():
        return []

    data, bm25 = _load_and_index(str(filepath), tuple(search_cols))
    ranked = bm25.score(query)

    # Warn about missing columns in the data once
    if data and output_cols:
        missing = [col for col in output_cols if col not in data[0] and col != ""]
        if missing:
            warnings.warn(f"Missing columns in {filepath.name}: {missing}")

    # Get top results with score > 0
    results = []
    for idx, score in ranked[:max_results]:
        if score > 0:
            row = data[idx]
            results.append({col: row.get(col, "") for col in output_cols if col in row})

    return results


def detect_domain(query):
    """Auto-detect the most relevant domain from query using weighted keywords"""
    query_lower = query.lower()

    domain_keywords = {
        "color": {"color": 2, "palette": 2, "hex": 1, "#": 1, "rgb": 1},
        "chart": {"chart": 2, "graph": 2, "visualization": 1, "trend": 1, "bar": 1, "pie": 1, "scatter": 1, "heatmap": 1, "funnel": 1},
        "landing": {"landing": 2, "page": 1, "cta": 2, "conversion": 2, "hero": 2, "testimonial": 1, "pricing": 1, "section": 1},
        "product": {"saas": 2, "ecommerce": 2, "e-commerce": 2, "fintech": 2, "healthcare": 2, "gaming": 2, "portfolio": 2, "crypto": 2, "dashboard": 2},
        "style": {"style": 2, "design": 1, "ui": 1, "minimalism": 2, "glassmorphism": 2, "neumorphism": 2, "brutalism": 2, "dark mode": 2, "flat": 2, "aurora": 2, "prompt": 1, "css": 1, "implementation": 1, "variable": 1, "checklist": 1, "tailwind": 2},
        "ux": {"ux": 2, "usability": 2, "accessibility": 2, "wcag": 2, "touch": 1, "scroll": 1, "animation": 1, "keyboard": 1, "navigation": 1, "mobile": 1},
        "typography": {"font": 2, "typography": 2, "heading": 1, "serif": 2, "sans": 2},
        "icons": {"icon": 2, "icons": 2, "lucide": 2, "heroicons": 2, "symbol": 1, "glyph": 1, "pictogram": 1, "svg icon": 2},
        "react": {"react": 3, "next.js": 3, "nextjs": 3, "suspense": 2, "memo": 1, "usecallback": 1, "useeffect": 1, "rerender": 2, "bundle": 1, "waterfall": 1, "barrel": 1, "dynamic import": 1, "rsc": 2, "server component": 2},
        "web": {"aria": 2, "focus": 1, "outline": 1, "semantic": 1, "virtualize": 2, "autocomplete": 1, "form": 1, "input type": 1, "preconnect": 1}
    }

    scores = {
        domain: sum(weight for kw, weight in keywords.items() if kw in query_lower)
        for domain, keywords in domain_keywords.items()
    }
    
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "style"


def search(query, domain=None, max_results=MAX_RESULTS):
    """Main search function with auto-domain detection"""
    if domain is None:
        domain = detect_domain(query)

    config = CSV_CONFIG.get(domain, CSV_CONFIG["style"])
    filepath = DATA_DIR / config["file"]

    if not filepath.exists():
        return {"error": f"File not found: {filepath}", "domain": domain}

    results = _search_csv(filepath, config["search_cols"], config["output_cols"], query, max_results)

    return {
        "domain": domain,
        "query": query,
        "file": config["file"],
        "count": len(results),
        "results": results
    }


def search_stack(query, stack, max_results=MAX_RESULTS):
    """Search stack-specific guidelines"""
    if stack not in STACK_CONFIG:
        return {"error": f"Unknown stack: {stack}. Available: {', '.join(AVAILABLE_STACKS)}"}

    filepath = DATA_DIR / STACK_CONFIG[stack]["file"]

    if not filepath.exists():
        return {"error": f"Stack file not found: {filepath}", "stack": stack}

    results = _search_csv(filepath, _STACK_COLS["search_cols"], _STACK_COLS["output_cols"], query, max_results)

    return {
        "domain": "stack",
        "stack": stack,
        "query": query,
        "file": STACK_CONFIG[stack]["file"],
        "count": len(results),
        "results": results
    }
