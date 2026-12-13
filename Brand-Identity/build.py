from pathlib import Path
import subprocess
import sys
import zipfile

import cairosvg
from pypdf import PdfWriter

ROOT = Path(__file__).resolve().parent
SVG_DIR = ROOT / "SVG"
PNG_DIR = ROOT / "PNG"
PNG_DIR.mkdir(parents=True, exist_ok=True)
FULL_PDF = ROOT / "BookReader_Фирменный_стиль.pdf"
PZ20_PDF = ROOT / "BookReader_ПЗ20_Носители.pdf"
PACKAGE = ROOT / "BookReader_ПЗ20_Носители_Пакет.zip"

slides = sorted(SVG_DIR.glob("[0-9][0-9]_*.svg"))
if len(slides) != 12:
    raise SystemExit(f"Expected 12 SVG slides (7 identity + 5 applications), found {len(slides)}")

full_writer = PdfWriter()
pz20_writer = PdfWriter()
temporary_pdfs = []

for svg_path in slides:
    stem = svg_path.stem
    png_path = PNG_DIR / f"{stem}.png"
    page_pdf = PNG_DIR / f"_{stem}.pdf"
    source = svg_path.read_bytes()

    cairosvg.svg2png(bytestring=source, write_to=str(png_path), output_width=1920, output_height=1080)
    cairosvg.svg2pdf(bytestring=source, write_to=str(page_pdf), output_width=960, output_height=540)

    full_writer.append(str(page_pdf))
    if stem[:2] in {"08", "09", "10", "11", "12"}:
        pz20_writer.append(str(page_pdf))
    temporary_pdfs.append(page_pdf)

with FULL_PDF.open("wb") as stream:
    full_writer.write(stream)

with PZ20_PDF.open("wb") as stream:
    pz20_writer.write(stream)

for path in temporary_pdfs:
    path.unlink(missing_ok=True)

subprocess.run([sys.executable, str(ROOT / "create_pz20_docx.py")], check=True, cwd=ROOT)

docx_path = ROOT / "BookReader_ПЗ20_Обоснование_и_вывод.docx"
readme_path = ROOT / "README_PZ20.md"
source_files = [ROOT / "build.py", ROOT / "create_pz20_docx.py", readme_path, PZ20_PDF, docx_path]

with zipfile.ZipFile(PACKAGE, "w", compression=zipfile.ZIP_DEFLATED) as archive:
    for path in source_files:
        if path.exists():
            archive.write(path, path.relative_to(ROOT).as_posix())
    for number in ("08", "09", "10", "11", "12"):
        for folder, suffix in ((SVG_DIR, ".svg"), (PNG_DIR, ".png")):
            for path in folder.glob(f"{number}_*{suffix}"):
                archive.write(path, path.relative_to(ROOT).as_posix())

print(f"Built full brandbook: {FULL_PDF}")
print(f"Built PZ20 application: {PZ20_PDF}")
print(f"Built DOCX explanation: {docx_path}")
print(f"Built source and export package: {PACKAGE}")
print(f"Rendered {len(slides)} slides to {PNG_DIR}")
