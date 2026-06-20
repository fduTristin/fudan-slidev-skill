---
name: fudan-theme
description: Fudan University Slidev branding rules and header template usage
---

# Fudan Theme

## Logo Choice

Always ask the user which logo to use unless already specified:

- Chinese logo: `assets/logo_zh.png`
- English logo: `assets/logo_en.png`

Copy the selected logo into the generated Slidev project as:

```text
public/fudan-logo.png
```

The generated deck should not reference `logo_zh.png` or `logo_en.png` directly. Normalizing the selected asset to `fudan-logo.png` keeps `slide-top.vue` stable.

## Header

Use `slide-top.vue` at the Slidev project root. Slidev renders this file above each slide.

The header should contain:

- Fudan logo on the left.
- A thin horizontal rule extending to the right.
- No heavy decoration that competes with slide content.

Keep the header on cover slides unless the user asks to hide it.

## Style

Use `style.css` at the Slidev project root.

Recommended defaults:

- Deep Fudan blue for titles and rules.
- Dark ink text for body content.
- Muted warm paper background.
- Red only as an accent.

Slides should remain academic, clean, and readable. Avoid decorative effects that reduce legibility in exported PDFs.
