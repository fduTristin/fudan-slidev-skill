# Fudan Slidev Skill

An Agent Skill for creating Fudan University branded [Slidev](https://github.com/slidevjs/slidev) presentations from Markdown outlines or academic paper PDFs.

This skill is built on the Slidev ecosystem from [`slidevjs/slidev`](https://github.com/slidevjs/slidev). Generated decks use `@slidev/cli`, Vue components, and Slidev Markdown syntax.

It bundles the general Slidev reference notes used for syntax, layouts, code blocks, animations, diagrams, presenter tools, export, and hosting, so OpenCode only needs this `fudan-slidev` skill for Fudan-branded Slidev work.

## Features

- Fudan header template with selectable Chinese or English logo.
- Slidev project scaffolding.
- Bundled Slidev reference library for general Slidev authoring.
- Markdown outline to Slidev deck generation.
- Academic PDF to extracted text, structured outline, and Slidev deck generation.

## Installation

Install with the Agent Skills CLI:

```bash
npx skills add fduTristin/fudan-slidev-skill
```

Install specifically for OpenCode:

```bash
npx skills add fduTristin/fudan-slidev-skill -a opencode
```

Install globally for OpenCode:

```bash
npx skills add fduTristin/fudan-slidev-skill -a opencode -g
```

List available skills without installing:

```bash
npx skills add fduTristin/fudan-slidev-skill --list
```

## Typical Prompts

```text
用复旦模板把 outline.md 做成 Slidev 演示文稿
```

```text
读取这篇论文 PDF，先总结大纲，再生成复旦风格 slides
```

```text
Create a Fudan-branded Slidev deck from this Markdown outline using the English logo
```

## Logo Assets

Logo files live in:

```text
assets/logo_zh.png
assets/logo_en.png
```

When generating a deck, the agent asks which logo to use and copies the selected file to:

```text
public/fudan-logo.png
```

## Files

- `SKILL.md` - Main skill instructions.
- `templates/` - Starter Slidev project files.
- `scripts/extract_pdf.py` - PDF text extraction helper.
- `references/` - Detailed workflow references plus bundled Slidev syntax, layout, code, animation, diagram, build, export, and presenter references.
- `assets/` - Fudan logo assets used by the generated Slidev template.

## Attribution

This skill is based on and designed for [Slidev](https://github.com/slidevjs/slidev), an open-source presentation framework for developers. Slidev is licensed under the MIT License by its contributors.

This repository is not affiliated with, endorsed by, or officially maintained by Slidev, Fudan University, or their respective maintainers. Fudan names and logo assets belong to their respective rights holders. Check the applicable usage rules before publishing or distributing generated decks.

## License

Code, prompts, and template files in this repository are released under the MIT License unless otherwise noted. Logo assets and third-party trademarks are not covered by this license.
