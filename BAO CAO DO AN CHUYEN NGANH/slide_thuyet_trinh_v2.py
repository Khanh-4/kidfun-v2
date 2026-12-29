"""Slide thuyết trình bản 2: đồ án cơ sở → góp ý của giảng viên → áp dụng → kết quả → demo → kết thúc.

Chạy:  python3 slide_thuyet_trinh_v2.py   (cần: pip install python-pptx python-docx)
Ra:    SlideThuyetTrinh_v2.pptx, LoiNoiVaHoiDap_v2.docx (ghi đè: chèn video xong thì đừng chạy lại)
Bản 1 (slide_thuyet_trinh.py) giữ riêng để so sánh; các slide trùng nội dung dùng lại hàm của bản 1.
"""
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN

from slide_noi_dung import LOI_NOI as LOI_NOI_V1
from slide_thuyet_trinh import (BLUE, BLUE_BG, GRAY, GRAY_BG, HERE, INK, LEFT, MUTED, ORANGE, WIDTH, build_all,
                                fill_frame, new_slide, rect, s_architecture, s_backup_models, s_backup_privacy,
                                s_cover, s_data, s_demo, s_m1, s_m2, s_modules, table, text)

OUT = HERE / "SlideThuyetTrinh_v2.pptx"
OUT_DOC = HERE / "LoiNoiVaHoiDap_v2.docx"
V1 = {name: body for name, _, body in LOI_NOI_V1}


def with_title(build, title):
    """Dùng lại slide của bản 1, chỉ đổi chữ của tiêu đề."""
    def wrapped(prs):
        build(prs)
        slide = prs.slides[len(prs.slides) - 1]
        slide.shapes.title.text_frame.paragraphs[0].runs[0].text = title
    return wrapped


def s_origin(prs):
    s = new_slide(prs, "Từ đồ án cơ sở: quản lý được, nhưng chưa báo sớm")
    w = 5.6
    text(s, LEFT, 1.7, w, 0.5, "Đã có", 22, BLUE, bold=True)
    text(s, LEFT, 2.35, w, 2.6, ["Giới hạn giờ theo ngày, duyệt xin thêm giờ", "Chặn ứng dụng và website, lịch học",
                                "Vị trí, vùng an toàn, nhật ký YouTube"], 20, gap=16)
    text(s, 7.03, 1.7, w, 0.5, "Còn thiếu", 22, ORANGE, bold=True)
    text(s, 7.03, 2.35, w, 2.6, ["Chỉ phản ứng khi sự việc đã xảy ra", "Chỉ lưu tổng thời gian theo ngày",
                                "Không biết bé dùng máy vào giờ nào"], 20, gap=16)
    box = rect(s, LEFT, 5.05, WIDTH, 1.35, GRAY_BG)
    fill_frame(box.text_frame, [[("Ví dụ: ", {"bold": True, "color": ORANGE}),
                                 ("bé dùng máy lúc 1–2 giờ sáng khi chưa hết giới hạn. Máy không khoá, "
                                  "có khi vài ngày sau phụ huynh mới biết.", {})]],
               20, INK, anchor=MSO_ANCHOR.MIDDLE, pad=0.25)


def s_advice(prs):
    s = new_slide(prs, "Bốn góp ý của giảng viên định hình thiết kế",
                  "Góp ý sau buổi duyệt đề tài, đưa vào bản mô tả đề tài ngày 16/10/2026")
    table(s, LEFT, 1.7, [0.6, 5.3, 6.03], [
        ("", "Góp ý của thầy", "Nhóm áp dụng"),
        ("1", "Báo động ngay, xử lý trên máy", "Luật nhẹ chạy trên máy trẻ (tầng 1)"),
        ("2", "Giải thích lý do rõ ràng", "Mỗi cảnh báo kèm một câu tiếng Việt"),
        ("3", "Chạy ngầm, không tốn pin", "Gom dữ liệu theo giờ, gửi 30 phút một lần"),
        ("4", "Cha mẹ xác nhận đúng/sai", "Hai nút phản hồi, tự nới ngưỡng cho từng bé"),
    ], 0.9, size=20, colors={(i, 0): BLUE for i in range(1, 5)})


def s_explain(prs):
    s = new_slide(prs, "Góp ý 2 và 4: cảnh báo có lý do, có nút phản hồi", "Ví dụ câu do hệ thống sinh ra")
    x, w = LEFT, 5.5
    rect(s, x, 1.75, w, 4.6, GRAY_BG, GRAY)
    text(s, x + 0.3, 1.95, w - 0.6, 0.4, "Cảnh báo gửi cho phụ huynh", 16, MUTED)
    text(s, x + 0.3, 2.45, w - 0.6, 1.7, "“Bé chơi game lúc 3h trong 38 phút — giờ này bé thường đã ngủ.”", 24,
         bold=True)
    for y, label, fill, line, color in ((4.35, "Đúng là bất thường", BLUE_BG, BLUE, BLUE),
                                        (5.3, "Được phép", "FFFFFF", GRAY, INK)):
        button = rect(s, x + 0.3, y, w - 0.6, 0.75, fill, line)
        fill_frame(button.text_frame, label, 20, color, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    x2, w2 = 6.8, 5.83
    text(s, x2, 1.75, w2, 1.5, [[("Câu giải thích", {"bold": True, "color": BLUE})],
                               "Lấy từ điểm khác thói quen nhiều nhất, không dùng thuật ngữ kỹ thuật"], 20)
    text(s, x2, 3.3, w2, 1.1, [[("Bấm “Đúng là bất thường”", {"bold": True})], "Giữ nguyên ngưỡng"], 20)
    text(s, x2, 4.55, w2, 1.8, [[("Bấm “Được phép”", {"bold": True})],
                               "Nới ngưỡng cho đúng loại ngày và nhóm ứng dụng đó, tối đa 2 lần để không tắt hẳn "
                               "cảnh báo"], 20)


def s_result_m2(prs):
    """Slide M2 của bản 1; khung dưới đổi nội dung vì câu ví dụ đã có ở slide góp ý 2 và 4."""
    with_title(s_m2, "Kết quả M2: z-score theo giờ, DBSCAN theo ngày")(prs)
    slide = prs.slides[len(prs.slides) - 1]
    box = next(sh for sh in slide.shapes if sh.has_text_frame and sh.text_frame.text.startswith("Mỗi cảnh báo"))
    head, body = box.text_frame.paragraphs
    head.runs[0].text = "Mô hình phức tạp hơn chưa chắc tốt hơn:"
    body.runs[0].text = "Autoencoder chỉ bắt được 42% lần dùng khuya, luật đơn giản bắt được 99%"


def s_match(prs):
    s = new_slide(prs, "Đối chiếu bốn góp ý với kết quả",
                  "Góp ý 1 và 43 phản hồi: hệ thống thật, 20/10–14/12/2026. Góp ý 2 và mức giảm 45%: mô phỏng.")
    table(s, LEFT, 1.7, [3.5, 2.6, 5.83], [
        ("Góp ý", "Kết quả đo", "Ý nghĩa"),
        ("Báo động ngay", "64 phút", "Trung vị; chờ tác vụ đêm thì mất 52,8 giờ"),
        ("Giải thích rõ", "84–99%", "Câu nói đúng loại bất thường, ở mức giờ"),
        ("Không tốn pin", "≈ 1,7%", "Số request tăng thêm; chưa đo pin trực tiếp"),
        ("Cha mẹ xác nhận", "43/43", "Cảnh báo thật đều có phản hồi; mô phỏng cho thấy phản hồi giảm 45% cảnh báo"),
    ], 0.92, size=20, colors={(1, 1): BLUE, (2, 1): BLUE, (3, 1): ORANGE, (4, 1): BLUE})


def s_end(prs):
    s = new_slide(prs, "Kết thúc: đã làm được gì, còn thiếu gì",
                  "Dữ liệu thật: một máy, 20 ngày có dữ liệu. M1 tính trên 12 ngày, tầng 2 trên 6 ngày.")
    cols = [("Đã làm được", BLUE, ["Học máy chạy mỗi ngày trên hệ thống thật", "M1 giảm 37% sai số (mô phỏng)",
                                  "Bốn góp ý đều đã đưa vào sản phẩm"]),
            ("Hạn chế", ORANGE, ["Mới có 1 trẻ thật, M1 còn sai 297,7 phút", "Tầng 2 báo cả 6/6 ngày",
                                 "Chưa đo pin trực tiếp"]),
            ("Hướng tiếp theo", INK, ["Bỏ ngày offline khỏi mức thường ngày", "Huấn luyện lại khi có từ 6 trẻ thật",
                                      "Đo pin và khảo sát phụ huynh"])]
    for i, (head, color, lines) in enumerate(cols):
        x = LEFT + i * 4.1
        text(s, x, 1.7, 3.7, 0.5, head, 22, color, bold=True)
        text(s, x, 2.35, 3.7, 3.2, lines, 20, gap=14)
    text(s, LEFT, 5.85, WIDTH, 0.7, "Cảm ơn quý thầy cô đã lắng nghe", 26, bold=True)


LOI_NOI = [
    ("Bìa", 10, "Kính chào quý thầy cô. Nhóm em xin trình bày đồ án chuyên ngành, phát triển tiếp từ hệ thống KidFun."),
    ("Từ đồ án cơ sở", 45,
     "KidFun bắt đầu từ đồ án cơ sở. Phụ huynh đã đặt được giới hạn giờ, chặn ứng dụng, xem vị trí và nhật ký YouTube "
     "của con. Nhưng hệ thống chỉ phản ứng khi sự việc đã xảy ra. Ví dụ bé dùng máy lúc một giờ sáng mà chưa hết giới "
     "hạn thì máy không khoá, có khi vài ngày sau phụ huynh mới biết. Dữ liệu cũng chỉ là tổng theo ngày, nên hệ thống "
     "không biết bé dùng máy vào giờ nào."),
    ("Bốn module", 35,
     "Vì vậy nhóm em đưa học máy vào, gồm bốn module. M1 dự đoán ngày mai bé dùng bao lâu và có hết giờ không. M2 phát "
     "hiện lúc bé dùng máy khác thói quen. Đây là hai phần trọng tâm. M3 tìm thói quen theo giờ và M4 gợi ý cho phụ huynh."),
    ("Góp ý của giảng viên", 40,
     "Sau buổi duyệt đề tài, thầy hướng dẫn góp ý bốn điểm: báo động ngay trên máy, giải thích lý do rõ ràng, chạy ngầm "
     "không tốn pin, và cho cha mẹ xác nhận đúng hay sai. Nhóm em lấy bốn góp ý này làm khung thiết kế. Cột bên phải là "
     "cách nhóm áp dụng từng điểm."),
    ("Áp dụng: hai tầng", 45,
     "Để báo ngay mà ít tốn pin, nhóm chia hệ thống thành hai tầng. Tầng một là luật nhẹ chạy trên máy trẻ, ba mươi "
     "phút một lần, so với mức thường ngày của chính bé. Tầng hai là tác vụ Python chạy mỗi đêm, lo phần "
     "nặng như dự đoán và chấm bất thường cả ngày. Máy trẻ không phải chạy mô hình, nhóm cũng không cần máy chủ AI chạy "
     "liên tục."),
    ("Áp dụng: giải thích và phản hồi", 40,
     "Với góp ý hai và bốn, mỗi cảnh báo kèm một câu nói rõ vì sao, như ví dụ trên slide. Phụ huynh bấm Đúng là bất thường "
     "thì ngưỡng giữ nguyên. Bấm Được phép thì hệ thống nới ngưỡng cho đúng loại ngày và nhóm ứng dụng đó, tối đa hai "
     "lần, để không bị tắt hẳn cảnh báo."),
    ("Dữ liệu", 35,
     "Trước khi vào kết quả, em xin nói về dữ liệu. Ba bộ công khai đều là người lớn và sinh viên, còn dữ liệu thật chỉ có "
     "một bé. Vì vậy nhóm viết bộ sinh mô phỏng một trăm trẻ trong một năm, dựa trên khảo sát đã công bố và lịch học "
     "Việt Nam. Kết quả sau đây phần lớn là trên mô phỏng."),
    ("Kết quả M1", 45,
     "Với M1, XGBoost sai trung bình ba mươi ba phút, trong khi cách lấy trung bình bảy ngày sai năm mươi hai phút. Khi hệ "
     "thống báo ngày mai bé dễ hết giờ thì đúng chín mươi hai phần trăm. Nhưng nếu mỗi người chỉ có vài ngày dữ liệu như bộ "
     "LSApp, XGBoost còn kém trung bình bảy ngày. Vì vậy hệ thống cần ít nhất bảy ngày mới dự đoán."),
    ("Kết quả M2", 40,
     "Với M2, ở mức từng giờ, z-score so với thói quen của chính bé cho kết quả tốt nhất. Trên máy trẻ nhóm dùng luật vì "
     "nhẹ hơn, mà vẫn bắt được chín mươi chín phần trăm lần dùng khuya, trong khi Autoencoder phức tạp hơn chỉ bắt được bốn mươi hai. Ở mức cả ngày, DBSCAN tốt nhất, hơn Isolation "
     "Forest có ý nghĩa thống kê."),
    ("Đối chiếu góp ý", 45,
     "Quay lại bốn góp ý của thầy. Cảnh báo đến sau trung vị sáu mươi tư phút, thay vì hơn hai ngày. Câu giải thích đúng "
     "loại từ tám mươi tư đến chín mươi chín phần trăm trên mô phỏng. Về pin, nhóm mới đo gián tiếp là thêm khoảng một "
     "phẩy bảy phần trăm số request, chưa đo pin trực tiếp. Và cả bốn mươi ba cảnh báo thật đều được phụ huynh phản hồi."),
    ("Demo", 50, V1["Demo"]),
    ("Kết thúc", 40,
     "Tóm lại, học máy đã chạy mỗi ngày trên KidFun và bốn góp ý đều đã vào sản phẩm. Hạn chế lớn nhất là mới có một trẻ "
     "thật, M1 còn sai gần ba trăm phút và tầng hai báo cả sáu trên sáu ngày. Nhóm sẽ sửa cách tính mức thường ngày, thu "
     "thêm dữ liệu và đo pin. Em cảm ơn thầy cô và mong nhận được góp ý."),
]

SLIDES = [s_cover, s_origin, with_title(s_modules, "Hướng phát triển: thêm học máy với bốn module"), s_advice,
          with_title(s_architecture, "Góp ý 1 và 3: hai tầng để báo ngay, ít tốn pin"), s_explain, s_data,
          with_title(s_m1, "Kết quả M1: sai ít hơn 37% so với trung bình 7 ngày"),
          s_result_m2, s_match, s_demo, s_end,
          s_backup_models, s_backup_privacy]


if __name__ == "__main__":
    build_all(SLIDES, LOI_NOI, OUT, OUT_DOC)
