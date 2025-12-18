from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

from pypdf import PdfReader, PdfWriter


def parse_pages(spec: str) -> list[int]:
    parts = [p.strip() for p in spec.split(",") if p.strip()]
    pages: set[int] = set()
    for part in parts:
        if "-" in part:
            a_str, b_str = [x.strip() for x in part.split("-", 1)]
            a, b = int(a_str), int(b_str)
            if a > b:
                a, b = b, a
            pages.update(range(a, b + 1))
        else:
            pages.add(int(part))
    return sorted(p for p in pages if p > 0)


def extract_page_pdf(src_pdf: Path, page: int, out_pdf: Path) -> None:
    reader = PdfReader(str(src_pdf))
    writer = PdfWriter()
    writer.add_page(reader.pages[page - 1])
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    with out_pdf.open("wb") as f:
        writer.write(f)


def render_pdf_to_png(pdf_path: Path, png_dir: Path, size: int) -> Path:
    png_dir.mkdir(parents=True, exist_ok=True)
    try:
        subprocess.run(
            ["qlmanage", "-t", "-s", str(size), "-o", str(png_dir), str(pdf_path)],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    except FileNotFoundError as e:
        raise RuntimeError("qlmanage not found (macOS QuickLook required)") from e

    out_png = png_dir / f"{pdf_path.name}.png"
    if not out_png.exists():
        raise RuntimeError(f"PNG not produced for {pdf_path.name}")
    return out_png


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pdf", type=Path, required=True)
    parser.add_argument("--pages", type=str, required=True, help="e.g. 55,65,79 or 44-47")
    parser.add_argument("--out-pages-dir", type=Path, default=Path("data/pages"))
    parser.add_argument("--out-png-dir", type=Path, default=Path("data/pages_png"))
    parser.add_argument("--size", type=int, default=1600)
    args = parser.parse_args()

    pages = parse_pages(args.pages)
    for p in pages:
        out_pdf = args.out_pages_dir / f"page_{p}.pdf"
        extract_page_pdf(args.pdf, p, out_pdf)
        render_pdf_to_png(out_pdf, args.out_png_dir, args.size)


if __name__ == "__main__":
    main()


