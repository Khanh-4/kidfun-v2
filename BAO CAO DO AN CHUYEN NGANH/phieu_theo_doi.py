"""Điền mẫu "[2] Phieu theo doi tien do DACN.doc" -> PhieuTheoDoiTuanN.pdf.

Mỗi tuần thêm 1 mục vào WEEKS rồi chạy:  python3 phieu_theo_doi.py N
Phiếu tuần N chứa các dòng tuần 1..N. Cần Word trên Windows (WSL gọi qua PowerShell)
để chuyển .doc <-> .docx/.pdf.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import docx
import docx.text.paragraph
from docx.oxml.ns import qn
from docx.shared import Pt, Twips

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE / "[2] Phieu theo doi tien do DACN.doc"

TEN_DE_TAI = (
    "Ứng dụng học máy dự đoán và phát hiện bất thường trong hành vi sử dụng "
    "thiết bị di động của trẻ em, tích hợp vào hệ thống giám sát KidFun"
)
GVHD = "Dương Thành Phết"
THANH_VIEN = [  # (họ tên, MSSV, lớp) — mẫu có tối đa 3 dòng
    ("Cao Duy Quốc Khánh", "2380601019", "23DTHC1"),
    ("Đinh Bùi Tuấn Anh", "2380600035", "23DTHC1"),
]
NGANH = "CÔNG NGHỆ THÔNG TIN"
CHUYEN_NGANH = "CÔNG NGHỆ PHẦN MỀM"

WEEKS = {
    1: (
        "12/10/2026\n–\n18/10/2026",
        [
            "Chốt đề tài và 4 module (M1 dự đoán, M2 bất thường, M3 thói quen, M4 gợi ý); "
            "cập nhật theo góp ý GVHD.",
            "Thu thập dữ liệu dùng app theo giờ (backend + app Android).",
            "EDA dataset công khai LSApp, StudentLife; đặc tả đặc trưng M1/M2.",
        ],
    ),
    2: (
        "19/10/2026\n–\n25/10/2026",
        [
            "Cài đặt đặc trưng M1/M2, bộ mô phỏng 100 trẻ × 26 tuần.",
            "M1: XGBoost tốt nhất (MAE 33,5 so với MA7 52,3).",
            "M2: DBSCAN tốt nhất mức ngày, z-score mức giờ; luật tầng 1 chạy trên máy trẻ.",
            "M3/M4: phụ huynh xác nhận đúng/sai; API cảnh báo + FCM.",
        ],
    ),
    3: (
        "26/10/2026\n–\n01/11/2026",
        [
            "Sửa lỗi KidFun: đồng hồ đếm ngược app trẻ, kết thúc phiên khi gỡ liên kết.",
            "API cấp dữ liệu cho ML (bảo mật, không lộ thông tin cá nhân); module Python tải dữ liệu thật.",
            "Mức thường ngày của từng trẻ cho luật tầng 1.",
        ],
    ),
    4: (
        "02/11/2026\n–\n08/11/2026",
        [
            "Sửa 5 lỗi theo báo cáo test (FCM, cờ khoá, mốc ngày 06:00).",
            "Chuyển backend cùng vùng CSDL, API phản hồi còn 0,5–0,8 giây.",
            "Đóng gói M1; tác vụ ban đêm tự động trên GitHub Actions, chạy được với dữ liệu thật 9 trẻ.",
        ],
    ),
    5: (
        "09/11/2026\n–\n15/11/2026",
        [
            "Sửa lỗi chặn app/web, lịch học, xin thêm giờ theo kết quả test.",
            "App phụ huynh: màn AI Insights; M3 (K-Means) và M4 chạy ban đêm; xong tích hợp đầu cuối.",
            "Kiểm định thống kê: XGBoost tốt hơn MA7 ở 100/100 trẻ (ΔMAE −18,7 phút).",
        ],
    ),
    6: (
        "16/11/2026\n–\n22/11/2026",
        [
            "Cải tiến M1: đổi nhãn sang \"dùng hết giờ\" (ROC-AUC 0,726 → 0,854).",
            "Thêm dataset LiveLab; làm sạch nhãn M2 (recall DBSCAN 0,27 → 0,49).",
            "Chuẩn bị đánh giá cuối: công cụ đánh giá dữ liệu thật, phiếu khảo sát, tài khoản demo.",
            "Cải thiện nhật ký YouTube (Shorts, tên kênh).",
        ],
    ),
    7: (
        "23/11/2026\n–\n29/11/2026",
        [
            "Nhật ký YouTube đọc tên video từ MediaSession, tự hồi phục khi mất kết nối.",
            "Sửa lỗi máy trẻ bị khoá oan qua đêm; sửa thời điểm xem video.",
            "Flowtest 17 đạt; 100/100 test Kotlin đạt.",
            "Tồn đọng: đo độ trễ + pin, đánh giá dữ liệu thật dời sang tuần 8.",
        ],
    ),
    8: (
        "30/11/2026\n–\n06/12/2026",
        [
            "Báo cáo giữa kì (04/12): tổng hợp kết quả tuần 1–7.",
            "Flowtest 05 B6 đạt: hết lỗi máy trẻ bị khoá oan qua đêm.",
            "Điều tra lỗi \"connection error\" trên máy test (chờ logcat).",
            "Dời sang tuần 9: đo pin/độ trễ, dữ liệu thật, khảo sát phụ huynh.",
        ],
    ),
    9: (
        "07/12/2026\n–\n13/12/2026",
        [
            "Kiểm thử hồi quy toàn hệ thống (flowtest 18) trên 2 máy ảo.",
            "Sửa 17 lỗi (PR #397–#413): quên mật khẩu, đồng hồ trẻ, vùng an toàn, "
            "trạng thái online, gán hồ sơ.",
            "Báo cáo khớp đồng hồ máy trẻ; sửa lỗi khung 00:00–07:00 giờ VN.",
            "Tồn đọng: đo pin/độ trễ, dữ liệu thật, khảo sát, báo cáo cuối.",
        ],
    ),
    10: (
        "14/12/2026\n–\n20/12/2026",
        [
            "Đo độ trễ cảnh báo; đánh giá trên dữ liệu thật.",
            "Hoàn thành báo cáo cuối kì (50 trang).",
            "Còn lại: slide, video demo dự phòng.",
        ],
    ),
}

CONTENT_PT = 10.5


def win(p: Path) -> str:
    return subprocess.check_output(["wslpath", "-w", str(p)], text=True).strip()


def word_convert(src: Path, dst: Path, fmt: int) -> None:
    """fmt: 16 = docx, 17 = pdf."""
    script = (
        "$w = New-Object -ComObject Word.Application; $w.Visible = $false; "
        f"$d = $w.Documents.Open('{win(src)}'); $d.SaveAs2('{win(dst)}', {fmt}); "
        "$d.Close(); try { $w.Quit() } catch {}"  # Quit đôi khi báo lỗi RPC dù đã lưu xong
    )
    subprocess.run(["powershell.exe", "-NoProfile", "-Command", script], check=False)
    if not dst.exists():
        sys.exit(f"Word không tạo được {dst}")


def set_lines(cell, lines, size=CONTENT_PT):
    paras = cell.paragraphs
    for extra in paras[1:]:
        extra._element.getparent().remove(extra._element)
    first = paras[0]
    for i, line in enumerate(lines):
        p = first if i == 0 else cell.add_paragraph()
        p.add_run(line).font.size = Pt(size)


def prepend_lines(cell, lines, size=CONTENT_PT):
    """Ô đánh giá giữa kì (tuần 8) có sẵn chữ cho GVHD điền: giữ nguyên, chèn nội dung lên trên."""
    anchor = cell.paragraphs[0]
    for line in lines:
        anchor.insert_paragraph_before().add_run(line).font.size = Pt(size)


def remove(paragraph) -> None:
    paragraph._element.getparent().remove(paragraph._element)


def fill_member(p, name, mssv, lop) -> None:
    """Dòng mẫu: '(n)' tự đánh số + tab kẻ chấm; đổi sang tab trơn rồi ghi chữ."""
    tabs = p._p.get_or_add_pPr().find(qn("w:tabs"))
    if tabs is not None:
        tabs.getparent().remove(tabs)
    stops = p.paragraph_format.tab_stops
    for pos in (Twips(1100), Twips(4536), Twips(7300)):  # sau "(n)" / MSSV / Lớp
        stops.add_tab_stop(pos)
    for r in p.runs:
        r._element.getparent().remove(r._element)
    p.add_run(f"{name}\tMSSV: {mssv}\tLớp: {lop}")


def fill(doc, upto: int) -> None:
    paras = doc.paragraphs
    paras[6].runs[-1].text = TEN_DE_TAI  # thay tab kẻ chấm bằng nội dung
    remove(paras[7])  # dòng kẻ chấm thứ 2 của tên đề tài
    paras[8].runs[-1].text = GVHD
    member_lines = paras[10:13]
    for p, member in zip(member_lines, THANH_VIEN):
        fill_member(p, *member)
    for p in member_lines[len(THANH_VIEN):]:
        remove(p)
    paras[13].runs[-1].text = NGANH
    paras[14].runs[-1].text = CHUYEN_NGANH

    rows = doc.tables[0].rows
    for week in range(1, upto + 1):
        date, bullets = WEEKS[week]
        row = rows[week]
        set_lines(row.cells[1], date.split("\n"))
        lines = [f"- {b}" for b in bullets]
        if row.cells[2].text.strip():
            prepend_lines(row.cells[2], lines)
        else:
            set_lines(row.cells[2], lines)

    # Hàng tuần chưa tới: mẫu để 4 dòng trống, thu còn 1 để phiếu vừa 2 trang.
    for row in rows[upto + 1:]:
        set_lines(row.cells[2], [""])

    # Bỏ 1 trong 2 đoạn trống giữa bảng tiến độ và bảng chữ ký (giữ 1 để 2 bảng không dính).
    gap = doc.tables[0]._element.getnext().getnext()
    if gap.tag == qn("w:p") and not "".join(gap.itertext()).strip():
        gap.getparent().remove(gap)
    # Đoạn còn lại thu về 1pt: từ tuần 10 bảng tiến độ đầy trang 2.
    keep = doc.tables[0]._element.getnext()
    if keep.tag == qn("w:p") and not "".join(keep.itertext()).strip():
        tiny = docx.text.paragraph.Paragraph(keep, doc._body)
        tiny.paragraph_format.space_before = tiny.paragraph_format.space_after = Pt(0)
        tiny.paragraph_format.line_spacing = Pt(1)
        tiny.add_run().font.size = Pt(1)

    # Word bắt buộc có đoạn cuối sau bảng chữ ký; thu về 1pt để không sinh trang trắng.
    last = doc.paragraphs[-1]
    last.paragraph_format.space_before = last.paragraph_format.space_after = Pt(0)
    last.paragraph_format.line_spacing = Pt(1)
    last.add_run().font.size = Pt(1)


def main() -> None:
    week = int(sys.argv[1]) if len(sys.argv) > 1 else max(WEEKS)
    if week not in WEEKS:
        sys.exit(f"Chưa có nội dung tuần {week} trong WEEKS")
    with tempfile.TemporaryDirectory(dir=HERE) as tmp:
        tmp = Path(tmp)
        src_docx = tmp / "mau.docx"
        word_convert(TEMPLATE, src_docx, 16)
        doc = docx.Document(src_docx)
        fill(doc, week)
        filled = tmp / "filled.docx"
        doc.save(filled)
        word_convert(filled, HERE / f"PhieuTheoDoiTuan{week}.pdf", 17)
    print(f"Đã tạo PhieuTheoDoiTuan{week}.pdf")


if __name__ == "__main__":
    main()
