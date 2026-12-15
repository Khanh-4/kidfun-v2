"""Phụ lục."""

PHU_LUC = [
    ("h1", "PHỤ LỤC"),
    ("h2", "Phụ lục A. Các API mới thêm cho đề tài"),
    ("table", "Các endpoint backend thêm cho đề tài",
     ["Phương thức, đường dẫn", "Xác thực", "Bên gọi", "Chức năng"],
     [
         ["POST /api/child/app-usage/hourly", "Mã thiết bị", "Máy trẻ", "Gửi ô (giờ, ứng dụng) → giây, số lần mở; ghi "
                                                                       "đè theo khoá"],
         ["GET /api/child/behavior-baseline", "Mã thiết bị", "Máy trẻ", "Tải mức thường ngày và ngưỡng cho tầng 1"],
         ["POST /api/child/behavior-alerts", "Mã thiết bị", "Máy trẻ", "Gửi cảnh báo tầng 1; backend dựng câu, đẩy FCM"],
         ["GET /api/cron/thesis-data", "CRON_SECRET", "Tác vụ ban đêm", "Đọc dữ liệu tối thiểu theo trang (không tên, "
                                                                        "email, vị trí)"],
         ["PUT /api/cron/behavior-baselines", "CRON_SECRET", "Tác vụ ban đêm", "Ghi mức thường ngày của từng trẻ"],
         ["POST /api/cron/behavior-results", "CRON_SECRET", "Tác vụ ban đêm", "Ghi dự đoán M1 và cảnh báo M2 tầng 2"],
         ["PUT /api/cron/habit-insights", "CRON_SECRET", "Tác vụ ban đêm", "Ghi nhóm thói quen M3 và gợi ý M4"],
         ["GET /api/profiles/:id/behavior-alerts", "JWT phụ huynh", "Ứng dụng phụ huynh", "Danh sách cảnh báo của trẻ"],
         ["POST /api/behavior-alerts/:id/feedback", "JWT phụ huynh", "Ứng dụng phụ huynh", "Gửi phản hồi đúng/được phép"],
         ["GET /api/profiles/:id/predictions", "JWT phụ huynh", "Ứng dụng phụ huynh", "Thẻ \"Ngày mai\""],
         ["GET /api/profiles/:id/usage-heatmap", "JWT phụ huynh", "Ứng dụng phụ huynh", "Heatmap thứ × giờ 4 tuần"],
         ["GET /api/profiles/:id/habit-insight", "JWT phụ huynh", "Ứng dụng phụ huynh", "Nhóm thói quen và gợi ý"],
     ]),
    ("h2", "Phụ lục B. Phân công công việc"),
    ("table", "Phân công công việc trong nhóm",
     ["Thành viên", "Công việc chính"],
     [
         ["Cao Duy Quốc Khánh (2380601019)", "Thiết kế và cài đặt bộ thu thập, bộ sinh mô phỏng, M1–M4, tầng 1 (Kotlin), "
                                             "tác vụ ban đêm, API backend, ứng dụng phụ huynh; viết kịch bản kiểm thử; "
                                             "sửa lỗi; viết báo cáo"],
         ["Đinh Bùi Tuấn Anh (2380600035)", "Kiểm thử trên điện thoại thật và máy ảo theo các kịch bản 00–18; báo lỗi "
                                            "kèm log; đối chiếu kết quả mong đợi"],
     ]),
]
