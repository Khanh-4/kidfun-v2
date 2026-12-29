"""Dựng slide thuyết trình (12 slide + 2 slide dự phòng) và file lời nói, hỏi đáp.

Chạy:  python3 slide_thuyet_trinh.py   (cần: pip install python-pptx python-docx)
Ra:    SlideThuyetTrinh.pptx, LoiNoiVaHoiDap.docx (GHI ĐÈ: bản .pptx hiện có đã gộp phần nhóm sửa tay, đừng chạy lại)
Số liệu chép từ BaoCaoCuoiKi.pdf (chương 3, 5, 6). Biểu đồ vẽ bằng hình khối để PowerPoint và
Google Slides hiện giống nhau; đổi số liệu thì sửa trong script.
"""
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn as wqn
from docx.shared import Pt as DPt
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
from pptx.util import Inches, Pt

from slide_noi_dung import DU_PHONG, HOI_DAP, LOI_NOI

HERE = Path(__file__).resolve().parent
OUT = HERE / "SlideThuyetTrinh.pptx"
OUT_DOC = HERE / "LoiNoiVaHoiDap.docx"
LOGO = HERE / "hinh_giua_ki" / "logo_hutech.png"

FONT = "Arial"
INK, MUTED, LINE = "1F2937", "5B6675", "D5DAE1"
BLUE, ORANGE, GRAY = "2563EB", "C2570C", "A3ADBA"
BLUE_BG, ORANGE_BG, GRAY_BG = "E8F0FE", "FDF0E4", "F3F5F8"
LEFT, WIDTH = 0.7, 11.93  # inch
SOURCE_Y = 6.88


def rgb(h):
    return RGBColor.from_string(h)


def fill_frame(tf, paras, size, color=INK, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, gap=6, pad=0.0):
    """paras: chuỗi, hoặc danh sách đoạn; mỗi đoạn là chuỗi hoặc danh sách (chữ, {size, color, bold})."""
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(pad)
    tf.margin_top = tf.margin_bottom = Inches(pad / 2)
    for i, para in enumerate([paras] if isinstance(paras, str) else paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_before = Pt(gap if i else 0)
        for run_text, opt in ([(para, {})] if isinstance(para, str) else para):
            r = p.add_run()
            r.text = run_text
            r.font.name = FONT
            r.font.size = Pt(opt.get("size", size))
            r.font.bold = opt.get("bold", bold)
            r.font.color.rgb = rgb(opt.get("color", color))


def text(slide, x, y, w, h, paras, size=20, color=INK, **kw):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    fill_frame(box.text_frame, paras, size, color, **kw)
    return box


def rect(slide, x, y, w, h, fill, line=None, dash=False):
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    s.shadow.inherit = False
    s.fill.solid()
    s.fill.fore_color.rgb = rgb(fill)
    if not line:
        s.line.fill.background()
        return s
    s.line.color.rgb = rgb(line)
    s.line.width = Pt(1.25)
    if dash:
        s.line.dash_style = MSO_LINE.DASH
    return s


def arrow(slide, x1, y1, x2, y2):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = rgb(INK)
    c.line.width = Pt(1.75)
    c.line._get_or_add_ln().append(parse_xml(f'<a:tailEnd {nsdecls("a")} type="triangle" w="med" len="med"/>'))


def bar_chart(slide, x, y, w, h, rows, highlight, fmt, horizontal=True, size=16, vmax=None, name="Biểu đồ"):
    """rows: [(nhãn, giá trị)] theo thứ tự đọc; highlight: {nhãn: màu}, còn lại màu xám.

    Vẽ bằng hình khối gộp nhóm, không dùng biểu đồ PowerPoint: Google Slides để trống hoặc đảo thứ tự cột.
    """
    group = slide.shapes.add_group_shape()
    group.name = f"Biểu đồ: {name}"
    decimals = len(fmt.partition(".")[2])
    vmax = vmax or max(v for _, v in rows) * 1.15
    slot = (h if horizontal else w) / len(rows)
    thick = slot / 1.55
    label_w = max(len(label) for label, _ in rows) * size * 0.0072 + 0.15  # ước lượng bề rộng chữ Arial
    line_h = size / 72 * 1.5
    for i, (label, value) in enumerate(rows):
        color = highlight.get(label, GRAY)
        number = f"{value:.{decimals}f}".replace(".", ",")
        if horizontal:
            top, x0 = y + i * slot, x + label_w + 0.12
            length = (x + w - x0) * value / vmax
            text(group, x, top, label_w, slot, label, size, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
            rect(group, x0, top + (slot - thick) / 2, length, thick, color)
            text(group, x0 + length + 0.08, top, 0.8, slot, number, size, bold=True, anchor=MSO_ANCHOR.MIDDLE)
        else:
            left, base = x + i * slot, y + h - line_h
            height = (h - line_h) * value / vmax
            rect(group, left + (slot - thick) / 2, base - height, thick, height, color)
            text(group, left, base - height - line_h, slot, line_h, number, size, bold=True, align=PP_ALIGN.CENTER,
                 anchor=MSO_ANCHOR.MIDDLE)
            text(group, left, base, slot, line_h, label, size, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    if horizontal:
        rect(group, x + label_w + 0.11, y, 0.01, h, LINE)
    else:
        rect(group, x, y + h - line_h, w, 0.01, LINE)


def table(slide, x, y, widths, rows, row_h, size=18, header=True, first_bold=True, colors=None):
    colors = colors or {}
    shape = slide.shapes.add_table(len(rows), len(widths), Inches(x), Inches(y), Inches(sum(widths)),
                                   Inches(row_h * len(rows)))
    tbl = shape.table
    pr = tbl._tbl.tblPr
    pr.set("bandRow", "0")
    pr.set("firstRow", "1" if header else "0")
    pr.find(qn("a:tableStyleId")).text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"  # không kiểu, không lưới
    for j, w in enumerate(widths):
        tbl.columns[j].width = Inches(w)
    for i, row in enumerate(rows):
        tbl.rows[i].height = Inches(row_h)
        head = header and i == 0
        for j, value in enumerate(row):
            cell = tbl.cell(i, j)
            fill_frame(cell.text_frame, value, 16 if head else size, MUTED if head else colors.get((i, j), INK),
                       bold=(first_bold and j == 0 and not head) or (i, j) in colors)
            cell.text_frame._txBody.bodyPr.attrib.clear()  # ô bảng canh theo tcPr, không theo bodyPr
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left, cell.margin_right = Inches(0 if j == 0 else 0.15), Inches(0.1)
            # Khai báo đủ bốn cạnh: cạnh bỏ trống sẽ thành viền đen khi file đi qua Google Slides.
            above = None if i == 0 else MUTED if header and i == 1 else LINE
            for side, color in (("L", None), ("R", None), ("T", above), ("B", MUTED if head else LINE)):
                line = f'<a:solidFill><a:srgbClr val="{color}"/></a:solidFill>' if color else "<a:noFill/>"
                cell._tc.get_or_add_tcPr().append(parse_xml(
                    f'<a:ln{side} {nsdecls("a")} w="{12700 if color == MUTED else 9525}">{line}</a:ln{side}>'))


# ---------- khung chung ----------

def new_deck():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    layout = prs.slide_layouts[5]  # Title Only
    for holder in (prs.slide_master, layout):
        for ph in list(holder.placeholders):
            if "TITLE" in str(ph.placeholder_format.type):
                ph.left, ph.top, ph.width, ph.height = (Inches(v) for v in (LEFT, 0.45, WIDTH, 1.1))
            elif holder is layout:
                ph._element.getparent().remove(ph._element)
    theme = prs.slide_master.part.part_related_by(RT.THEME)
    theme._blob = theme.blob.replace(b'typeface="Calibri"', b'typeface="Arial"')
    prs.core_properties.title = "Ứng dụng học máy dự đoán và phát hiện bất thường, tích hợp vào KidFun"
    prs.core_properties.author = "Cao Duy Quốc Khánh, Đinh Bùi Tuấn Anh"
    return prs


def new_slide(prs, title, source=None, number=True):
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    fill_frame(slide.shapes.title.text_frame, title, 30, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    if source:
        text(slide, LEFT, SOURCE_Y, 11, 0.35, source, 12, MUTED)
    if number:
        text(slide, 12.03, SOURCE_Y, 0.6, 0.35, str(len(prs.slides)), 12, MUTED, align=PP_ALIGN.RIGHT)
    return slide


# ---------- từng slide ----------

def s_cover(prs):
    s = new_slide(prs, "Ứng dụng học máy dự đoán và phát hiện bất thường trong hành vi sử dụng thiết bị di động "
                       "của trẻ em, tích hợp vào hệ thống giám sát KidFun", number=False)
    t = s.shapes.title
    t.left, t.top, t.width, t.height = (Inches(v) for v in (LEFT, 2.1, 11.6, 2.1))
    logo = s.shapes.add_picture(str(LOGO), Inches(LEFT), Inches(0.6), width=Inches(2.9))
    logo._element.nvPicPr.cNvPr.set("descr", "Logo HUTECH")
    text(s, LEFT, 1.7, 11, 0.4, "Báo cáo đồ án chuyên ngành", 18, BLUE, bold=True)
    text(s, LEFT, 4.75, 6.5, 1.6, [[("Sinh viên thực hiện", {"color": MUTED, "size": 16})],
                                   "Cao Duy Quốc Khánh – 2380601019", "Đinh Bùi Tuấn Anh – 2380600035"], 20)
    text(s, 7.6, 4.75, 5, 1.6, [[("Giảng viên hướng dẫn", {"color": MUTED, "size": 16})], "Th.S Dương Thành Phết",
                                [("Công nghệ phần mềm, lớp 23DTHC1", {"size": 16})]], 20)


def s_problem(prs):
    s = new_slide(prs, "Trước đồ án, KidFun chỉ phản ứng khi sự việc đã xảy ra")
    table(s, LEFT, 1.75, [6.3, 5.63], [
        ("Tình huống", "Phụ huynh biết khi nào"),
        ("Bé dùng máy lúc 1–2 giờ sáng, chưa hết giới hạn nên máy không khoá", "Khi mở báo cáo, có khi vài ngày sau"),
        ("Thứ Bảy bé hết giờ và liên tục xin thêm", "Khi yêu cầu đã gửi đến"),
        ("Thói quen đổi dần: từ xem video sang chơi game mỗi tối", "Báo cáo theo ngày không cho thấy rõ"),
    ], 0.86, size=20, first_bold=False, colors={(1, 1): ORANGE, (2, 1): ORANGE, (3, 1): ORANGE})
    text(s, LEFT, 5.65, WIDTH, 0.8, [[("Muốn báo sớm, hệ thống phải biết ", {}),
                                      ("mức bình thường của chính bé đó", {"bold": True, "color": BLUE}), (".", {})]], 24)


def s_modules(prs):
    s = new_slide(prs, "Bốn module để dự báo và cảnh báo sớm")
    table(s, LEFT, 1.7, [2.7, 6.23, 3.0], [
        ("Module", "Trả lời câu hỏi của phụ huynh", "Phương pháp được chọn"),
        ("M1  Dự đoán", "Ngày mai bé dùng bao lâu, có hết giờ không?", "XGBoost"),
        ("M2  Bất thường", "Bé có đang dùng máy khác thói quen không?", "Luật, DBSCAN"),
        ("M3  Thói quen", "Bé hay dùng máy vào giờ nào, thứ mấy?", "Heatmap, K-Means"),
        ("M4  Gợi ý", "Nên chỉnh giới hạn thế nào?", "Hệ luật, nguồn WHO"),
    ], 0.8, size=20, colors={(1, 0): BLUE, (2, 0): BLUE})
    text(s, LEFT, 6.0, WIDTH, 0.6, [[("M1 và M2 là trọng tâm.", {"bold": True, "color": BLUE}),
                                     (" Hệ thống chỉ gợi ý, phụ huynh là người quyết định.", {})]], 22)


def node(s, x, y, w, h, fill, line, title, body):
    box = rect(s, x, y, w, h, fill, line)
    fill_frame(box.text_frame, [[(title, {"bold": True, "size": 18})]] + body, 16, align=PP_ALIGN.CENTER,
               anchor=MSO_ANCHOR.MIDDLE, gap=5, pad=0.1)


def s_architecture(prs):
    s = new_slide(prs, "Hai tầng: báo nhanh trên máy trẻ, phân tích kỹ mỗi đêm")
    node(s, LEFT, 1.8, 3.1, 1.9, BLUE_BG, BLUE, "Máy trẻ (Kotlin)", ["Tầng 1: luật nhẹ,", "chạy 30 phút một lần"])
    node(s, 5.12, 1.8, 3.1, 1.9, GRAY_BG, GRAY, "Backend (Node.js)", ["Nhận, lưu dữ liệu,", "gửi thông báo"])
    node(s, 9.53, 1.8, 3.1, 1.9, GRAY_BG, GRAY, "App phụ huynh (Flutter)", ["Cảnh báo kèm lý do,", "nút phản hồi"])
    node(s, 4.32, 4.95, 4.7, 1.55, ORANGE_BG, ORANGE, "Tác vụ ban đêm (Python)",
         ["Tầng 2: tính mức thường ngày,", "chạy M1, M2, M3, M4"])
    for ends in ((3.8, 2.3, 5.12, 2.3), (5.12, 3.2, 3.8, 3.2), (8.22, 2.3, 9.53, 2.3), (9.53, 3.2, 8.22, 3.2),
                 (6.1, 3.7, 6.1, 4.95), (7.25, 4.95, 7.25, 3.7)):
        arrow(s, *ends)
    center = {"align": PP_ALIGN.CENTER, "gap": 0}
    text(s, 3.8, 1.72, 1.32, 0.55, ["dữ liệu,", "cảnh báo"], 14, MUTED, **center)
    text(s, 3.8, 3.27, 1.32, 0.55, ["mức", "thường ngày"], 14, MUTED, **center)
    text(s, 8.22, 1.95, 1.31, 0.3, "thông báo", 14, MUTED, **center)
    text(s, 8.22, 3.27, 1.31, 0.3, "phản hồi", 14, MUTED, **center)
    text(s, 4.55, 4.15, 1.45, 0.35, "đọc dữ liệu", 14, MUTED, align=PP_ALIGN.RIGHT)
    text(s, 7.37, 4.15, 1.6, 0.35, "ghi kết quả", 14, MUTED)
    text(s, LEFT, 5.1, 3.2, 1.3, [[("Tầng 1", {"bold": True, "color": BLUE})],
                                 "Báo sớm, không chạy mô hình nặng trên máy trẻ"], 16)
    text(s, 9.53, 5.1, 3.1, 1.3, [[("Tầng 2", {"bold": True, "color": ORANGE})],
                                 "Không cần máy chủ AI chạy liên tục"], 16)


def s_data(prs):
    s = new_slide(prs, "Thiếu dữ liệu trẻ em, nên nhóm mô phỏng 100 trẻ",
                  "Căn cứ mô phỏng: Q&Me Vietnam 2023, Common Sense Census 2019, lịch năm học Việt Nam")
    cols = [("100 trẻ", BLUE, "Mô phỏng", ["365 ngày, theo lịch học Việt Nam", "Có 5 loại bất thường cài sẵn",
                                         "Dùng để huấn luyện và đánh giá"]),
            ("374 người", INK, "3 bộ công khai", ["LSApp, StudentLife, LiveLab", "Người lớn và sinh viên",
                                                 "Dùng để so sánh lại M1"]),
            ("1 trẻ", ORANGE, "Dữ liệu thật từ KidFun", ["20 ngày có dữ liệu trong 43 ngày",
                                                       "Gia đình đồng ý dùng thử", "Dùng để xem hệ thống chạy thật"])]
    for i, (big, color, name, lines) in enumerate(cols):
        x = LEFT + i * 4.1
        text(s, x, 1.9, 3.8, 1.0, big, 48, color, bold=True)
        text(s, x, 2.95, 3.8, 0.5, name, 22, bold=True)
        text(s, x, 3.6, 3.75, 2.2, lines, 18, gap=9)
    text(s, LEFT, 5.95, WIDTH, 0.6, "Các bộ công khai không có trẻ em và không có giới hạn giờ do phụ huynh đặt.", 20)


def s_m1(prs):
    s = new_slide(prs, "M1: XGBoost giảm 37% sai số so với trung bình 7 ngày",
                  "Tập kiểm tra mô phỏng: 17.955 dự đoán, 100 trẻ. LSApp là dữ liệu công khai của người lớn.")
    text(s, LEFT, 1.65, 6.8, 0.4, "Sai số trung bình khi dự đoán ngày mai (phút, càng thấp càng tốt)", 16, MUTED)
    bar_chart(s, LEFT - 0.1, 2.0, 6.9, 4.6, [("XGBoost", 32.9), ("LSTM", 36.8), ("Prophet", 37.4),
              ("Cùng thứ tuần trước", 51.4), ("Trung bình 7 ngày", 52.3), ("Như hôm nay", 68.6)],
              {"XGBoost": BLUE}, "0.0", vmax=80, name="Sai số (phút)")
    x, w = 8.0, 4.63
    text(s, x, 1.65, w, 2.3, [[("92%", {"size": 44, "bold": True, "color": BLUE})],
                              "số lần báo “ngày mai dễ hết giờ” là đúng (báo khi xác suất từ 80%)",
                              [("Recall 0,57; AUC 0,855", {"size": 16, "color": MUTED})]], 20)
    text(s, x, 4.35, w, 2.2, [[("Không phải lúc nào cũng hơn", {"bold": True, "color": ORANGE})],
                              "LSApp chỉ có khoảng 5 ngày mỗi người: XGBoost sai 85,6 phút, trung bình 7 ngày sai 81,4",
                              "Vì vậy cần ít nhất 7 ngày dữ liệu"], 20)


def s_m2(prs):
    s = new_slide(prs, "M2: z-score tốt nhất theo giờ, DBSCAN theo ngày",
                  "Mô phỏng: 174.369 giờ (0,39% bất thường) và 17.854 ngày. PR-AUC càng gần 1 càng tốt.")
    text(s, LEFT, 1.65, 6, 0.75, [[("Theo từng giờ", {"bold": True, "size": 20})],
                                 [("PR-AUC", {"size": 14, "color": MUTED})]], gap=0)
    bar_chart(s, LEFT - 0.1, 2.35, 6.2, 2.3, [("z-score theo ngữ cảnh", 0.61), ("Isolation Forest", 0.59),
              ("Luật tầng 1", 0.54), ("Autoencoder", 0.36)], {"z-score theo ngữ cảnh": BLUE}, "0.00", vmax=1,
              name="PR-AUC")
    text(s, 7.2, 1.65, 5.4, 0.75, [[("Theo cả ngày", {"bold": True, "size": 20})],
                                  [("PR-AUC", {"size": 14, "color": MUTED})]], gap=0)
    bar_chart(s, 7.1, 2.35, 5.5, 1.6, [("DBSCAN", 0.767), ("Isolation Forest", 0.649)], {"DBSCAN": BLUE}, "0.00",
              vmax=1, name="PR-AUC")
    text(s, 7.2, 4.1, 5.4, 1.0, "Chênh 0,117, có ý nghĩa thống kê (khoảng tin cậy 95%: 0,076–0,155)", 16, MUTED)
    text(s, LEFT, 4.72, 6.1, 0.4, "Máy trẻ dùng luật vì nhẹ và vẫn bắt 99% lần dùng khuya", 16, MUTED)
    box = rect(s, LEFT, 5.35, WIDTH, 1.25, BLUE_BG)
    fill_frame(box.text_frame, [[("Mỗi cảnh báo kèm một câu giải thích:", {"size": 16, "color": MUTED})],
                                [("“Bé chơi game lúc 3h trong 38 phút — giờ này bé thường đã ngủ.”", {"bold": True})]],
               20, anchor=MSO_ANCHOR.MIDDLE, pad=0.25, gap=3)


def s_latency(prs):
    s = new_slide(prs, "Tầng 1 báo sau khoảng 1 giờ, tầng 2 mất hơn 2 ngày",
                  "Hệ thống thật, 20/10–13/12/2026: 38 cảnh báo tầng 1, 6 cảnh báo tầng 2")
    text(s, LEFT, 1.65, 7.3, 0.4, "Độ trễ trung vị (giờ), tính từ đầu giờ hoặc đầu ngày có bất thường", 16,
         MUTED)
    bar_chart(s, LEFT - 0.1, 2.1, 7.1, 2.5, [("Tầng 1 (máy trẻ)", round(64 / 60, 2)), ("Tầng 2 (ban đêm)", 52.8)],
              {"Tầng 1 (máy trẻ)": BLUE, "Tầng 2 (ban đêm)": ORANGE}, "0.0", vmax=62, size=18, name="Độ trễ (giờ)")
    text(s, LEFT, 4.85, 6.9, 1.7, [
        "17/38 cảnh báo tầng 1 đến trong vòng 60 phút",
        "Tầng 2 phải đợi đủ 24 giờ dữ liệu, và lịch chạy của GitHub Actions trễ trung vị 7,8 giờ"], 20, gap=10)
    x, w = 8.4, 4.23
    text(s, x, 1.65, w, 2.2, [[("Chi phí thêm trên máy trẻ", {"size": 16, "color": MUTED})],
                              [("≈ 1,7%", {"size": 44, "bold": True, "color": BLUE})],
                              "số request mỗi ngày"], 20, gap=4)
    text(s, x, 3.95, w, 1.0, "48 lần chạy mỗi ngày, mỗi lần khoảng 0,5 giây", 20)
    text(s, x, 5.2, w, 0.9, "Chưa đo được mức tiêu thụ pin trực tiếp", 20, ORANGE, bold=True)


def s_feedback(prs):
    s = new_slide(prs, "Theo thói quen từng bé và phản hồi để bớt báo nhầm",
                  "Mô phỏng 26 tuần, luật tầng 1, số liệu 4 tuần cuối, giả định phụ huynh trả lời 70% cảnh báo")
    text(s, LEFT, 1.65, 7, 0.4, "Số cảnh báo mỗi trẻ mỗi tuần", 16, MUTED)
    names = ["Khung giờ chung", "Theo từng bé", "Thêm phản hồi"]
    bar_chart(s, LEFT - 0.1, 2.0, 7.0, 4.6, list(zip(names, (2.02, 0.59, 0.33))), {names[2]: BLUE}, "0.00",
              horizontal=False, vmax=2.3, name="Cảnh báo/trẻ/tuần")
    table(s, 8.2, 1.65, [2.45, 1.98], [
        ("Cách làm", "Tỷ lệ báo nhầm"), (names[0], "92%"), (names[1], "72%"), (names[2], "51%")],
          0.62, size=20, first_bold=False, colors={(3, 1): BLUE})
    text(s, 8.2, 4.6, 4.43, 2.0, [[("Tỷ lệ bắt được gần như giữ nguyên: ", {}), ("0,83 → 0,82", {"bold": True})],
                                 "Vẫn ổn khi 10–20% phụ huynh bấm nhầm"], 20, gap=10)


def s_demo(prs):
    s = new_slide(prs, "Demo sản phẩm", "Tài khoản minh hoạ, dữ liệu mô phỏng")
    box = rect(s, LEFT, 1.65, 7.4, 4.95, GRAY_BG, GRAY, dash=True)
    box.name = "KHUNG VIDEO - thay bằng video demo"
    fill_frame(box.text_frame, [[("Chèn video demo dự phòng vào khung này", {"bold": True, "size": 20})],
                                "Insert → Video → This Device, rồi xoá khung"], 16, MUTED, align=PP_ALIGN.CENTER,
               anchor=MSO_ANCHOR.MIDDLE, pad=0.3)
    table(s, 8.55, 1.65, [0.5, 3.58], [
        ("1", "Nhận cảnh báo kèm lý do"), ("2", "Bấm “Đúng là bất thường” hoặc “Được phép”"),
        ("3", "Xem thẻ “Ngày mai”: số phút và khả năng hết giờ"), ("4", "Xem heatmap thói quen và gợi ý")],
          1.2, size=20, header=False, colors={(i, 0): BLUE for i in range(4)})


def s_real(prs):
    s = new_slide(prs, "Dữ liệu thật: chạy được nhưng chưa chính xác",
                  "Một máy thật, 02/11–14/12/2026 (phản hồi tính từ 20/10). M1: 12 ngày đủ điều kiện, tầng 2: 6 ngày.")
    table(s, LEFT, 1.7, [4.7, 3.2, 4.03], [
        ("Chỉ số", "Mô phỏng (100 trẻ)", "Thật (1 trẻ)"),
        ("Sai số M1", "32,9 phút", "297,7 phút"),
        ("Sai số trung bình 7 ngày", "52,3 phút", "311,9 phút"),
        ("Tầng 2 báo bất thường", "PR-AUC 0,767", "6/6 ngày đều bị báo"),
        ("Phụ huynh xác nhận đúng", "Không có", "17/43 cảnh báo (40%)"),
    ], 0.68, size=20, first_bold=False, colors={(1, 2): ORANGE, (3, 2): ORANGE})
    text(s, LEFT, 5.4, WIDTH, 1.3, [
        [("Nguyên nhân có thể: ", {"bold": True}), ("máy offline nhiều ngày, làm lệch mức thường ngày của bé", {})],
        [("Còn thiếu: ", {"bold": True}), ("dữ liệu của nhiều trẻ hơn, đo pin trực tiếp, khảo sát phụ huynh", {})]],
         20, gap=10)


def s_conclusion(prs):
    s = new_slide(prs, "Kết luận")
    w = 5.6
    text(s, LEFT, 1.65, w, 0.5, "Đã làm được", 22, BLUE, bold=True)
    text(s, LEFT, 2.3, w, 3.2, [
        "Chạy mỗi ngày trên hệ thống thật",
        "M1 giảm 37% sai số (trên mô phỏng)",
        "Báo sau khoảng 1 giờ, có kèm lý do"], 22, gap=16)
    text(s, 7.03, 1.65, w, 0.5, "Hướng phát triển", 22, ORANGE, bold=True)
    text(s, 7.03, 2.3, w, 3.2, [
        "Bỏ ngày offline khỏi mức thường ngày",
        "Huấn luyện lại khi có từ 6 trẻ thật",
        "Đo pin và khảo sát phụ huynh"], 22, gap=16)
    text(s, LEFT, 5.8, WIDTH, 0.7, "Cảm ơn quý thầy cô đã lắng nghe", 26, bold=True)


def s_backup_models(prs):
    s = new_slide(prs, "Dự phòng: sai số M1 trên bốn bộ dữ liệu (phút)",
                  "Hàng cuối: số người mà XGBoost sai ít hơn trung bình 7 ngày")
    table(s, LEFT, 1.7, [3.53, 2.1, 2.1, 2.1, 2.1], [
        ("Mô hình", "Mô phỏng", "LiveLab", "StudentLife", "LSApp"),
        ("Dữ liệu mỗi người", "365 ngày", "294 ngày", "60 ngày", "5 ngày"),
        ("XGBoost", "32,9", "50,3", "148,4", "85,6"),
        ("LSTM", "36,8", "50,0", "142,3", "80,2"),
        ("Prophet", "37,4", "54,8", "168,0", "85,8"),
        ("Trung bình 7 ngày", "52,3", "53,2", "148,0", "81,4"),
        ("XGBoost thắng", "100/100 trẻ", "32/34 người", "23/46 người", "36/89 người"),
    ], 0.6, size=18, colors={(2, 1): BLUE, (3, 2): BLUE, (3, 3): BLUE, (3, 4): BLUE})
    text(s, LEFT, 6.1, WIDTH, 0.6, "Học máy hơn rõ khi chuỗi đủ dài và có quy luật.", 20)


def s_backup_privacy(prs):
    s = new_slide(prs, "Dự phòng: bảo vệ dữ liệu của trẻ")
    table(s, LEFT, 1.7, [3.6, 8.33], [
        ("Đọc tối thiểu", "Tác vụ học máy chỉ nhận cột cần thiết, không tên, email, toạ độ"),
        ("Khoá riêng từng bên", "Máy trẻ dùng mã thiết bị, tác vụ đêm dùng khoá bí mật, phụ huynh dùng JWT"),
        ("Đúng người xem", "Phụ huynh chỉ xem được hồ sơ của con mình"),
        ("Có sự đồng ý", "Dữ liệu thật đến từ gia đình đồng ý dùng thử"),
        ("Không lộ trong mã nguồn", "Kho mã không chứa tên trẻ hay tiêu đề video thật"),
    ], 0.85, size=20, header=False)


SLIDES = [s_cover, s_problem, s_modules, s_architecture, s_data, s_m1, s_m2, s_latency, s_feedback, s_demo, s_real,
          s_conclusion, s_backup_models, s_backup_privacy]


def add_notes(prs, loi_noi):
    notes = [f"[{sec} giây]\n{body}" for _, sec, body in loi_noi] + [body for _, body in DU_PHONG]
    for slide, note in zip(prs.slides, notes, strict=True):
        slide.notes_slide.notes_text_frame.text = note


# ---------- file lời nói ----------

def clock(seconds):
    return f"{seconds // 60}:{seconds % 60:02d}"


def build_doc(loi_noi, out_doc):
    doc = Document()
    for name in ("Normal", "Title", "Heading 1", "Heading 2"):
        style = doc.styles[name]
        style.font.name = "Times New Roman"
        fonts = style.element.rPr.rFonts
        for attr in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
            fonts.attrib.pop(wqn("w:" + attr), None)
    doc.styles["Normal"].font.size = DPt(13)
    doc.add_heading("Lời nói và câu trả lời Q&A", 0)
    total = sum(sec for _, sec, _ in loi_noi)
    doc.add_paragraph(f"Trình bày 8 phút, hỏi đáp 4 phút. Tổng thời gian dự kiến của {len(loi_noi)} slide là {clock(total)}. "
                      "Nên tập có bấm giờ ít nhất hai lần.")
    doc.add_heading("Lời nói từng slide", 1)
    start = 0
    for i, (name, sec, body) in enumerate(loi_noi, 1):
        doc.add_heading(f"Slide {i}. {name} ({clock(start)}–{clock(start + sec)})", 2)
        doc.add_paragraph(body)
        start += sec
    doc.add_heading("Câu hỏi dễ gặp", 1)
    for question, answer in HOI_DAP:
        doc.add_heading(question, 2)
        doc.add_paragraph(answer)
    doc.save(out_doc)


def build_all(slides, loi_noi, out, out_doc):
    prs = new_deck()
    for build in slides:
        build(prs)
    add_notes(prs, loi_noi)
    prs.save(out)
    build_doc(loi_noi, out_doc)
    for i, (name, sec, body) in enumerate(loi_noi, 1):
        words = len(body.split())
        print(f"{i:2} {name:14} {sec:3}s {words:4} tiếng  {words / sec * 60:.0f} tiếng/phút")
    print("Tổng", clock(sum(x[1] for x in loi_noi)), "|", len(prs.slides), "slide")


if __name__ == "__main__":
    build_all(SLIDES, LOI_NOI, OUT, OUT_DOC)
