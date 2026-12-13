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
PZ20_ZIP = ROOT / "BookReader_ПЗ20_Носители_Пакет.zip"
PZ21_PDF = ROOT / "BookReader_ПЗ21_Веб_стиль.pdf"
PZ21_DOCX = ROOT / "BookReader_ПЗ21_Обоснование_и_вывод.docx"
PZ21_ZIP = ROOT / "BookReader_ПЗ21_Веб_стиль_Исходники.zip"

subprocess.run([sys.executable, str(ROOT / "create_pz21_assets.py")], cwd=ROOT, check=True)
slides = sorted(SVG_DIR.glob("[0-9][0-9]_*.svg"))
if len(slides) != 19:
    raise SystemExit(f"Expected 19 SVG pages (7 identity + 5 PZ20 + 7 PZ21), found {len(slides)}")

full_writer = PdfWriter()
pz20_writer = PdfWriter()
pz21_writer = PdfWriter()
for svg_path in slides:
    stem = svg_path.stem
    png_path = PNG_DIR / f"{stem}.png"
    temp_pdf = PNG_DIR / f"_{stem}.pdf"
    source = svg_path.read_bytes()
    cairosvg.svg2png(bytestring=source, write_to=str(png_path))
    cairosvg.svg2pdf(bytestring=source, write_to=str(temp_pdf))
    full_writer.append(str(temp_pdf))
    if stem.startswith(("08_", "09_", "10_", "11_", "12_")):
        pz20_writer.append(str(temp_pdf))
    if stem.startswith(("13_", "14_", "15_", "16_", "17_", "18_", "19_")):
        pz21_writer.append(str(temp_pdf))
    temp_pdf.unlink(missing_ok=True)

with FULL_PDF.open("wb") as stream:
    full_writer.write(stream)
with PZ20_PDF.open("wb") as stream:
    pz20_writer.write(stream)
with PZ21_PDF.open("wb") as stream:
    pz21_writer.write(stream)

if (ROOT / "create_pz20_docx.py").exists():
    subprocess.run([sys.executable, str(ROOT / "create_pz20_docx.py")], cwd=ROOT, check=True)
subprocess.run([sys.executable, str(ROOT / "create_pz21_docx.py")], cwd=ROOT, check=True)

with zipfile.ZipFile(PZ20_ZIP, "w", compression=zipfile.ZIP_DEFLATED) as archive:
    for path in [PZ20_PDF, ROOT / "BookReader_ПЗ20_Обоснование_и_вывод.docx", ROOT / "README_PZ20.md"]:
        if path.exists():
            archive.write(path, path.relative_to(ROOT).as_posix())
    for number in ("08", "09", "10", "11", "12"):
        for folder, suffix in ((SVG_DIR, ".svg"), (PNG_DIR, ".png")):
            for path in folder.glob(f"{number}_*{suffix}"):
                archive.write(path, path.relative_to(ROOT).as_posix())

with zipfile.ZipFile(PZ21_ZIP, "w", compression=zipfile.ZIP_DEFLATED) as archive:
    for path in [PZ21_PDF, PZ21_DOCX, ROOT / "README_PZ21.md", ROOT / "create_pz21_assets.py", ROOT / "create_pz21_docx.py"]:
        if path.exists():
            archive.write(path, path.relative_to(ROOT).as_posix())
    for number in ("13", "14", "15", "16", "17", "18", "19"):
        for folder, suffix in ((SVG_DIR, ".svg"), (PNG_DIR, ".png")):
            for path in folder.glob(f"{number}_*{suffix}"):
                archive.write(path, path.relative_to(ROOT).as_posix())

print(f"Built full brandbook: {FULL_PDF} ({len(slides)} pages)")
print(f"Built PZ20 PDF and ZIP")
print(f"Built PZ21 PDF: {PZ21_PDF}")
print(f"Built PZ21 DOCX: {PZ21_DOCX}")
print(f"Built PZ21 sources: {PZ21_ZIP}")
