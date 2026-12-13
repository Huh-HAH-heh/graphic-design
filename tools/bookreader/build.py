from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZIP_DEFLATED
import shutil

import cairosvg
from pypdf import PdfWriter

ROOT = Path(__file__).resolve().parents[2]
WORKS = [
    ("ПЗ15_Фирменный_стиль", ("01","02","03","04","05","06","07","08"), "PDF/BookReader_ПЗ19_Фирменный_стиль.pdf", "Исходники/BookReader_ПЗ19_Фирменный_стиль_Исходники.zip"),
    ("ПЗ16_Носители", ("08","09","10","11","12"), "PDF/BookReader_ПЗ20_Носители.pdf", "Исходники/BookReader_ПЗ20_Носители_Пакет.zip"),
    ("ПЗ17_Веб_стиль", ("13","14","15","16","17","18","19"), "PDF/BookReader_ПЗ21_Веб_стиль.pdf", "Исходники/BookReader_ПЗ21_Веб_стиль_Исходники.zip"),
]
BRANDBOOK = ROOT / "ПЗ18_Брендбук"
BRANDBOOK_INTRO = BRANDBOOK / "SVG/02_Описание_бренда.svg"
BRANDBOOK_CONCLUSION = BRANDBOOK / "SVG/21_Итоги.svg"


def append_extra_page(svg_path, temp_root, full_writer):
    source = svg_path.read_bytes()
    png_path = BRANDBOOK / "PNG" / (svg_path.stem + ".png")
    page_pdf = temp_root / (svg_path.stem + ".pdf")
    png_path.parent.mkdir(parents=True, exist_ok=True)
    cairosvg.svg2png(bytestring=source, write_to=str(png_path))
    cairosvg.svg2pdf(bytestring=source, write_to=str(page_pdf), output_width=960, output_height=540)
    full_writer.append(str(page_pdf))


def build_work(folder_name, numbers, pdf_rel, zip_rel, temp_root, full_writer):
    folder = ROOT / folder_name
    svg_dir = folder / "SVG"
    png_dir = folder / "PNG"
    png_dir.mkdir(parents=True, exist_ok=True)
    slides = []
    for number in numbers:
        found = sorted(svg_dir.glob(number + "_*.svg"))
        if len(found) != 1:
            raise RuntimeError(f"{folder_name}: expected one SVG for {number}, found {len(found)}")
        slides.extend(found)

    writer = PdfWriter()
    for svg in slides:
        source = svg.read_bytes()
        png_path = png_dir / (svg.stem + ".png")
        page_pdf = temp_root / (svg.stem + ".pdf")
        # PNG exports retain each source's native dimensions (including 4:5 and 9:16 formats).
        cairosvg.svg2png(bytestring=source, write_to=str(png_path))
        # PDF pages use the required 16:9 presentation canvas; the original SVG aspect ratio is preserved.
        cairosvg.svg2pdf(bytestring=source, write_to=str(page_pdf), output_width=960, output_height=540)
        writer.append(str(page_pdf))

        full_writer.append(str(page_pdf))
        if folder_name == "ПЗ15_Фирменный_стиль" and svg.name.startswith("01_"):
            # The brand description follows the cover in the combined brandbook only.
            append_extra_page(BRANDBOOK_INTRO, temp_root, full_writer)

    output = folder / pdf_rel
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("wb") as stream:
        writer.write(stream)

    zip_path = folder / zip_rel
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(zip_path, "w", ZIP_DEFLATED) as archive:
        for subdir in ("SVG", "PNG"):
            base = folder / subdir
            for item in sorted(base.rglob("*")):
                if item.is_file():
                    archive.write(item, item.relative_to(folder).as_posix())
        for rel in ("README.md", pdf_rel):
            item = folder / rel
            if item.exists():
                archive.write(item, item.relative_to(folder).as_posix())
        if folder_name == "ПЗ16_Носители":
            docx = folder / "DOCX/BookReader_ПЗ20_Обоснование_и_вывод.docx"
            if docx.exists():
                archive.write(docx, docx.relative_to(folder).as_posix())
        if folder_name == "ПЗ17_Веб_стиль":
            docx = folder / "DOCX/BookReader_ПЗ21_Обоснование_и_вывод.docx"
            if docx.exists():
                archive.write(docx, docx.relative_to(folder).as_posix())
    return len(slides)


def main():
    full_writer = PdfWriter()
    counts = []
    with TemporaryDirectory(prefix="bookreader-") as temp:
        temp_root = Path(temp)
        for folder_name, numbers, pdf_rel, zip_rel in WORKS:
            counts.append(build_work(folder_name, numbers, pdf_rel, zip_rel, temp_root, full_writer))

        # The final conclusion is mandatory in PZ18 and appears as the last page of the combined brandbook.
        append_extra_page(BRANDBOOK_CONCLUSION, temp_root, full_writer)

        full = BRANDBOOK / "PDF/BookReader_Брендбук_ПЗ18.pdf"
        full.parent.mkdir(parents=True, exist_ok=True)
        with full.open("wb") as stream:
            full_writer.write(stream)

        # Assignment-specific names required by the source briefs (PZ18 -> PZ22, defense PZ20 -> PZ23).
        shutil.copyfile(full, BRANDBOOK / "PDF/BookReader_ПЗ22_Брендбук.pdf")
        defense_dir = ROOT / "ПЗ20_Защита_проекта"
        defense_dir.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(full, defense_dir / "BookReader_ПЗ23_Защита_проекта.pdf")

    print(f"Built PZ15={counts[0]} pages, PZ16={counts[1]} pages, PZ17={counts[2]} pages, PZ18={sum(counts) + 2} pages.")


if __name__ == "__main__":
    main()
