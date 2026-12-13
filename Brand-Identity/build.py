from pathlib import Path
import cairosvg
from pypdf import PdfWriter

ROOT = Path(__file__).resolve().parent
SVG_DIR = ROOT / "SVG"
PNG_DIR = ROOT / "PNG"
PDF_PATH = ROOT / "BookReader_Фирменный_стиль.pdf"
PNG_DIR.mkdir(exist_ok=True)

slides = sorted(SVG_DIR.glob("[0-9][0-9]_*.svg"))
if len(slides) != 7:
    raise SystemExit(f"Expected 7 SVG slides, found {len(slides)}")

writer = PdfWriter()
for svg_path in slides:
    stem = svg_path.stem
    png_path = PNG_DIR / f"{stem}.png"
    page_pdf = PNG_DIR / f"_{stem}.pdf"
    source = svg_path.read_bytes()
    cairosvg.svg2png(bytestring=source, write_to=str(png_path), output_width=1920, output_height=1080)
    cairosvg.svg2pdf(bytestring=source, write_to=str(page_pdf), output_width=960, output_height=540)
    writer.append(str(page_pdf))
    page_pdf.unlink()

with PDF_PATH.open("wb") as f:
    writer.write(f)

print(f"Built {PDF_PATH} from {len(slides)} editable SVG slides")
