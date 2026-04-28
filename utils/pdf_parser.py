from __future__ import annotations

import fitz  # PyMuPDF


def extract_text_from_pdf(pdf_bytes: bytes) -> str:
    if not pdf_bytes:
        raise ValueError("Empty PDF bytes")
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    pages = [page.get_text("text") for page in doc]
    doc.close()
    return "\n\n".join(p.strip() for p in pages if p.strip())


def extract_text_by_page(pdf_bytes: bytes) -> list[str]:
    if not pdf_bytes:
        raise ValueError("Empty PDF bytes")
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    pages = [page.get_text("text") for page in doc]
    doc.close()
    return pages
