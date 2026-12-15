"""Print page-labelled local PDF text. Never perform OCR or fetch URLs."""
import argparse
from pathlib import Path
import re
import sys

from pypdf import PdfReader


def extract(filename):
    if re.match(r"^(?:[/\\]{2}|[A-Za-z][\w+.-]+:)", filename):
        raise ValueError("Expected a local PDF path")
    source = Path(filename)
    if not source.is_file() or source.suffix.lower() != ".pdf":
        raise ValueError("Expected a local PDF file")
    found = False
    with source.open("rb") as stream:
        reader = PdfReader(stream)
        for number, page in enumerate(reader.pages, 1):
            text = (page.extract_text() or "").strip()
            print(f"--- PDF page {number} ---")
            print(text or "[No extractable text on this page]")
            found |= bool(text)
    if not found:
        print("No readable text layer. Please supply OCR or searchable PDF.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("pdf")
    path = args.parse_args().pdf
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        sys.exit(extract(path))
    except Exception as exc:
        sys.exit(f"Cannot read local PDF ({type(exc).__name__}). Check format and encryption.")
