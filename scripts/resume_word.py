"""Render the resume as editable Word paragraphs, lists and hyperlinks."""

import re
from pathlib import Path
from urllib.parse import quote

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.image.exceptions import UnexpectedEndOfFileError, UnrecognizedImageError
from docx.image.image import Image
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.shared import Inches, Mm, Pt, RGBColor
from lxml import etree


BLUE = RGBColor.from_string("2B579A")
GRAY = RGBColor.from_string("595959")
ICONS = Path(__file__).resolve().parents[1] / "images/word-icons"
CJK_RUN = re.compile(r"([\u2e80-\u30ff\u31c0-\u31ef\u3400-\u9fff\uf900-\ufaff\uff00-\uffef\U00020000-\U000323af]+)")


def set_style(style, size, *, cjk="宋体", color=None, before=0, after=0, line=14, keep_next=False):
    style.font.name = "Times New Roman"
    style.font.size = Pt(size)
    style.font.color.rgb = color or RGBColor(0, 0, 0)
    style.font.bold = False
    style.font.italic = False
    fonts = style.element.get_or_add_rPr().rFonts
    for attribute in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
        fonts.attrib.pop(qn(f"w:{attribute}"), None)
    fonts.set(qn("w:eastAsia"), cjk)

    paragraph = style.paragraph_format
    paragraph.space_before = Pt(before)
    paragraph.space_after = Pt(after)
    paragraph.line_spacing = Pt(line)
    paragraph.keep_with_next = keep_next
    paragraph.keep_together = True


def add_styled_text(paragraph, text, style):
    if style == "normal":
        paragraph.add_run(text)
        return

    # Like xeCJK, switch faces for CJK emphasis and use bold or italic only for Latin.
    cjk_font = "黑体" if style == "bold" else "楷体"
    for segment in filter(None, CJK_RUN.split(text)):
        run = paragraph.add_run(segment)
        if CJK_RUN.fullmatch(segment):
            fonts = run._element.get_or_add_rPr().get_or_add_rFonts()
            fonts.set(qn("w:eastAsia"), cjk_font)
        elif style == "bold":
            run.bold = True
        else:
            run.italic = True


def style_bullets(document, style):
    numbering = document.part.numbering_part.element
    num_id = style.element.pPr.numPr.numId.val
    abstract_id = numbering.num_having_numId(num_id).abstractNumId.val
    level = numbering.find(f"w:abstractNum[@w:abstractNumId='{abstract_id}']/w:lvl", namespaces=numbering.nsmap)
    level.find(qn("w:lvlText")).set(qn("w:val"), "•")
    paragraph = level.find(qn("w:pPr"))
    # The LaTeX list starts the text at 1.25 pc (15 pt) from the left margin.
    paragraph.find(qn("w:tabs")).find(qn("w:tab")).set(qn("w:pos"), "300")
    indent = paragraph.find(qn("w:ind"))
    indent.set(qn("w:left"), "300")
    indent.set(qn("w:hanging"), "160")
    old_properties = level.find(qn("w:rPr"))
    if old_properties is not None:
        level.remove(old_properties)
    properties = OxmlElement("w:rPr")
    fonts = OxmlElement("w:rFonts")
    fonts.set(qn("w:ascii"), "Times New Roman")
    fonts.set(qn("w:hAnsi"), "Times New Roman")
    properties.append(fonts)
    color = OxmlElement("w:color")
    color.set(qn("w:val"), str(BLUE))
    properties.append(color)
    level.append(properties)


def configure_document(document):
    page = document.sections[0]
    page.page_width, page.page_height = Mm(210), Mm(297)
    page.top_margin, page.bottom_margin = Inches(0.62), Inches(0.55)
    page.left_margin = page.right_margin = Inches(0.8)
    width = page.page_width - page.left_margin - page.right_margin

    styles = document.styles
    set_style(styles["Normal"], 10)
    title = styles["Title"]
    set_style(title, 23, cjk="黑体", color=BLUE, line=29, after=4, keep_next=True)
    title_properties = title.element.get_or_add_pPr()
    title_border = title_properties.find(qn("w:pBdr"))
    if title_border is not None:
        title_properties.remove(title_border)
    heading = styles["Heading 1"]
    set_style(heading, 13, cjk="黑体", color=BLUE, before=8, after=5, line=15.5, keep_next=True)
    heading.paragraph_format.page_break_before = False
    border = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    for key, value in {"val": "single", "sz": "3", "space": "1", "color": "2B579A"}.items():
        bottom.set(qn(f"w:{key}"), value)
    border.append(bottom)
    heading.element.get_or_add_pPr().insert_element_before(
        border, "w:shd", "w:tabs", "w:spacing", "w:ind", "w:outlineLvl",
    )

    for name in ("Resume Contact", "Resume Role", "Resume Entry", "Resume Dated Line"):
        styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH).base_style = styles["Normal"]
    set_style(styles["Resume Contact"], 10, color=GRAY, line=13)
    set_style(styles["Resume Role"], 10, color=GRAY, after=1, keep_next=True)
    set_style(styles["Resume Entry"], 11.5, before=7, after=3, line=14, keep_next=True)
    set_style(styles["Resume Dated Line"], 10)
    for name in ("Resume Entry", "Resume Dated Line"):
        styles[name].paragraph_format.tab_stops.add_tab_stop(width, WD_TAB_ALIGNMENT.RIGHT)

    bullet = styles["List Bullet"]
    set_style(bullet, 10, after=1)
    style_bullets(document, bullet)
    return width


def add_link(paragraph, label, target):
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), paragraph.part.relate_to(target, RT.HYPERLINK, is_external=True))
    run = paragraph.add_run(label)
    run.font.color.rgb = GRAY
    hyperlink.append(run._element)
    paragraph._p.append(hyperlink)


def add_icon(paragraph, name, size):
    run = paragraph.add_run()
    position = OxmlElement("w:position")
    position.set(qn("w:val"), "-2")
    run._element.get_or_add_rPr().append(position)
    icon = run.add_picture(str(ICONS / f"{name}.png"), width=Pt(size))

    # Screen readers can use the adjacent heading or contact text.
    extensions = OxmlElement("a:extLst")
    extension = OxmlElement("a:ext")
    extension.set("uri", "{C183D7F6-B498-43B3-948B-1728B52AA6E4}")
    namespace = "http://schemas.microsoft.com/office/drawing/2017/decorative"
    decorative = etree.SubElement(extension, f"{{{namespace}}}decorative", nsmap={"adec": namespace})
    decorative.set("val", "1")
    extensions.append(extension)
    icon._inline.docPr.append(extensions)


def write_identity(document, resume, width):
    if resume.photo is None:
        identity = document
        name = document.add_paragraph(style="Title")
    else:
        table = document.add_table(rows=1, cols=2)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False
        sizes = (width - Mm(25.5), Mm(25.5))
        table_properties = table._tbl.tblPr
        margins = OxmlElement("w:tblCellMar")
        for edge in ("top", "left", "bottom", "right"):
            margin = OxmlElement(f"w:{edge}")
            margin.set(qn("w:w"), "0")
            margin.set(qn("w:type"), "dxa")
            margins.append(margin)
        table_properties.insert_element_before(margins, "w:tblLook")
        for column, cell, size in zip(table.columns, table.rows[0].cells, sizes):
            column.width = cell.width = size
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

        identity, photo_cell = table.rows[0].cells
        name = identity.paragraphs[0]
        name.style = "Title"
        photo = photo_cell.paragraphs[0]
        photo.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        photo.paragraph_format.line_spacing = 1.0
        try:
            image = Image.from_file(str(resume.photo))
        except (UnexpectedEndOfFileError, UnrecognizedImageError) as error:
            raise ValueError("Word 无法读取证件照，请检查图片文件。") from error
        scale = min(Mm(22.5) / image.width, Mm(30) / image.height)
        shape = photo.add_run().add_picture(str(resume.photo), int(image.width * scale), int(image.height * scale))
        shape._inline.docPr.set("descr", "证件照")

    add_styled_text(name, resume.name, "bold")
    contact = resume.contact
    github = f"github.com/{contact['github']}" if contact["github"] else ""
    fields = [
        ("faPhone", contact["phone"], ""),
        ("faEnvelope", contact["email"], f"mailto:{contact['email']}"),
        ("faLocationDot", contact["city"], ""),
        ("faGithub", github, f"https://{github}"),
        ("faGlobe", contact["website_label"] if contact["website"] else "", contact["website"]),
    ]
    visible = [(icon, label, target) for icon, label, target in fields if label]
    if visible:
        paragraph = identity.add_paragraph(style="Resume Contact")
        for index, (icon, label, target) in enumerate(visible):
            if index:
                paragraph.add_run("\u2002\u2002")
            add_icon(paragraph, icon, 9.5)
            paragraph.add_run("\u00a0")
            if target:
                add_link(paragraph, label, quote(target, safe=":/?#[]@!$&'()*+,;=%"))
            else:
                paragraph.add_run(label)


def write_entry(document, entry):
    if entry.title or entry.date:
        style = "Resume Entry" if entry.has_details else "Resume Dated Line"
        paragraph = document.add_paragraph(style=style)
        for part in entry.title:
            add_styled_text(paragraph, part.text, part.style)
        if entry.date:
            date = paragraph.add_run("\t" + entry.date)
            date.font.size = Pt(9)
            date.font.color.rgb = GRAY
        if not entry.has_details:
            paragraph.paragraph_format.keep_with_next = False
    if entry.tools or entry.role:
        paragraph = document.add_paragraph(style="Resume Role")
        if entry.tools:
            add_styled_text(paragraph, entry.tools, "italic")
        if entry.tools and entry.role:
            paragraph.add_run("\u2002\u2002")
        if entry.role:
            paragraph.add_run(entry.role)
        paragraph.paragraph_format.keep_with_next = bool(entry.lines or entry.bullets)
    for line in entry.lines:
        document.add_paragraph(line)
    for bullet in entry.bullets:
        paragraph = document.add_paragraph(style="List Bullet")
        if bullet.label:
            add_styled_text(paragraph, bullet.label, "bold")
        if bullet.label and bullet.text:
            paragraph.add_run("\u2002\u2002")
        if bullet.text:
            paragraph.add_run(bullet.text)


def write_docx(resume, output):
    document = Document()
    width = configure_document(document)
    document.core_properties.author = resume.name
    document.core_properties.title = f"{resume.name}的个人简历"
    document.core_properties.comments = "图标来自 Font Awesome 6 Free（https://fontawesome.com/license/free）。"
    write_identity(document, resume, width)
    for section in resume.sections:
        heading = document.add_paragraph(style="Heading 1")
        add_icon(heading, section.icon, 13)
        add_styled_text(heading, "\u2002" + section.title, "bold")
        for entry in section.entries:
            write_entry(document, entry)
    document.save(output)
