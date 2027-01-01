#!/usr/bin/env python3
"""Build paper/preprint.pdf from paper/preprint.md.

Needs pandoc on PATH and the `typst` Python package (pip install typst).
pandoc turns the Markdown into Typst markup, including the LaTeX maths, and
typst sets it. Run from the repository root:

    python tools/build_paper.py
"""
from __future__ import annotations

import pathlib
import subprocess

import typst

ROOT = pathlib.Path(__file__).resolve().parents[1]
MD = ROOT / "paper" / "preprint.md"
TYP = ROOT / "paper" / "preprint.typ"
PDF = ROOT / "paper" / "preprint.pdf"

PREAMBLE = '''#set page(paper: "a4", margin: (x: 2.2cm, y: 2.2cm), numbering: "1")
#set text(font: ("Liberation Serif", "DejaVu Serif"), size: 10.5pt, lang: "en")
#set par(justify: true, leading: 0.62em)
#set table(stroke: 0.4pt + luma(170))
#show raw: set text(font: ("DejaVu Sans Mono",), size: 9pt)
#show heading.where(level: 1): set text(size: 15pt)
#show heading.where(level: 2): set text(size: 12pt)
#show heading: set block(above: 1.2em, below: 0.7em)
'''


def main() -> None:
    # --wrap=none matters: a heading broken across lines ends early in Typst.
    body = subprocess.run(["pandoc", str(MD), "-t", "typst", "--wrap=none"],
                          capture_output=True, text=True, check=True).stdout
    TYP.write_text(PREAMBLE + body)
    # pdf_tags=False: the tagged-PDF structure tree makes poppler warn
    # "Suspects object is wrong type" on every read of the file.
    typst.compile(str(TYP), output=str(PDF), pdf_tags=False)
    print(f"wrote {PDF.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
