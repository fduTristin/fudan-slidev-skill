---
name: fudan-slidev
description: Create Fudan University branded Slidev decks from Markdown outlines or academic PDFs. Use when the user says Fudan, 复旦, Slidev, markdown outline to slides, paper PDF to slides, 论文转PPT, or 复旦模板.
---

# Fudan Slidev

Create Fudan University branded Slidev presentations from Markdown outlines, academic paper PDFs, or general Slidev deck requests that should use the Fudan template.

This skill is self-contained: it includes the general Slidev workflow references plus Fudan-specific presentation generation.

Fudan additions include:

- A Fudan-branded slide header on every slide.
- A required logo choice between Chinese and English logo assets.
- Markdown-outline-to-Slidev generation.
- PDF-paper-to-outline-to-Slidev generation using a Python text extraction step.

## Assets

Logo files live in this skill directory:

- `assets/logo_zh.png` - Chinese Fudan logo.
- `assets/logo_en.png` - English Fudan logo.

When creating a deck, copy the chosen file to the generated Slidev project's `public/fudan-logo.png`. The template header references `/fudan-logo.png`, so the selected logo file name is normalized inside the generated project.

## Required Questions

Before generating or modifying a Fudan deck, ask only the missing essentials.

Ask for logo choice unless the user already specified Chinese or English:

- `中文 logo (logo_zh.png)`
- `English logo (logo_en.png)`

Ask for the source file if the user requests Markdown-outline or PDF-paper generation but does not provide a path. If candidate `.md` or `.pdf` files are available, present those candidates and allow a custom path.

Optional questions should be avoided unless needed. Use these defaults when not specified:

- Language: Chinese if the user's request is in Chinese, otherwise English.
- Length: 12-18 slides for a normal paper talk.
- Audience: academic or technical audience.
- Output: create or update a Slidev project in the user's requested directory, or the current working directory if obvious.

## Fudan Template Workflow

For every generated deck:

1. Use the files under `templates/` as the starting point.
2. Copy the selected logo asset to `public/fudan-logo.png` in the generated Slidev project.
3. Include `slide-top.vue` at the project root so the header appears on every slide.
4. Include `style.css` at the project root for Fudan colors, spacing, and typography.
5. Keep the header visible on cover slides unless the user explicitly asks otherwise.
6. Keep Slidev syntax valid: separate slides with `---`, use frontmatter for deck-wide and per-slide options, and use HTML comments for speaker notes.

Minimal generated project layout:

```text
project/
  package.json
  slides.md
  slide-top.vue
  style.css
  public/
    fudan-logo.png
```

## Slidev Workflow

Use the local references under `references/` for Slidev syntax and features. A separate `slidev` skill is not required.

Quick commands:

```bash
pnpm create slidev
pnpm run dev
pnpm run build
pnpm run export
```

Basic Slidev Markdown:

```md
---
theme: default
title: My Presentation
---

# First Slide

Content here

---

# Second Slide

More content

<!--
Presenter notes go here
-->
```

- `---` separates slides.
- The first frontmatter block is deck headmatter.
- Per-slide frontmatter configures individual slides.
- HTML comments become presenter notes.

## Slidev Reference Index

Core references:

| Topic | Description | Reference |
|-------|-------------|-----------|
| Markdown Syntax | Slide separators, frontmatter, notes, code blocks | [core-syntax](references/core-syntax.md) |
| Animations | v-click, v-clicks, motion, transitions | [core-animations](references/core-animations.md) |
| Headmatter | Deck-wide configuration options | [core-headmatter](references/core-headmatter.md) |
| Frontmatter | Per-slide configuration options | [core-frontmatter](references/core-frontmatter.md) |
| CLI Commands | Dev, build, export, theme commands | [core-cli](references/core-cli.md) |
| Components | Built-in Vue components | [core-components](references/core-components.md) |
| Layouts | Built-in slide layouts | [core-layouts](references/core-layouts.md) |
| Exporting | PDF, PPTX, PNG export options | [core-exporting](references/core-exporting.md) |
| Hosting | Build and deploy to various platforms | [core-hosting](references/core-hosting.md) |
| Global Context | $nav, $slidev, composables API | [core-global-context](references/core-global-context.md) |

Code and editor references:

| Feature | Usage | Reference |
|---------|-------|-----------|
| Line highlighting | `` ```ts {2,3} `` | [code-line-highlighting](references/code-line-highlighting.md) |
| Click-based highlighting | `` ```ts {1\|2-3\|all} `` | [code-line-highlighting](references/code-line-highlighting.md) |
| Line numbers | `lineNumbers: true` or `{lines:true}` | [code-line-numbers](references/code-line-numbers.md) |
| Scrollable code | `{maxHeight:'100px'}` | [code-max-height](references/code-max-height.md) |
| Code tabs | `::code-group` with `comark: true` | [code-groups](references/code-groups.md) |
| Monaco editor | `` ```ts {monaco} `` | [editor-monaco](references/editor-monaco.md) |
| Run code | `` ```ts {monaco-run} `` | [editor-monaco-run](references/editor-monaco-run.md) |
| Edit files | `<<< ./file.ts {monaco-write}` | [editor-monaco-write](references/editor-monaco-write.md) |
| Code animations | `` ````md magic-move `` | [code-magic-move](references/code-magic-move.md) |
| TypeScript types | `` ```ts twoslash `` | [code-twoslash](references/code-twoslash.md) |
| Import code | `<<< @/snippets/file.js` | [code-import-snippet](references/code-import-snippet.md) |

Diagrams, math, layout, and styling references:

| Feature | Usage | Reference |
|---------|-------|-----------|
| Mermaid diagrams | `` ```mermaid `` | [diagram-mermaid](references/diagram-mermaid.md) |
| PlantUML diagrams | `` ```plantuml `` | [diagram-plantuml](references/diagram-plantuml.md) |
| LaTeX math | `$inline$` or `$$block$$` | [diagram-latex](references/diagram-latex.md) |
| Canvas size | `canvasWidth`, `aspectRatio` | [layout-canvas-size](references/layout-canvas-size.md) |
| Zoom slide | `zoom: 0.8` | [layout-zoom](references/layout-zoom.md) |
| Scale elements | `<Transform :scale="0.5">` | [layout-transform](references/layout-transform.md) |
| Layout slots | `::right::`, `::default::` | [layout-slots](references/layout-slots.md) |
| Scoped CSS | `<style>` in slide | [style-scoped](references/style-scoped.md) |
| Global layers | `global-top.vue`, `global-bottom.vue` | [layout-global-layers](references/layout-global-layers.md) |
| Draggable elements | `v-drag`, `<v-drag>` | [layout-draggable](references/layout-draggable.md) |
| Icons | `<mdi-icon-name />` | [style-icons](references/style-icons.md) |

Animation, syntax, presenter, and build references:

| Feature | Usage | Reference |
|---------|-------|-----------|
| Click animations | `v-click`, `<v-clicks>` | [core-animations](references/core-animations.md) |
| Rough markers | `v-mark.underline`, `v-mark.circle` | [animation-rough-marker](references/animation-rough-marker.md) |
| Drawing mode | Press `C` or config `drawings:` | [animation-drawing](references/animation-drawing.md) |
| Direction styles | `forward:delay-300` | [style-direction](references/style-direction.md) |
| Note highlighting | `[click]` in notes | [animation-click-marker](references/animation-click-marker.md) |
| Comark syntax | `comark: true` plus `{style="color:red"}` | [syntax-comark](references/syntax-comark.md) |
| Block frontmatter | `` ```yaml `` instead of `---` | [syntax-block-frontmatter](references/syntax-block-frontmatter.md) |
| Import slides | `src: ./other.md` | [syntax-importing-slides](references/syntax-importing-slides.md) |
| Merge frontmatter | Main entry wins | [syntax-frontmatter-merging](references/syntax-frontmatter-merging.md) |
| Recording | Press `G` for camera | [presenter-recording](references/presenter-recording.md) |
| Timer | `duration: 30min`, `timer: countdown` | [presenter-timer](references/presenter-timer.md) |
| Remote control | `slidev --remote` | [presenter-remote](references/presenter-remote.md) |
| Ruby text | `notesAutoRuby:` | [presenter-notes-ruby](references/presenter-notes-ruby.md) |
| Build with PDF | `download: true` | [build-pdf](references/build-pdf.md) |
| Cache images | Automatic for remote URLs | [build-remote-assets](references/build-remote-assets.md) |
| OG image | `seoMeta.ogImage` or `og-image.png` | [build-og-image](references/build-og-image.md) |
| SEO tags | `seoMeta:` | [build-seo-meta](references/build-seo-meta.md) |
| Side editor | Click edit icon | [editor-side](references/editor-side.md) |
| VS Code extension | Install `antfu.slidev` | [editor-vscode](references/editor-vscode.md) |
| Prettier | `prettier-plugin-slidev` | [editor-prettier](references/editor-prettier.md) |
| Eject theme | `slidev theme eject` | [tool-eject-theme](references/tool-eject-theme.md) |
| Slide hooks | `onSlideEnter()`, `onSlideLeave()` | [api-slide-hooks](references/api-slide-hooks.md) |

## Markdown Outline Workflow

Use this workflow when the user provides a Markdown file or asks to generate slides from an outline.

1. If no Markdown path is provided, search for likely `.md` files and ask which one to use.
2. Read the Markdown file.
3. Convert the outline to Slidev Markdown.
4. Treat `#` as the deck title unless the file clearly uses another convention.
5. Treat `##` as main sections or slide titles.
6. Treat `###` as detailed slide titles under the current section.
7. Convert bullet lists into slide bullets, usually 3-5 bullets per slide.
8. Preserve code blocks, equations, image links, citations, and important terminology.
9. Use presenter notes for detail that should not clutter the visual slide.
10. Prefer a clear academic structure: motivation, problem, method, experiments, results, discussion, conclusion.

See `references/markdown-outline-to-slidev.md` for conversion details.

## PDF Paper Workflow

Use this workflow when the user provides a PDF paper or asks to create slides from a paper.

1. If no PDF path is provided, search for candidate `.pdf` files and ask the user which one to use.
2. Run `scripts/extract_pdf.py` on the selected PDF to extract text into Markdown.
3. Read the extracted Markdown text, not the raw PDF binary.
4. Build a structured outline from the paper text.
5. Extract title, authors if available, problem, motivation, contributions, method, experiments, results, limitations, and discussion points.
6. Preserve evidence from the paper: datasets, metrics, baselines, numbers, equations, and named methods.
7. Mark uncertain or missing items as `待确认` instead of inventing claims.
8. Generate the Slidev deck from the outline using the Fudan template.

Run extraction from this skill directory or with an absolute script path:

```bash
python scripts/extract_pdf.py paper.pdf --out paper_extracted.md
```

If `PyMuPDF` is missing, install it before extraction:

```bash
pip install pymupdf
```

See `references/paper-pdf-to-outline.md` for the paper outline structure.

## Slide Quality Rules

- Put one main idea on each slide.
- Avoid dense paragraphs; use short bullets and speaker notes.
- Use section divider slides for long papers.
- Use `v-clicks` only when progressive reveal improves the talk.
- Use code blocks, Mermaid, PlantUML, and LaTeX only when they clarify the content.
- Do not fabricate paper results or claims.
- Keep generated slides editable Markdown, not image-only pages.

## Verification

After creating or updating a deck, verify when feasible:

```bash
pnpm install
pnpm run dev
```

For export:

```bash
pnpm add -D playwright-chromium
pnpm run export
```

Confirm that `public/fudan-logo.png` exists and that the generated project contains `slide-top.vue`.
