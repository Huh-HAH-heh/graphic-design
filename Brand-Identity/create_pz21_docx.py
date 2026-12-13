from pathlib import Path
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.shared import Cm, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "BookReader_ПЗ21_Обоснование_и_вывод.docx"
BLUE = RGBColor(52, 152, 245)
INK = RGBColor(17, 19, 24)
MUTED = RGBColor(101, 113, 125)

def style_run(run, size=10, bold=False, color=INK, italic=False):
    run.font.name = "Inter"
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = color

def heading(doc, label, size=14):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(9)
    p.paragraph_format.space_after = Pt(4)
    style_run(p.add_run(label), size, True, INK)

def body(doc, text, size=9.5):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.13
    style_run(p.add_run(text), size, False, INK)

doc = Document()
sec = doc.sections[0]
sec.page_width = Cm(21)
sec.page_height = Cm(29.7)
sec.top_margin = Cm(1.7)
sec.bottom_margin = Cm(1.6)
sec.left_margin = Cm(1.9)
sec.right_margin = Cm(1.9)
normal = doc.styles["Normal"]
normal.font.name = "Inter"
normal.font.size = Pt(10)
normal.font.color.rgb = INK
header = sec.header.paragraphs[0]
header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
style_run(header.add_run("BOOKREADER  /  ПРАКТИЧЕСКАЯ РАБОТА №21"), 8, True, MUTED)
footer = sec.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
style_run(footer.add_run("ВЕБ-СТИЛЬ  ·  BOOKREADER"), 8, False, MUTED)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(2)
style_run(p.add_run("ФИРМЕННЫЙ СТИЛЬ ДЛЯ ВЕБ-РЕСУРСОВ"), 20, True, INK)
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
style_run(p.add_run("BookReader  /  Обоснование решений и итоговый вывод"), 11, True, BLUE)

heading(doc, "1. Состав цифровых носителей")
body(doc, "Для проекта разработан фиксированный набор цифровых носителей: главная страница сайта, рекламная кампания в социальных сетях и страница 404. Главная страница презентует сервис и ведёт пользователя к выбору книги; социальные форматы знакомят с его ключевыми сценариями; страница 404 помогает вернуться к каталогу.", 9.6)

rows = [
    ("Главная страница", "1920 px по ширине", "Первый экран, описание сервиса, преимущества, каталог, CTA и навигация."),
    ("Социальные посты", "3 макета · 1080 × 1350", "Знакомство с брендом, чтение и аудио, продолжение с сохранённого места."),
    ("Социальные сторис", "2 макета · 1080 × 1920", "Короткие вертикальные сообщения для мобильного просмотра."),
    ("Страница 404", "1920 × 1080", "Объяснение ошибки и заметный возврат на главную страницу."),
]
table = doc.add_table(rows=1, cols=3)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.autofit = False
widths = [Cm(3.6), Cm(3.5), Cm(9.5)]
for i, cell in enumerate(table.rows[0].cells):
    cell.width = widths[i]
    cell.text = ["Носитель", "Формат", "Назначение"][i]
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), "111318")
    tc_pr.append(shd)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    for pp in cell.paragraphs:
        for rr in pp.runs:
            style_run(rr, 8.3, True, RGBColor(255,255,255))
for ri, row in enumerate(rows):
    cells = table.add_row().cells
    for i, val in enumerate(row):
        cells[i].width = widths[i]
        cells[i].text = val
        shd = OxmlElement("w:shd")
        shd.set(qn("w:fill"), "F1F5F8" if ri % 2 == 0 else "FFFFFF")
        cells[i]._tc.get_or_add_tcPr().append(shd)
        cells[i].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        for pp in cells[i].paragraphs:
            pp.paragraph_format.space_after = Pt(1)
            for rr in pp.runs:
                style_run(rr, 8.1, i == 0, BLUE if i == 0 else INK)

heading(doc, "2. Обоснование дизайнерских решений")
body(doc, "Для веб-среды сохранены основные признаки BookReader: тёмная основа, синий акцент, светлая нейтральная поверхность, знак книги со звуковыми дугами и типографика на базе Inter. Вместо печатной композиции использована модульная структура с крупными секциями, навигацией и понятными действиями, чтобы пользователь мог быстро понять назначение сервиса. На первом экране главной страницы вынесены основное обещание продукта, краткое описание и два действия — выбор книги и знакомство с возможностями. Карточки чтения и прослушивания разделены визуально, но связаны общей сеткой, цветами и графическим языком. Социальная кампания адаптирована под вертикальные и квадратоподобные мобильные сценарии: каждый пост раскрывает одну мысль, а сторис используют короткий заголовок и один призыв к действию. На странице 404 сохранены навигация и контрастная кнопка возврата, поэтому ошибка не становится тупиком для пользователя.", 9.35)

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(5)
p.paragraph_format.space_after = Pt(3)
style_run(p.add_run("Проверка пользовательского опыта"), 11, True, BLUE)
body(doc, "Иерархия строится от главного сообщения к пояснению и действию. Контрастные пары цветов отделяют текст от фона, интерактивные элементы визуально выделены, а одинаковые отступы и радиусы карточек поддерживают ритм между экранами. Макеты являются визуальными дизайн-концептами: кнопки показывают предполагаемые действия, но не подключены к реальному сайту.", 9.2)

doc.add_page_break()
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(2)
style_run(p.add_run("ИТОГИ АДАПТАЦИИ"), 20, True, INK)
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
style_run(p.add_run("От печатной айдентики к цифровому взаимодействию"), 11, True, BLUE)

heading(doc, "3. Итоговый вывод")
body(doc, "Наиболее сложной частью адаптации стало построение главной страницы: необходимо было совместить презентацию продукта, навигацию и призывы к действию, не перегружая первый экран. В отличие от печатных носителей, веб-дизайн должен учитывать последовательность просмотра, повторяющиеся элементы интерфейса, мобильные форматы и понятность действий. Поэтому фирменные цвета и графика сохранены, а композиция, плотность текста и иерархия переработаны под экран и пользовательский сценарий. В результате BookReader воспринимается не только как визуальный бренд, но и как цифровой сервис с единым стилем на главной странице, в рекламе и при возникновении ошибки.", 10)

heading(doc, "4. Состав материалов")
for label, detail in [
    ("13_Главная_страница.svg / PNG", "Полный макет главной страницы сайта шириной 1920 px."),
    ("14–16_Соцсети_Пост_01–03.svg / PNG", "Три поста рекламной кампании."),
    ("17–18_Соцсети_Сторис_01–02.svg / PNG", "Две мобильные сторис."),
    ("19_Страница_404.svg / PNG", "Страница ошибки с возвратом на главную."),
]:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(.25)
    p.paragraph_format.first_line_indent = Cm(-.25)
    p.paragraph_format.space_after = Pt(5)
    style_run(p.add_run("•  " + label + " — "), 9.3, True, BLUE)
    style_run(p.add_run(detail), 9.2, False, INK)

heading(doc, "5. Примечание к инструменту")
body(doc, "Исходные макеты подготовлены в редактируемом SVG и готовы к импорту в Figma с сохранением векторных объектов и текстовых слоёв. В рамках этого комплекта подтверждён экспорт и проверка макетов; непосредственное размещение и редактирование в Figma остаётся отдельным шагом, поскольку доступ к инструменту Figma был ограничен лимитом вызовов.", 9.2)

props = doc.core_properties
props.title = "BookReader — Фирменный стиль для веб-ресурсов (ПЗ №21)"
props.subject = "Обоснование дизайнерских решений и итоговый вывод"
props.author = "BookReader"
doc.save(OUT)
