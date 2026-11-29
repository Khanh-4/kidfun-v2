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
            "Chốt đề tài, 4 module (trọng tâm M1 dự đoán, M2 phát hiện bất thường).",
            "Cập nhật mô tả đề tài theo 4 góp ý GVHD (cảnh báo trên máy, giải thích lý do, "
            "tiết kiệm pin, phụ huynh xác nhận đúng/sai).",
            "Cài đặt bộ thu thập dữ liệu theo giờ/theo app: bảng AppUsageHourly, API backend, "
            "app Android gửi theo lô (WorkManager); đã triển khai.",
            "EDA 2 dataset công khai LSApp, StudentLife; baseline MA7 tốt nhất.",
            "Đặc tả bộ đặc trưng M1/M2, quy trình đo pin.",
            "Tồn đọng: chờ test máy thật, số đo pin.",
        ],
    ),
    2: (
        "19/10/2026\n–\n25/10/2026",
        [
            "Cài đặt bộ đặc trưng M1 (9 nhóm A–I, lịch học VN) và M2 (theo giờ); "
            "bộ mô phỏng dữ liệu 100 trẻ × 26 tuần.",
            "M1: so sánh baseline, XGBoost, Prophet, LSTM (walk-forward); XGBoost tốt nhất "
            "trên dữ liệu trẻ (MAE 33,5 so với MA7 52,3); xác suất vượt giới hạn hiệu chỉnh "
            "isotonic (ECE 0,006).",
            "M2 tầng 2: Isolation Forest, DBSCAN, Autoencoder, z-score; DBSCAN tốt nhất mức "
            "ngày (PR-AUC 0,70), z-score tốt nhất mức giờ (0,61); câu giải thích lý do cảnh báo.",
            "M2 tầng 1: luật cảnh báo chạy trên máy trẻ (Kotlin), cùng bộ test với Python.",
            "M3/M4: phụ huynh xác nhận đúng/sai, điều chỉnh ngưỡng theo phản hồi.",
            "Backend: API lưu baseline và cảnh báo hành vi, gửi thông báo FCM.",
            "Viết kịch bản test cho người test (docs/flowtest).",
            "Tồn đọng: chờ test máy thật, đo pin 2×24h.",
        ],
    ),
    3: (
        "26/10/2026\n–\n01/11/2026",
        [
            "Sửa lỗi hệ thống KidFun: đồng hồ đếm ngược app trẻ lệch và ngừng đếm sau 00:00 "
            "(người test xác nhận đã sửa); kết thúc phiên khi gỡ liên kết; tác vụ báo cáo ngày "
            "quá thời gian.",
            "Tác vụ ban đêm: API backend cung cấp dữ liệu cho ML, bảo vệ bằng khoá bí mật, chỉ "
            "trả cột cần thiết (không tên, email, vị trí), chia trang theo trẻ.",
            "Module Python tải dữ liệu thật qua API, ra cùng định dạng với pipeline đặc trưng.",
            "Tính mức thường ngày của từng trẻ cho luật tầng 1 và gửi lên server; nới ngưỡng "
            "theo phản hồi \"được phép\" của phụ huynh.",
            "Thay khoá bí mật mới, kiểm tra API chạy được trên production.",
            "Phát hiện DB production chưa có dữ liệu dùng app; viết kịch bản chẩn đoán "
            "(flowtest 06) cho người test.",
            "Tồn đọng: chờ kết quả test flowtest 06, đo pin 2×24h; đóng gói mô hình M1.",
        ],
    ),
    4: (
        "02/11/2026\n–\n08/11/2026",
        [
            "Sửa lỗi KidFun theo kết quả test: app trẻ rà soát quyền còn thiếu ngay từ màn ghép "
            "nối; nhật ký YouTube gửi sớm hơn, lọc theo ngày giờ VN.",
            "Sửa 5 lỗi báo cáo test 03/11: máy trẻ đăng ký FCM theo thiết bị, gỡ cờ khoá cũ, ngày "
            "hạn mức bắt đầu 06:00 giờ VN (cả giới hạn tổng và từng app), không tính giờ tắt máy; "
            "thông báo đẩy chạy nền bị lỗi làm danh sách chặn app/web không cập nhật.",
            "Tăng tốc API: chuyển backend về cùng vùng máy chủ với CSDL (Sydney), thời gian phản "
            "hồi còn khoảng 0,5–0,8 giây.",
            "Đóng gói mô hình M1 (XGBoost + hiệu chỉnh xác suất) cho tác vụ ban đêm; tác vụ dự "
            "đoán thời gian dùng ngày mai của từng trẻ (≥ 7 ngày dữ liệu) và gửi lên server.",
            "Tác vụ ban đêm chạy tự động 21:05 mỗi ngày trên GitHub Actions; lần chạy đầu thành "
            "công với dữ liệu thật của 9 trẻ.",
            "Backend: bảng lưu dự đoán, API nhận kết quả dự đoán và cảnh báo tầng 2, API cho app "
            "phụ huynh xem dự đoán 14 ngày.",
            "Viết kịch bản test flowtest 07–10 cho người test.",
            "Tồn đọng: chờ kết quả flowtest 10, máy trẻ chạy liên tục 7–14 ngày để có dữ liệu "
            "thật; M2 tầng 2 vào tác vụ ban đêm, kiểm thử đầu cuối, app phụ huynh.",
        ],
    ),
    5: (
        "09/11/2026\n–\n15/11/2026",
        [
            "Sửa lỗi KidFun theo kết quả test 10/11: chặn app/web khi app chạy nền, lịch học và "
            "giới hạn từng app gửi máy trẻ qua FCM, chế độ đi học bật/tắt đúng giờ, xin thêm giờ, "
            "mở lại phiên đếm giờ khi gỡ khoá, hạn mức 0 phút.",
            "Tác vụ ban đêm tính đúng ngày khi GitHub chạy cron trễ; M1 dùng nhóm tuổi thật của trẻ.",
            "App phụ huynh: màn AI Insights (dự đoán hôm nay/ngày mai, bản đồ nhiệt thói quen theo "
            "giờ); M3 nhóm thói quen (K-Means) và M4 gợi ý chạy trong tác vụ ban đêm.",
            "Hoàn thành giai đoạn tích hợp đầu cuối (T7); tài liệu bàn giao tích hợp.",
            "Kiểm định thống kê M1/M2: Wilcoxon cặp theo trẻ, khoảng tin cậy bootstrap theo trẻ; "
            "trên dữ liệu mô phỏng XGBoost tốt hơn MA7 ở 100/100 trẻ (ΔMAE −18,7 phút, KTC 95% "
            "[−22,0; −15,5]); M2 mức ngày DBSCAN hơn Isolation Forest có ý nghĩa.",
            "Người test chạy flowtest 11, 12, 13 đạt; viết flowtest 14 đo độ trễ cảnh báo tầng 1 "
            "và đo pin.",
            "Tồn đọng: build APK phụ huynh để test lại thẻ dự đoán; đo độ trễ và pin theo "
            "flowtest 14 (từ 16/11); đánh giá trên dữ liệu thật khi đủ ≥ 2 tuần.",
        ],
    ),
    6: (
        "16/11/2026\n–\n22/11/2026",
        [
            "Cải tiến M1: đổi nhãn cảnh báo từ \"vượt giới hạn\" sang \"dùng hết giờ\" (ROC-AUC "
            "0,726 → 0,854), hiệu chỉnh xác suất Platt + kẹp, bỏ đặc trưng số ngày lịch sử; xử lý "
            "đúng ngày dùng 0 phút.",
            "Thêm bộ dữ liệu công khai LiveLab vào đánh giá; mô phỏng sinh sự kiện vùng an toàn "
            "(nhóm đặc trưng vị trí không cải thiện M1); làm sạch nhãn ngày dùng quá mức cho M2 "
            "(recall DBSCAN 0,27 → 0,49).",
            "Chuẩn bị đánh giá cuối: công cụ đánh giá M1/M2 trên dữ liệu thật (chỉ đọc); phiếu "
            "khảo sát phụ huynh về câu giải thích cảnh báo và công cụ chấm điểm; tài khoản demo "
            "cho buổi bảo vệ.",
            "Nhật ký YouTube trên máy trẻ (nguồn dữ liệu cho M3/M4 và màn phụ huynh): ghi tiêu đề "
            "+ kênh của Shorts, bỏ các trang không phải video và ký tự vô hình, bắt tên kênh bị "
            "ký tự định hướng che, không tách một video thành nhiều dòng theo phụ đề khi xem toàn "
            "màn hình, kiểm tra danh sách chặn khi cập nhật tiêu đề; dọn dữ liệu rác trên "
            "production (có sao lưu).",
            "Gỡ Socket.IO khỏi app mobile (đã chuyển sang REST + Supabase Realtime); sửa các test "
            "phụ thuộc giờ chạy.",
            "Người test chạy flowtest 15, 16 và flowtest 17 bước 1–5 đạt; tác vụ ban đêm chạy đều "
            "mỗi đêm với mô hình M1 mới, không lỗi.",
            "Tồn đọng: build APK trẻ mới, test flowtest 17 bước 6/6b; đo độ trễ và pin theo "
            "flowtest 14 đang chạy, chưa có số liệu; gửi phiếu khảo sát phụ huynh; đánh giá trên "
            "dữ liệu thật từ 23/11.",
        ],
    ),
    7: (
        "23/11/2026\n–\n29/11/2026",
        [
            "Nhật ký YouTube trên máy trẻ: đọc tên video và kênh từ MediaSession (trình phát của "
            "hệ thống) khi xem toàn màn hình, lúc giao diện không còn hiện tiêu đề; mỗi bài trong "
            "danh sách phát / tự phát ghi thành một dòng riêng.",
            "Bộ theo dõi MediaSession tự hồi phục khi mất kết nối (kiểm tra lại khi YouTube lên "
            "màn hình và mỗi 30 giây); thêm log trạng thái để chẩn đoán trên máy test.",
            "Sửa thời điểm xem video: ghi lúc bắt đầu xem thay vì lúc tiếp tục xem lần cuối sau "
            "khi tạm dừng.",
            "Sửa lỗi máy trẻ bị khoá oan qua đêm: app chạy nền hẹn khoá theo đồng hồ thật dù màn "
            "hình đã tắt (server ngừng đếm giờ); huỷ hẹn khi tắt màn hình, gỡ khoá khi server báo "
            "còn giờ.",
            "Đối chiếu báo cáo test với dữ liệu production (chỉ đọc): máy trẻ ngừng gửi dữ liệu "
            "từ 26/11 nên kết quả \"đạt\" ngày 27/11 chưa có bằng chứng; cho chạy lại trên APK mới.",
            "Người test chạy flowtest 17 bước 7–8 đạt trên APK mới (video dài tách đúng từng bài, "
            "đủ tên kênh, thời điểm xem đúng); 100/100 test Kotlin đạt; tác vụ ban đêm chạy đều "
            "mỗi đêm, không lỗi.",
            "Tồn đọng: chờ flowtest 05 bước 6 (khoá qua đêm); Shorts đôi khi gộp 2 video trên "
            "YouTube bản mới; đo độ trễ + pin (flowtest 14) và đánh giá trên dữ liệu thật (T8.3) "
            "dời sang tuần 8 do máy trẻ gián đoạn dữ liệu 26–28/11; gửi phiếu khảo sát phụ huynh; "
            "bắt đầu viết báo cáo.",
        ],
    ),
}

CONTENT_PT = 11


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
        set_lines(row.cells[2], [f"- {b}" for b in bullets])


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
