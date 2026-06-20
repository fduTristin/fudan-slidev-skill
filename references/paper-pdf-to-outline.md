---
name: paper-pdf-to-outline
description: Extract academic paper structure from parsed PDF text before generating Slidev slides
---

# Paper PDF to Outline

## Extraction Step

Do not summarize from the raw PDF binary. First extract text with:

```bash
python scripts/extract_pdf.py paper.pdf --out paper_extracted.md
```

If the script reports missing PyMuPDF, install it with:

```bash
pip install pymupdf
```

If many pages say `[No extractable text found on this page]`, the PDF is likely scanned and requires OCR. Ask the user whether to provide an OCR version or allow an OCR workflow.

## Outline Fields

Build a structured outline with these fields:

- Title
- Authors and venue, if available
- Research problem
- Motivation
- Core contributions
- Method overview
- Technical details worth explaining
- Experiments
- Datasets
- Baselines
- Metrics
- Main results
- Ablations or analysis
- Limitations
- Discussion points
- Suggested slide sequence

## Evidence Rules

- Preserve exact numbers when available.
- Preserve dataset, metric, and baseline names.
- Preserve equation meanings if equations are extractable.
- Mark uncertain items as `待确认`.
- Do not invent claims, results, or limitations.

## Suggested Slide Sequence

For a 12-18 slide paper talk:

1. Title
2. Background
3. Problem
4. Motivation
5. Contributions
6. Method overview
7. Method details
8. Experimental setup
9. Main results
10. Analysis or ablation
11. Limitations
12. Takeaways

Add or remove slides based on the paper and requested talk length.
