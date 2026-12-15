"""Dựng báo cáo cuối kì đồ án chuyên ngành → BaoCaoCuoiKi.docx + BaoCaoCuoiKi.pdf.

Chạy:  python3 hinh_giua_ki.py && python3 hinh_cuoi_ki.py && python3 bao_cao_cuoi_ki.py
Nội dung ở noi_dung_cuoi_ki/ (mỗi chương một file). Định dạng chung (font, bảng, trang) dùng lại của
bao_cao_giua_ki.py. Cần Word trên Windows (WSL gọi qua PowerShell) để cập nhật mục lục, danh mục bảng/hình
và xuất PDF. Thêm --no-word để chỉ dựng .docx.
"""
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

import noi_dung_cuoi_ki as nd
from bao_cao_giua_ki import (CAPTION_PT, FONT, HEADER_FILL, KEEP_TOGETHER_ROWS, add_bullets, add_field,
                             add_info_line, add_page_numbers, add_paragraph, centered, column_widths, fill_cell,
                             row_flag, set_run_font, setup_page, setup_styles, shade)
from phieu_theo_doi import CHUYEN_NGANH, GVHD, NGANH, TEN_DE_TAI, THANH_VIEN, win

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
FIG_DIRS = (HERE / "hinh_cuoi_ki", HERE / "hinh_giua_ki")
OUT_DOCX = HERE / "BaoCaoCuoiKi.docx"
OUT_PDF = HERE / "BaoCaoCuoiKi.pdf"

TABLE_CAPTION_STYLE = "Chu thich bang"
FIGURE_CAPTION_STYLE = "Chu thich hinh"
UNNUMBERED_H1 = {"MỞ ĐẦU", "KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN"}
APPENDIX_H1 = "PHỤ LỤC"


def add_caption_styles(doc):
    for name in (TABLE_CAPTION_STYLE, FIGURE_CAPTION_STYLE):
        st = doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        st.base_style = doc.styles["Normal"]
        st.font.name = FONT
        st.font.size = Pt(CAPTION_PT)
        st.font.italic = True
        st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        st.paragraph_format.space_before = Pt(6)
        st.paragraph_format.space_after = Pt(6)


# ---------- phần đầu ----------

def add_cover(doc):
    centered(doc, "BỘ GIÁO DỤC VÀ ĐÀO TẠO", 13, bold=True)
    centered(doc, "TRƯỜNG ĐẠI HỌC CÔNG NGHỆ TP. HỒ CHÍ MINH", 13, bold=True)
    centered(doc, "KHOA CÔNG NGHỆ THÔNG TIN", 13, bold=True, space_after=18)
    logo = doc.add_paragraph()
    logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    logo.add_run().add_picture(str(HERE / "hinh_giua_ki" / "logo_hutech.png"), width=Cm(8))
    for _ in range(2):
        doc.add_paragraph()
    centered(doc, "BÁO CÁO CUỐI KÌ", 18, bold=True)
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


def front_title(doc, text):
    # Ngắt trang gắn vào chính tiêu đề: tránh trang trắng khi phần trước vừa đầy trang.
    centered(doc, text, 14, bold=True, space_after=12)
    doc.paragraphs[-1].paragraph_format.page_break_before = True


def add_front_matter(doc):
    front_title(doc, "LỜI CẢM ƠN")
    for text in nd.LOI_CAM_ON:
        add_paragraph(doc, text)
    front_title(doc, "NHẬN XÉT CỦA GIẢNG VIÊN HƯỚNG DẪN")
    for _ in range(24):
        p = doc.add_paragraph("." * 118)
        p.paragraph_format.space_after = Pt(6)
    front_title(doc, "MỤC LỤC")
    add_field(doc.add_paragraph(), 'TOC \\o "1-2" \\h \\z \\u')
    front_title(doc, "DANH MỤC TỪ VIẾT TẮT")
    add_table(doc, None, ["Từ viết tắt", "Nghĩa"], nd.TU_VIET_TAT, None)
    front_title(doc, "DANH MỤC BẢNG")
    add_field(doc.add_paragraph(), f'TOC \\h \\z \\t "{TABLE_CAPTION_STYLE},1"')
    # Danh mục hình nối ngay sau danh mục bảng (không ngắt trang) để không sinh trang trắng.
    centered(doc, "DANH MỤC HÌNH", 14, bold=True, space_after=12)
    doc.paragraphs[-1].paragraph_format.space_before = Pt(18)
    add_field(doc.add_paragraph(), f'TOC \\h \\z \\t "{FIGURE_CAPTION_STYLE},1"')


# ---------- các khối nội dung ----------

class Counter:
    def __init__(self):
        self.label = "0"
        self.chapter = 0
        self.section = 0
        self.table = 0
        self.figure = 0


def add_heading1(doc, text, ctr):
    ctr.section = ctr.table = ctr.figure = 0
    if text == APPENDIX_H1:
        ctr.label = "PL"
        title = text
    elif text in UNNUMBERED_H1:
        ctr.label = "0"
        title = text
    else:
        ctr.chapter += 1
        ctr.label = str(ctr.chapter)
        title = f"CHƯƠNG {ctr.chapter}. {text}"
    h = doc.add_heading(title, level=1)
    h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    h.paragraph_format.page_break_before = True  # gắn vào tiêu đề: không sinh trang trắng


def add_heading2(doc, text, ctr):
    if ctr.label in ("0", "PL"):
        doc.add_heading(text, level=2)
        return
    ctr.section += 1
    doc.add_heading(f"{ctr.chapter}.{ctr.section}. {text}", level=2)


def add_heading3(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_before = Pt(6)
    set_run_font(p.add_run(text), bold=True, italic=True)


def add_caption(doc, text, style, keep_with_next):
    p = doc.add_paragraph(style=style)
    p.paragraph_format.keep_with_next = keep_with_next
    set_run_font(p.add_run(text), size=CAPTION_PT, italic=True)


def number(ctr, kind):
    if kind == "table":
        ctr.table += 1
        return f"{ctr.label}.{ctr.table}"
    ctr.figure += 1
    return f"{ctr.label}.{ctr.figure}"


def add_table(doc, caption, header, rows, ctr):
    if caption:
        add_caption(doc, f"Bảng {number(ctr, 'table')}. {caption}", TABLE_CAPTION_STYLE, keep_with_next=True)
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


def find_figure(name):
    if "/" in name:
        return REPO / name
    for folder in FIG_DIRS:
        if (folder / name).exists():
            return folder / name
    return FIG_DIRS[0] / name


def add_figure(doc, name, caption, width_cm, ctr):
    path = find_figure(name)
    if not path.exists():
        sys.exit(f"Thiếu hình {path}")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(path), width=Cm(width_cm))
    add_caption(doc, f"Hình {number(ctr, 'figure')}. {caption}", FIGURE_CAPTION_STYLE, keep_with_next=False)


def add_equation(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(6)
    set_run_font(p.add_run(text), italic=True)


def add_code(doc, text):
    for line in text.strip("\n").split("\n"):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(1)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        run = p.add_run(line)
        run.font.name = "Consolas"
        run.font.size = Pt(9.5)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def add_block(doc, block, ctr):
    kind = block[0]
    if kind == "h1":
        add_heading1(doc, block[1], ctr)
    elif kind == "h2":
        add_heading2(doc, block[1], ctr)
    elif kind == "h3":
        add_heading3(doc, block[1])
    elif kind == "p":
        add_paragraph(doc, block[1])
    elif kind == "note":
        add_paragraph(doc, block[1], italic=True)
    elif kind == "bullets":
        add_bullets(doc, block[1])
    elif kind == "eq":
        add_equation(doc, block[1])
    elif kind == "code":
        add_code(doc, block[1])
    elif kind == "table":
        add_table(doc, block[1], block[2], block[3], ctr)
    elif kind == "fig":
        add_figure(doc, block[1], block[2], block[3], ctr)
    else:
        sys.exit(f"Khối không hỗ trợ: {kind}")


def add_references(doc):
    h = doc.add_heading("TÀI LIỆU THAM KHẢO", level=1)
    h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    h.paragraph_format.page_break_before = True
    for i, ref in enumerate(nd.TAI_LIEU, 1):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.left_indent = Cm(1)
        p.paragraph_format.first_line_indent = Cm(-1)
        set_run_font(p.add_run(f"[{i}]\t{ref}"), size=12)


# ---------- dựng và xuất ----------

def build() -> None:
    doc = Document()
    setup_styles(doc)
    add_caption_styles(doc)
    section = doc.sections[0]
    setup_page(section)
    add_page_numbers(section)
    add_cover(doc)
    add_front_matter(doc)
    ctr = Counter()
    for chapter in nd.CHUONG:
        for block in chapter:
            add_block(doc, block, ctr)
    add_references(doc)
    for block in nd.PHU_LUC:
        add_block(doc, block, ctr)
    doc.save(OUT_DOCX)


def word_finish() -> None:
    """Cập nhật mục lục, danh mục bảng/hình rồi lưu .docx và xuất .pdf bằng Word."""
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
    if "--no-word" in sys.argv:
        print(f"Đã tạo {OUT_DOCX.name} (bỏ qua Word)")
        return
    word_finish()
    print(f"Đã tạo {OUT_DOCX.name}, {OUT_PDF.name}")


if __name__ == "__main__":
    main()
