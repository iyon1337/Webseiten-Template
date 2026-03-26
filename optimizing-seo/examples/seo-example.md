# SEO Examples

Framework-specific examples for implementing SEO metadata, Open Graph tags, and JSON-LD structured data.

---

## 1. Next.js (App Router) Example

```tsx
// page.tsx
import { Metadata } from 'next';

export const metadata: Metadata = {
  title: 'Modern Web Design Solutions | Acme Corp',
  description: 'Transform your digital presence with Acme Corp.',
  openGraph: {
    title: 'Modern Web Design Solutions | Acme Corp',
    description: 'Transform your digital presence with Acme Corp.',
    url: 'https://www.acmecorp.com',
    siteName: 'Acme Corp',
    images: [{ url: '/og-image.jpg', width: 1200, height: 630 }],
    type: 'website',
  },
  twitter: {
    card: 'summary_large_image',
    title: 'Modern Web Design Solutions | Acme Corp',
    images: ['/og-image.jpg'],
  },
};

export default function Page() {
  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "Acme Corp",
    "url": "https://www.acmecorp.com"
  };

  return (
    <main>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }} />
      <header>...</header>
      <section>...</section>
    </main>
  );
}
```

---

## 2. Astro Example

```astro
---
// src/pages/index.astro
const title = "Modern Web Design Solutions | Acme Corp";
const description = "Transform your digital presence with Acme Corp.";

const jsonLd = {
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Acme Corp",
  "url": "https://www.acmecorp.com"
};
---
<head>
  <title>{title}</title>
  <meta name="description" content={description} />
  <meta property="og:title" content={title} />
  <meta property="og:type" content="website" />
  <script type="application/ld+json" set:html={JSON.stringify(jsonLd)} />
</head>
<body>
  <main>
    <section>...</section>
  </main>
</body>
```

---

## 3. Vanilla HTML Example

```html
<!-- index.html -->
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Modern Web Design Solutions | Acme Corp</title>
  <meta name="description" content="Transform your digital presence with Acme Corp.">
  <meta property="og:title" content="Modern Web Design Solutions | Acme Corp">
  <meta property="og:type" content="website">
  <meta property="og:url" content="https://www.acmecorp.com">
  <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": "Organization",
      "name": "Acme Corp",
      "url": "https://www.acmecorp.com"
    }
  </script>
</head>
<body>
  <main>
    <header>...</header>
    <section>...</section>
  </main>
</body>
</html>
```
