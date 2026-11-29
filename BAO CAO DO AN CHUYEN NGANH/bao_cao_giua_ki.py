"""Dựng báo cáo giữa kì đồ án chuyên ngành → BaoCaoGiuaKi.docx + BaoCaoGiuaKi.pdf.

Chạy:  python3 hinh_giua_ki.py && python3 bao_cao_giua_ki.py
Nội dung ở noi_dung_giua_ki.py. Cần Word trên Windows (WSL gọi qua PowerShell) để cập nhật mục lục
và xuất PDF, giống phieu_theo_doi.py.
"""
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

import noi_dung_giua_ki as nd
from phieu_theo_doi import CHUYEN_NGANH, GVHD, NGANH, TEN_DE_TAI, THANH_VIEN, win

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
FIG_DIR = HERE / "hinh_giua_ki"
OUT_DOCX = HERE / "BaoCaoGiuaKi.docx"
OUT_PDF = HERE / "BaoCaoGiuaKi.pdf"

FONT = "Times New Roman"
BODY_PT = 13
TABLE_PT = 11
CAPTION_PT = 12
LINE_SPACING = 1.3
HEADER_FILL = "D9E2F3"
BLACK = RGBColor(0, 0, 0)
UNNUMBERED_H1 = {"KẾT LUẬN GIỮA KÌ"}
TABLE_WIDTH_CM = 16
MIN_COL_CM = 1.4
CM_PER_CHAR = 0.2  # bề rộng trung bình một ký tự Times 11pt
CELL_PAD_CM = 0.35
KEEP_TOGETHER_ROWS = 9


# ---------- định dạng chung ----------

def set_run_font(run, size=BODY_PT, bold=None, italic=None):
    run.font.name = FONT
    run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), FONT)
    run.font.size = Pt(size)
    run.font.color.rgb = BLACK
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic


def setup_styles(doc):
    normal = doc.styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(BODY_PT)
    normal.element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), FONT)
    normal.paragraph_format.line_spacing = LINE_SPACING
    normal.paragraph_format.space_after = Pt(4)
    for name, size in (("Heading 1", 14), ("Heading 2", 13)):
        st = doc.styles[name]
        st.font.name = FONT
        st.font.size = Pt(size)
        st.font.bold = True
        st.font.italic = False
        st.font.color.rgb = BLACK
        fonts = st.element.get_or_add_rPr().get_or_add_rFonts()
        for attr in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
            fonts.attrib.pop(qn(f"w:{attr}"), None)
        for attr in ("ascii", "hAnsi", "eastAsia", "cs"):
            fonts.set(qn(f"w:{attr}"), FONT)
        st.paragraph_format.space_before = Pt(12 if name == "Heading 1" else 8)
        st.paragraph_format.space_after = Pt(6)
        st.paragraph_format.keep_with_next = True


def setup_page(section):
    section.page_height, section.page_width = Cm(29.7), Cm(21.0)
    section.top_margin = section.bottom_margin = Cm(2)
    section.left_margin, section.right_margin = Cm(3), Cm(2)


def add_field(paragraph, instr):
    run = paragraph.add_run()
    for tag, text in (("begin", None), (None, instr), ("separate", None), ("end", None)):
        if tag:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), tag)
        else:
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = text
        run._r.append(el)
    set_run_font(run, size=12)


def shade(cell, fill):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    cell._tc.get_or_add_tcPr().append(shd)


def row_flag(row, tag):
    el = OxmlElement(f"w:{tag}")
    el.set(qn("w:val"), "true")
    row._tr.get_or_add_trPr().append(el)


def column_widths(header, rows):
    """Chia bề rộng bảng theo độ dài chữ trung bình mỗi cột (cột ngắn như 'RQ' không chiếm 1/3 bảng)."""
    weights = []
    for i, head in enumerate(header):
        cells = [r[i] for r in rows]
        mean_len = sum(len(c) for c in cells) / len(cells)
        weights.append(max(len(head) * 0.9, mean_len, 4) ** 0.75)
    total = sum(weights)
    widths = []
    for i, w in enumerate(weights):
        longest_word = max(len(word) for text in [header[i], *(r[i] for r in rows)] for word in text.split())
        floor = max(MIN_COL_CM, longest_word * CM_PER_CHAR + CELL_PAD_CM)
        widths.append(Cm(max(TABLE_WIDTH_CM * w / total, floor)))
    return widths


def centered(doc, text, size=BODY_PT, bold=False, italic=False, space_after=0):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(space_after)
    set_run_font(p.add_run(text), size=size, bold=bold, italic=italic)
    return p


# ---------- trang bìa, mục lục ----------

def add_info_line(doc, label, value):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1.5)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.tab_stops.add_tab_stop(Cm(6.5))
    if label:
        set_run_font(p.add_run(f"{label}:"), bold=True)
    set_run_font(p.add_run(f"\t{value}"))


def add_cover(doc):
    centered(doc, "BỘ GIÁO DỤC VÀ ĐÀO TẠO", 13, bold=True)
    centered(doc, "TRƯỜNG ĐẠI HỌC CÔNG NGHỆ TP. HỒ CHÍ MINH", 13, bold=True)
    centered(doc, "KHOA CÔNG NGHỆ THÔNG TIN", 13, bold=True, space_after=18)
    logo = doc.add_paragraph()
    logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    logo.add_run().add_picture(str(FIG_DIR / "logo_hutech.png"), width=Cm(8))
    for _ in range(2):
        doc.add_paragraph()
    centered(doc, "BÁO CÁO GIỮA KÌ", 18, bold=True)
    centered(doc, "ĐỒ ÁN CHUYÊN NGÀNH", 16, bold=True, space_after=18)
    centered(doc, TEN_DE_TAI.upper(), 15, bold=True, space_after=24)
    for label, value in (("Ngành", NGANH.capitalize()), ("Chuyên ngành", CHUYEN_NGANH.capitalize()),
                         ("Giảng viên hướng dẫn", GVHD)):
        add_info_line(doc, label, value)
    add_info_line(doc, "Sinh viên thực hiện", "")
    for name, mssv, lop in THANH_VIEN:
        add_info_line(doc, "", f"{name} – {mssv} – {lop}")
    for _ in range(3):
        doc.add_paragraph()
    centered(doc, f"TP. Hồ Chí Minh, ngày {nd.NGAY_BAO_CAO}", 13, italic=True)


def add_toc(doc):
    centered(doc, "MỤC LỤC", 14, bold=True, space_after=12)
    add_field(doc.add_paragraph(), 'TOC \\o "1-2" \\h \\z \\u')


# ---------- các khối nội dung ----------

class Counter:
    def __init__(self):
        self.chapter = 0
        self.section = 0
        self.table = 0
        self.figure = 0

    def next_chapter(self):
        self.chapter += 1
        self.section = self.table = self.figure = 0


def add_heading1(doc, text, ctr):
    doc.add_page_break()
    if text in UNNUMBERED_H1:
        title = text
    else:
        ctr.next_chapter()
        title = f"CHƯƠNG {ctr.chapter}. {text}"
    doc.add_heading(title, level=1).alignment = WD_ALIGN_PARAGRAPH.CENTER


def add_heading2(doc, text, ctr):
    ctr.section += 1
    doc.add_heading(f"{ctr.chapter}.{ctr.section}. {text}", level=2)


def add_paragraph(doc, text, italic=False):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = Cm(1)
    set_run_font(p.add_run(text), italic=italic)


def add_bullets(doc, items):
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(2)
        set_run_font(p.add_run(item))


def add_caption(doc, text, keep_with_next):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = keep_with_next
    set_run_font(p.add_run(text), size=CAPTION_PT, italic=True)


def fill_cell(cell, text, bold=False, center=False):
    p = cell.paragraphs[0]
    p.paragraph_format.line_spacing = 1.1
    p.paragraph_format.space_after = Pt(1)
    if center:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_run_font(p.add_run(text), size=TABLE_PT, bold=bold)


def add_table(doc, caption, header, rows, ctr):
    ctr.table += 1
    add_caption(doc, f"Bảng {ctr.chapter}.{ctr.table}. {caption}", keep_with_next=True)
    table = doc.add_table(rows=1, cols=len(header))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    for cell, text in zip(table.rows[0].cells, header):
        shade(cell, HEADER_FILL)
        fill_cell(cell, text, bold=True, center=True)
    row_flag(table.rows[0], "tblHeader")
    for row in rows:
        new_row = table.add_row()
        row_flag(new_row, "cantSplit")
        for cell, text in zip(new_row.cells, row):
            fill_cell(cell, text)
    widths = column_widths(header, rows)
    for grid_col, width in zip(table._tbl.tblGrid.findall(qn("w:gridCol")), widths):
        grid_col.set(qn("w:w"), str(int(width.twips)))
    for col, width in zip(table.columns, widths):
        for cell in col.cells:
            cell.width = width
    if len(rows) <= KEEP_TOGETHER_ROWS:
        for row in table.rows[:-1]:
            for cell in row.cells:
                for para in cell.paragraphs:
                    para.paragraph_format.keep_with_next = True
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def add_figure(doc, name, caption, width_cm, ctr):
    path = REPO / name if "/" in name else FIG_DIR / name
    if not path.exists():
        sys.exit(f"Thiếu hình {path}")
    ctr.figure += 1
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(path), width=Cm(width_cm))
    add_caption(doc, f"Hình {ctr.chapter}.{ctr.figure}. {caption}", keep_with_next=False)


def add_block(doc, block, ctr):
    kind = block[0]
    if kind == "h1":
        add_heading1(doc, block[1], ctr)
    elif kind == "h2":
        add_heading2(doc, block[1], ctr)
    elif kind == "p":
        add_paragraph(doc, block[1])
    elif kind == "note":
        add_paragraph(doc, block[1], italic=True)
    elif kind == "bullets":
        add_bullets(doc, block[1])
    elif kind == "table":
        add_table(doc, block[1], block[2], block[3], ctr)
    elif kind == "fig":
        add_figure(doc, block[1], block[2], block[3], ctr)
    else:
        sys.exit(f"Khối không hỗ trợ: {kind}")


def add_references(doc):
    doc.add_page_break()
    doc.add_heading("TÀI LIỆU THAM KHẢO", level=1).alignment = WD_ALIGN_PARAGRAPH.CENTER
    for i, ref in enumerate(nd.TAI_LIEU, 1):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.left_indent = Cm(1)
        p.paragraph_format.first_line_indent = Cm(-1)
        set_run_font(p.add_run(f"[{i}]\t{ref}"), size=12)


def add_page_numbers(section):
    section.different_first_page_header_footer = True
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_field(p, "PAGE")


# ---------- dựng và xuất ----------

def build() -> None:
    doc = Document()
    setup_styles(doc)
    section = doc.sections[0]
    setup_page(section)
    add_page_numbers(section)
    add_cover(doc)
    doc.add_page_break()
    add_toc(doc)
    ctr = Counter()
    for chapter in nd.CHUONG:
        for block in chapter:
            add_block(doc, block, ctr)
    add_references(doc)
    doc.save(OUT_DOCX)


def word_finish() -> None:
    """Cập nhật mục lục rồi lưu .docx và xuất .pdf bằng Word."""
    script = (
        "$w = New-Object -ComObject Word.Application; $w.Visible = $false; "
        f"$d = $w.Documents.Open('{win(OUT_DOCX)}'); "
        "foreach ($t in $d.TablesOfContents) { $t.Update() }; "
        "$d.Save(); "
        f"$d.SaveAs2('{win(OUT_PDF)}', 17); "
        "$d.Close(); try { $w.Quit() } catch {}"
    )
    subprocess.run(["powershell.exe", "-NoProfile", "-Command", script], check=False)
    if not OUT_PDF.exists():
        sys.exit(f"Word không tạo được {OUT_PDF}")


def main() -> None:
    if OUT_PDF.exists():
        OUT_PDF.unlink()
    build()
    word_finish()
    print(f"Đã tạo {OUT_DOCX.name}, {OUT_PDF.name}")


if __name__ == "__main__":
    main()
