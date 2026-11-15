#!/usr/bin/env python3
"""Watermerkt het gearchiveerde document na consumptie.

Wordt door Paperless aangeroepen met: <documentpad> <bronpad>
Metadata komt binnen als DOCUMENT_* omgevingsvariabelen.
"""
import os
import sys
from datetime import date
from pathlib import Path

import pikepdf

WATERMARK_TEXT = os.environ.get("WATERMARK_TEXT", "KOPIE")
OVERLAY_PDF = os.environ.get("WATERMARK_OVERLAY_PDF")  # optioneel: eigen watermerk-PDF


def maak_watermerk_pdf(tekst: str) -> pikepdf.Pdf:
    pdf = pikepdf.new()
    page = pdf.add_blank_page(page_size=(595, 842))  # A4 in punten
    font = pdf.make_indirect(
        pikepdf.Dictionary(
            Type=pikepdf.Name.Font,
            Subtype=pikepdf.Name.Type1,
            BaseFont=pikepdf.Name.Helvetica,
        )
    )
    stream = pdf.make_stream(
        (
            f"q 0.92 g BT /F1 50 Tf 0 400 Td "
            f"-20 0 Td ({tekst}) Tj ET Q"
        ).encode()
    )
    page.Contents = stream
    page.Resources = pikepdf.Dictionary(Font=pikepdf.Dictionary(F1=font))
    return pdf


def main() -> None:
    doc_pad = Path(sys.argv[1])
    if doc_pad.suffix.lower() != ".pdf":
        return

    if OVERLAY_PDF and Path(OVERLAY_PDF).exists():
        wm = pikepdf.open(OVERLAY_PDF)
    else:
        datum = date.today().isoformat()
        wm = maak_watermerk_pdf(f"{WATERMARK_TEXT} {datum}")

    src = pikepdf.open(doc_pad, allow_overwriting_input=True)
    wm_page = wm.pages[0]
    for page in src.pages:
        page.add_overlay(wm_page)
    src.save(doc_pad)


if __name__ == "__main__":
    main()