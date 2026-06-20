import argparse
from pathlib import Path


def _extract_with_pymupdf(pdf_path: Path) -> list[str]:
    try:
        import fitz  # type: ignore
    except ImportError as exc:
        raise RuntimeError(
            "PyMuPDF is required. Install it with: pip install pymupdf"
        ) from exc

    doc = fitz.open(pdf_path)
    pages: list[str] = []

    for index, page in enumerate(doc, start=1):
        text = page.get_text("text").strip()
        if text:
            pages.append(f"## Page {index}\n\n{text}")
        else:
            pages.append(f"## Page {index}\n\n[No extractable text found on this page]")

    return pages


def extract_pdf(pdf_path: Path, output_path: Path) -> None:
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    pages = _extract_with_pymupdf(pdf_path)
    content = "# Extracted PDF Text\n\n" + "\n\n---\n\n".join(pages) + "\n"

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(content, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract text from a PDF into Markdown.")
    parser.add_argument("pdf", type=Path, help="Input PDF path")
    parser.add_argument(
        "--out",
        type=Path,
        default=Path("paper_extracted.md"),
        help="Output Markdown path",
    )
    args = parser.parse_args()

    extract_pdf(args.pdf, args.out)
    print(f"Extracted text written to {args.out}")


if __name__ == "__main__":
    main()
