"""Kết luận và hướng phát triển."""

KET_LUAN = [
    ("h1", "KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN"),
    ("h2", "1. Kết quả đạt được"),
    ("p", "Đề tài đã đưa học máy vào hệ thống KidFun đang vận hành, chuyển một phần cơ chế từ phản ứng sau sự việc sang "
          "dự báo và cảnh báo sớm. Bốn trong năm mục tiêu đạt được: M1 dự đoán mỗi tối trên production (MAE 32,9 phút trên mô phỏng, giảm 37% "
          "so với MA7; ECE 0,015); M2 hai tầng với câu giải thích tiếng Việt đúng loại 84–99% ở mức giờ; phụ huynh dùng "
          "thật nút phản hồi (43/43) và trên mô phỏng phản hồi giảm 45% số cảnh báo; toàn bộ chuỗi chạy mỗi ngày trên "
          "production. Mục tiêu báo ngay khi dùng máy khuya đạt một phần: tầng 1 báo sau trung vị 64 phút với khoảng "
          "1,7% request thêm, nhưng chưa đo pin trực tiếp. Phần lớn kết quả định lượng mới được kiểm chứng trên mô phỏng."),
    ("p", "Về mặt kỹ thuật, đóng góp có giá trị nhất của đề tài không nằm ở một mô hình cụ thể mà ở cách làm: đánh giá "
          "mọi mô hình so với mô hình cơ sở bằng kiểm định thống kê, sửa nhãn trước khi đổi mô hình, và chọn kiến trúc "
          "theo ràng buộc thật của hệ thống (serverless, pin, độ trễ). Nhờ vậy, đề tài chỉ ra được cả trường hợp mô "
          "hình phức tạp không đáng dùng (chuỗi quá ngắn) và trường hợp đơn giản tốt hơn (z-score theo ngữ cảnh ở mức "
          "giờ)."),
    ("h2", "2. Hạn chế"),
    ("bullets", [
        "Thiếu dữ liệu thật về trẻ em: phần lớn kết luận định lượng dựa trên dữ liệu mô phỏng do nhóm thiết kế, chỉ có "
        "một trẻ thật với 20 ngày dữ liệu.",
        "Chưa đo mức tiêu thụ pin trực tiếp và chưa đo độ trễ trên nhiều dòng máy.",
        "Tầng 2 báo nhầm cả 6/6 ngày trên dữ liệu thật vì mức thường ngày bị kéo lệch bởi các ngày máy offline.",
        "Chưa có khảo sát phụ huynh về độ hữu ích của cảnh báo và gợi ý.",
    ]),
    ("h2", "3. Hướng phát triển"),
    ("bullets", [
        "Loại các ngày máy offline khỏi mức thường ngày của tầng 2.",
        "Huấn luyện lại M1 và M2 trên dữ liệu thật khi đủ số trẻ (ít nhất 6 trẻ để chạy kiểm định theo trẻ), giữ dữ "
        "liệu mô phỏng làm dữ liệu khởi động cho trẻ mới.",
        "Đưa phản hồi \"Đúng là bất thường\" vào dữ liệu cho tác vụ ban đêm để làm nhãn dương, tiến tới học ngưỡng thay "
        "cho chọn bằng tay.",
        "Đo pin 24 giờ và độ trễ trên ít nhất hai dòng máy theo kịch bản 14; khảo sát phụ huynh.",
        "Chuyển tác vụ ban đêm sang lịch chạy đúng giờ (ví dụ Vercel Schedules) để bỏ phần trễ 7,8 giờ của GitHub "
        "Actions.",
    ]),
]
