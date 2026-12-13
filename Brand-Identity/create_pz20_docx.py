from pathlib import Path
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "BookReader_ПЗ20_Обоснование_и_вывод.docx"
BLUE = RGBColor(52, 152, 245)
INK = RGBColor(17, 19, 24)
MUTED = RGBColor(101, 113, 125)


def set_run(run, size=10, bold=False, color=INK):
    run.font.name = "Inter"
    run.font.size = Pt(size)
    run.bold = bold
    run.font.color.rgb = color


def add_heading(doc, text, size=14):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(9)
    p.paragraph_format.space_after = Pt(4)
    set_run(p.add_run(text), size, True, INK)


def add_body(doc, text, size=9.5):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.line_spacing = 1.12
    set_run(p.add_run(text), size, False, INK)


doc = Document()
section = doc.sections[0]
section.page_width = Cm(21)
section.page_height = Cm(29.7)
section.top_margin = Cm(1.7)
section.bottom_margin = Cm(1.6)
section.left_margin = Cm(1.8)
section.right_margin = Cm(1.8)

normal = doc.styles["Normal"]
normal.font.name = "Inter"
normal.font.size = Pt(10)
normal.font.color.rgb = INK

header = section.header.paragraphs[0]
header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
set_run(header.add_run("BOOKREADER  /  ПРАКТИЧЕСКАЯ РАБОТА №20"), 8, True, MUTED)
footer = section.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
set_run(footer.add_run("BOOKREADER  ·  РАБОТА С НОСИТЕЛЯМИ"), 8, False, MUTED)

title = doc.add_paragraph()
title.paragraph_format.space_after = Pt(2)
set_run(title.add_run("РАБОТА С НОСИТЕЛЯМИ ПРОЕКТА"), 21, True, INK)
subtitle = doc.add_paragraph()
subtitle.paragraph_format.space_after = Pt(8)
set_run(subtitle.add_run("BookReader  /  Обоснование выбора носителей и итоговый вывод"), 11, True, BLUE)

add_heading(doc, "1. Выбранные носители")
add_body(doc, "BookReader — цифровой сервис для чтения и прослушивания книг. Носители выбраны по точкам контакта с аудиторией: знакомство с брендом в городской среде, получение краткой информации в печатном виде и небольшие предметы для повседневного использования.", 9.8)

rows = [
    ("Билборд", "Наружная реклама", "3 × 6 м", "Быстрое узнавание бренда и основного сообщения на расстоянии."),
    ("Ситилайт", "Наружная реклама", "Вертикальный", "Контакт с аудиторией в местах ожидания и пешеходного трафика."),
    ("Флаер", "Печатная продукция", "А5, двусторонний", "Знакомит с двумя сценариями сервиса: чтением и прослушиванием."),
    ("Закладка", "Печатная продукция", "55 × 180 мм", "Связывает бренд с привычным сценарием чтения."),
    ("Стикерпак", "Мерч", "6 наклеек", "Переносит знак, иконки и звуковую волну на личные предметы."),
]
table = doc.add_table(rows=1, cols=4)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.autofit = False
widths = [Cm(2.6), Cm(3.5), Cm(3.2), Cm(7.3)]
for i, cell in enumerate(table.rows[0].cells):
    cell.width = widths[i]
    cell.text = ["Носитель", "Категория", "Формат", "Задача"][i]
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    tc_pr = cell._tc.get_or_add_tcPr()
    fill = OxmlElement("w:shd")
    fill.set(qn("w:fill"), "111318")
    tc_pr.append(fill)
    for p in cell.paragraphs:
        for run in p.runs:
            set_run(run, 8.2, True, RGBColor(255, 255, 255))

for row_index, values in enumerate(rows):
    cells = table.add_row().cells
    for i, value in enumerate(values):
        cells[i].width = widths[i]
        cells[i].text = value
        cells[i].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        fill = OxmlElement("w:shd")
        fill.set(qn("w:fill"), "F2F6FA" if row_index % 2 == 0 else "FFFFFF")
        cells[i]._tc.get_or_add_tcPr().append(fill)
        for p in cells[i].paragraphs:
            p.paragraph_format.space_after = Pt(1)
            for run in p.runs:
                set_run(run, 8.0, i == 0, BLUE if i == 0 else INK)

add_heading(doc, "2. Обоснование выбора носителей")
add_body(doc, "Для BookReader выбраны пять носителей, которые охватывают наружную рекламу, печатную продукцию и мерч, а не дублируют одну категорию. Билборд нужен для широкого охвата и передаёт одно короткое сообщение, которое можно считать за несколько секунд. Ситилайт дополняет наружную рекламу вертикальным форматом и обращается к людям в местах ожидания и пешеходного движения. Двусторонний флаер знакомит с двумя основными сценариями сервиса — чтением и прослушиванием — и сохраняет больше информации, чем наружный макет. Закладка выбрана как естественный для книжного проекта предмет, который поддерживает связь бренда с процессом чтения. Стикерпак переносит фирменный знак, пиктограммы и звуковую волну на личные вещи, повышая повседневную заметность бренда.", 9.2)

doc.add_page_break()
add_heading(doc, "3. Принципы адаптации дизайна")
add_body(doc, "Во всех макетах сохранены тёмная основа #0F1115, синий акцент #3498F5, светлая нейтральная подложка #F8F8F1, логотип BookReader и мотив звуковой волны. Для заголовков и коротких сообщений используется плотная типографическая иерархия на базе Inter.", 9.8)

for label, description in [
    ("Билборд", "Горизонтальная композиция 2:1; одно короткое сообщение, крупный набор и один графический акцент."),
    ("Ситилайт", "Композиция перестроена под вертикальную плоскость: короткие строки и центральная ось."),
    ("Флаер А5", "Две стороны разделяют рекламное сообщение и описание сценариев использования."),
    ("Закладка", "Компактный знак и короткая фраза адаптированы к узкому вытянутому формату."),
    ("Стикерпак", "Фирменные элементы разделены на самостоятельные формы: логотип, иконки, волна и слоган."),
]:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.25)
    p.paragraph_format.first_line_indent = Cm(-0.25)
    p.paragraph_format.space_after = Pt(4)
    set_run(p.add_run("•  " + label + ". "), 9.5, True, BLUE)
    set_run(p.add_run(description), 9.2, False, INK)

add_heading(doc, "4. Проверка целостности")
add_body(doc, "Носители используют общую палитру, логотип и аудиоволну, но не повторяют один и тот же макет: билборд и ситилайт различаются ориентацией и объёмом сообщения, флаер разделяет рекламную и информационную стороны, закладка и стикеры переосмысляют фирменные элементы для небольших физических форматов. Контраст проверен на тёмной и светлой подложках.", 9.3)

add_heading(doc, "5. Итоговый вывод")
add_body(doc, "Наиболее сложной частью стало проектирование билборда и ситилайта, поскольку наружная реклама должна оставаться понятной при кратком контакте и с расстояния. Для каждого носителя пришлось отдельно изменить композицию, масштаб текста и расположение фирменных элементов с учётом его пропорций и условий восприятия. На светлой печатной продукции применена инверсия цветовой схемы, а на наружных макетах сохранена тёмная основа с синим акцентом. Общий логотип, типографика, палитра и звуковая волна обеспечивают узнаваемость BookReader в разных средах.", 9.8)

doc.core_properties.title = "BookReader — Работа с носителями проекта (ПЗ №20)"
doc.core_properties.subject = "Обоснование выбора носителей и итоговый вывод"
doc.core_properties.author = "BookReader"
doc.save(OUT)
print(OUT)
