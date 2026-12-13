from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZIP_DEFLATED
import cairosvg
from pypdf import PdfWriter

ROOT = Path(__file__).resolve().parents[2]
WORKS = [
    ("ПЗ15_Фирменный_стиль", ("01","02","03","04","05","06","07"), "PDF/BookReader_ПЗ19_Фирменный_стиль.pdf", "Исходники/BookReader_ПЗ19_Фирменный_стиль_Исходники.zip"),
    ("ПЗ16_Носители", ("08","09","10","11","12"), "PDF/BookReader_ПЗ20_Носители.pdf", "Исходники/BookReader_ПЗ20_Носители_Пакет.zip"),
    ("ПЗ17_Веб_стиль", ("13","14","15","16","17","18","19"), "PDF/BookReader_ПЗ21_Веб_стиль.pdf", "Исходники/BookReader_ПЗ21_Веб_стиль_Исходники.zip"),
]

def build_work(folder_name, numbers, pdf_rel, zip_rel, temp_root, full_writer):
    folder=ROOT/folder_name
    svg_dir=folder/"SVG"
    png_dir=folder/"PNG"
    png_dir.mkdir(parents=True,exist_ok=True)
    slides=[]
    for number in numbers:
        found=sorted(svg_dir.glob(number+"_*.svg"))
        if len(found)!=1:
            raise RuntimeError(f"{folder_name}: expected one SVG for {number}, found {len(found)}")
        slides.extend(found)
    writer=PdfWriter()
    for svg in slides:
        source=svg.read_bytes()
        png_dir_path=png_dir/(svg.stem+".png")
        page_pdf=temp_root/(svg.stem+".pdf")
        cairosvg.svg2png(bytestring=source,write_to=str(png_dir_path))  # Preserve each SVG native dimensions (desktop, post, story).
        cairosvg.svg2pdf(bytestring=source,write_to=str(page_pdf),output_width=960,output_height=540)
        writer.append(str(page_pdf))
        full_writer.append(str(page_pdf))
    output=folder/pdf_rel
    output.parent.mkdir(parents=True,exist_ok=True)
    with output.open("wb") as stream:
        writer.write(stream)
    zip_path=folder/zip_rel
    zip_path.parent.mkdir(parents=True,exist_ok=True)
    with ZipFile(zip_path,"w",ZIP_DEFLATED) as archive:
        for subdir in ("SVG","PNG"):
            base=folder/subdir
            for item in sorted(base.rglob("*")):
                if item.is_file():
                    archive.write(item,item.relative_to(folder).as_posix())
        for rel in ("README.md",pdf_rel):
            item=folder/rel
            if item.exists(): archive.write(item,item.relative_to(folder).as_posix())
        if folder_name=="ПЗ16_Носители":
            docx=folder/"DOCX/BookReader_ПЗ20_Обоснование_и_вывод.docx"
            if docx.exists(): archive.write(docx,docx.relative_to(folder).as_posix())
        if folder_name=="ПЗ17_Веб_стиль":
            docx=folder/"DOCX/BookReader_ПЗ21_Обоснование_и_вывод.docx"
            if docx.exists(): archive.write(docx,docx.relative_to(folder).as_posix())
    return len(slides)

def main():
    full_writer=PdfWriter()
    counts=[]
    with TemporaryDirectory(prefix="bookreader-") as temp:
        temp_root=Path(temp)
        for folder,numbers,pdf_rel,zip_rel in WORKS:
            counts.append(build_work(folder,numbers,pdf_rel,zip_rel,temp_root,full_writer))
        full=ROOT/"ПЗ18_Брендбук/PDF/BookReader_Брендбук_ПЗ18.pdf"
        full.parent.mkdir(parents=True,exist_ok=True)
        with full.open("wb") as stream: full_writer.write(stream)
    print(f"Built PZ15={counts[0]} pages, PZ16={counts[1]} pages, PZ17={counts[2]} pages, PZ18={sum(counts)} pages.")

if __name__=="__main__":
    main()
