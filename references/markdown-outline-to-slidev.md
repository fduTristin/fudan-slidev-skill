---
name: markdown-outline-to-slidev
description: Convert Markdown outlines into Fudan-branded Slidev presentations
---

# Markdown Outline to Slidev

## Input Handling

If the user does not provide a Markdown path, search for likely `.md` files and ask which one to use.

Read the outline before generating slides. Do not infer content from the file name alone.

## Heading Mapping

- `#` becomes the deck title.
- `##` becomes a section slide or a major content slide.
- `###` becomes a detailed slide under the current section.
- Lower-level headings are usually folded into bullets or speaker notes.

## Content Mapping

- Bullet lists become slide bullets.
- Long bullet lists should be split across multiple slides.
- Code blocks should remain fenced code blocks with the original language tag.
- Images should remain Markdown images or become layout-specific image slides.
- Blockquotes can use `layout: quote` when visually useful.
- Equations should remain LaTeX when present.

## Slide Density

Prefer:

- 1 main idea per slide.
- 3-5 bullets per slide.
- Short phrases instead of paragraphs.
- Speaker notes for supporting explanation.

## Recommended Deck Structure

For technical or academic talks, use:

1. Cover
2. Agenda
3. Motivation
4. Problem or research question
5. Method or system design
6. Key examples or analysis
7. Experiments or evaluation
8. Results
9. Limitations
10. Conclusion

Adapt the structure to the outline instead of forcing every section.
