"""Chương 4 — Thiết kế hệ thống và tích hợp vào KidFun."""

CHUONG_4 = [
    ("h1", "THIẾT KẾ HỆ THỐNG VÀ TÍCH HỢP VÀO KIDFUN"),
    ("h2", "Ràng buộc thiết kế"),
    ("p", "Kiến trúc của đề tài được quyết định bởi bốn ràng buộc, không phải bởi lựa chọn mô hình:"),
    ("bullets", [
        "Backend chạy serverless trên Vercel: mỗi request là một lần gọi hàm ngắn, không có tiến trình chạy liên tục để "
        "nhận luồng dữ liệu và chấm điểm theo thời gian thực. Một máy chủ AI riêng chạy 24/7 thì tốn chi phí và ngoài "
        "quy mô đồ án.",
        "Điện thoại của trẻ: pin và mạng có hạn; Android dời hoặc gộp tác vụ nền khi máy ngủ [35]; không thể chạy mô "
        "hình nặng thường xuyên.",
        "Độ trễ: cảnh báo dùng máy lúc khuya chỉ có ích nếu đến trong đêm đó, không phải sáng hôm sau.",
        "Quyền riêng tư: phần tính toán học máy chỉ được thấy dữ liệu tối thiểu.",
    ]),
    ("h2", "Kiến trúc hai tầng"),
    ("p", "Từ các ràng buộc trên, phát hiện bất thường được chia hai tầng (Hình 4.1). Tầng 1 chạy ngay trên máy trẻ bằng "
          "các luật rất nhẹ, so với \"mức thường ngày\" của chính trẻ do server tính sẵn và gửi xuống mỗi ngày. Tầng 2 "
          "là một tác vụ Python chạy theo lô mỗi đêm trên GitHub Actions: tính mức thường ngày cho tầng 1, dự đoán M1, "
          "chấm bất thường mức ngày của M2, tính nhóm thói quen M3 và gợi ý M4, rồi ghi kết quả qua API của backend. "
          "Backend chỉ làm việc nhẹ: nhận dữ liệu, lưu, dựng câu thông báo, đẩy FCM, trả dữ liệu cho ứng dụng phụ "
          "huynh."),
    ("fig", "kien_truc.png", "Kiến trúc hai tầng tích hợp vào KidFun", 15.5),
    ("h2", "Tầng 1: luật trên máy trẻ"),
    ("h3", "Luật và mức thường ngày"),
    ("p", "Tầng 1 có hai luật, viết bản tham chiếu bằng Python (ml/tier1/rules.py) rồi chuyển sang Kotlin "
          "(Tier1Rules.kt):"),
    ("bullets", [
        "Khuya: trong khung 22:00–06:00, trẻ dùng ít nhất 10 phút trong một giờ, và mức thường ngày của trẻ ở giờ đó "
        "không quá 3 phút (tức trẻ thường không dùng máy giờ đó).",
        "Tăng đột biến: phút dùng của một nhóm ứng dụng trong một giờ ít nhất gấp 3 lần mức thường ngày của cùng giờ, "
        "cùng loại ngày, cùng nhóm ứng dụng, và ít nhất 20 phút. Ngưỡng 20 phút chặn trường hợp mức thường ngày gần 0.",
    ]),
    ("p", "Điều kiện \"trẻ thường không dùng máy giờ đó\" của luật khuya được thêm sau thực nghiệm ở chương 5: với khung "
          "22 giờ cố định, 92% cảnh báo là báo nhầm, chủ yếu ở trẻ 11–17 tuổi quen đi ngủ lúc 23 giờ. Mức thường ngày "
          "là một tệp JSON server tính mỗi đêm cho từng trẻ, gồm trung bình và độ lệch chuẩn số phút theo (loại ngày, "
          "giờ, nhóm ứng dụng) trong 28 ngày, bảng nhóm ứng dụng, loại ngày theo lịch Việt Nam của hôm qua, hôm nay, "
          "ngày mai và các ngưỡng đã được nới theo phản hồi. Kích thước trung vị 9,1 KB, lớn nhất 16 KB, đủ nhỏ để tải "
          "mỗi ngày."),
    ("h3", "Cài đặt trên Android"),
    ("bullets", [
        "Tầng 1 chạy ngay sau mỗi lần HourlyUsageWorker thu thập xong (30 phút một lần), không tạo worker mới, nên không "
        "thêm lần đánh thức máy nào.",
        "Tier1Client tải mức thường ngày, làm mới mỗi 6 giờ và lưu lại để dùng khi mất mạng.",
        "Mỗi lần chạy, luật xét giờ hiện tại và 2 giờ trước đó (LOOKBACK_HOURS = 2), để một giờ bị Android dời worker "
        "vẫn được xét. Cảnh báo đã gửi được nhớ 48 giờ để không gửi trùng.",
        "Khi vượt ngưỡng, máy gửi POST /api/child/behavior-alerts; backend dựng câu tiếng Việt và đẩy FCM cho phụ "
        "huynh.",
        "Khi server chưa có mức thường ngày (trẻ mới, dưới 7 ngày dữ liệu): chỉ dùng luật khuya và chỉ trong 0h–5h sáng "
        "(chế độ AFTER_MIDNIGHT); không dùng luật đột biến vì so với mức 0 thì giờ nào trên 20 phút cũng bị báo; không "
        "báo lúc 22–23 giờ để tránh lặp lại tỷ lệ báo nhầm 92%.",
    ]),
    ("p", "Để bản Kotlin không lệch khỏi bản Python, hai bản chạy chung một bộ ca kiểm thử (tier1_test_vectors.json). "
          "Một test phía Python còn kiểm tra bản sao của tệp này trong mã Android luôn giống hệt bản gốc, nên mọi thay "
          "đổi luật đều phải cập nhật cả hai phía."),
    ("h2", "Tầng 2: tác vụ ban đêm"),
    ("p", "Tác vụ ban đêm (.github/workflows/thesis-nightly.yml) được hẹn lúc 21:05 giờ Việt Nam mỗi ngày. Các bước:"),
    ("table", "Các bước của tác vụ ban đêm",
     ["Bước", "Module Python", "Việc làm", "Điều kiện dữ liệu"],
     [
         ["1. Tải dữ liệu", "jobs.load", "Gọi GET /api/cron/thesis-data theo trang (10 trẻ/trang)", "—"],
         ["2. Mức thường ngày", "jobs.baseline", "Tính mức thường ngày 28 ngày, áp các lần nới ngưỡng theo phản hồi, "
                                                 "ghi qua PUT /api/cron/behavior-baselines", "≥ 7 ngày"],
         ["3. Dự đoán", "jobs.predict", "M1: số phút và xác suất dùng hết giờ ngày mai, lý do từ SHAP", "≥ 7 ngày"],
         ["4. Bất thường", "jobs.anomaly", "M2 tầng 2: DBSCAN chấm ngày hôm qua", "≥ 14 ngày"],
         ["5. Thói quen, gợi ý", "jobs.insights", "M3 nhóm thói quen, M4 gợi ý, ghi HabitInsight", "≥ 7 ngày trong 28 "
                                                                                              "ngày; K-Means cần ≥ 6 "
                                                                                              "trẻ"],
     ]),
    ("bullets", [
        "GitHub Actions thường chạy lịch hẹn trễ [37]; đo được trễ từ 2,4 tới 22,3 giờ (chương 6). Vì vậy mọi bước "
        "tính \"ngày tác vụ\" bằng giờ Việt Nam lùi 12 giờ: chạy trước 12:00 trưa hôm sau vẫn tính đúng cho ngày trước.",
        "Mỗi lần chạy ghi đè theo (trẻ, ngày), nên chạy lại trong ngày an toàn và cảnh báo không bị gửi trùng.",
        "Gói mô hình M1 và M2 được huấn luyện một lần trên dữ liệu mô phỏng, lưu trong kho mã cùng mã phiên bản "
        "(xgb_rel+xgb_hit_platt@2026-11-16); mọi dòng kết quả ghi vào CSDL đều mang mã phiên bản này để truy được "
        "nguồn.",
        "Môi trường chạy chỉ cài pandas, numpy, scikit-learn, xgboost; không cài matplotlib hay PyTorch để tác vụ khởi "
        "động nhanh.",
        "Có kịch bản kiểm thử đầu cuối (ml/e2e/run_local.sh) dựng CSDL test, nạp dữ liệu mô phỏng, chạy toàn bộ tác vụ "
        "và kiểm tra kết quả, không đụng production.",
    ]),
    ("p", "M1 chỉ tạo cảnh báo gửi phụ huynh khi xác suất dùng hết giờ ngày mai từ 0,8 trở lên và trẻ có ít nhất 7 ngày "
          "dữ liệu; dưới mức đó dự đoán vẫn hiển thị trong tab AI Insights nhưng không gửi thông báo."),
    ("h2", "Cơ sở dữ liệu và API"),
    ("p", "Đề tài thêm năm bảng: AppUsageHourly (máy trẻ ghi), BehaviorBaseline (mức thường ngày, tác vụ ghi, máy "
          "trẻ đọc), BehaviorAlert (cảnh báo của cả hai tầng kèm câu giải thích và phản hồi), UsagePrediction (dự đoán "
          "M1 kèm phiên bản mô hình) và HabitInsight (nhóm thói quen, gợi ý). "
          "Các endpoint mới chia ba nhóm theo cách xác thực: /api/child/* cho máy trẻ (xác thực bằng mã thiết bị như các "
          "API sẵn có), /api/cron/* cho tác vụ ban đêm (khoá bí mật CRON_SECRET), và /api/profiles/:id/* cùng "
          "/api/behavior-alerts/:id/feedback cho ứng dụng phụ huynh (JWT, kiểm tra hồ sơ thuộc phụ huynh). Danh sách đầy "
          "đủ ở Phụ lục A. Endpoint dữ liệu cho tác vụ ban đêm chỉ trả các cột cần thiết; nếu khoá bí mật bị lộ, người "
          "khác cũng chỉ đọc được dữ liệu đã bỏ tên, email và vị trí, không phải toàn bộ CSDL."),
    ("h2", "Câu giải thích cho phụ huynh"),
    ("p", "Mọi cảnh báo đều kèm một câu tiếng Việt. Câu được chọn từ mẫu theo loại bất thường, điền bằng một hoặc hai "
          "đặc trưng lệch nhiều nhất (theo z-score hoặc tỷ lệ so với mức thường ngày), hoặc đặc trưng có giá trị SHAP "
          "lớn nhất với M1. Quy tắc viết câu: làm tròn số dễ đọc (\"gấp 3 lần\", không \"gấp 2,87 lần\"); không nêu "
          "điểm số, z-score hay tên đặc trưng kỹ thuật; dùng tên ứng dụng thay cho mã gói."),
    ("table", "Mẫu câu giải thích và ví dụ sinh ra",
     ["Loại", "Ví dụ câu"],
     [
         ["Dùng khuya", "\"Bé chơi game lúc 3h trong 38 phút — giờ này bé thường đã ngủ.\""],
         ["Tăng đột biến", "\"Bé chơi game buổi tối tăng gấp 3 lần so với bình thường (65 phút, thường khoảng 20 "
                           "phút).\""],
         ["Ứng dụng mới", "\"Bé dùng một ứng dụng mới: Game lạ 1, 45 phút hôm nay.\""],
         ["Cả ngày", "\"Hôm nay bé dùng máy 1 giờ 20 phút, gấp 2 lần một ngày đi học bình thường (khoảng 37 phút).\""],
         ["Nội dung", "\"Hôm nay bé xem 3 video có thể không phù hợp với lứa tuổi.\""],
         ["Dự đoán (M1)", "\"Ngày mai (thứ Sáu) bé có khả năng dùng hết giới hạn 1 giờ (khoảng 80%). Lý do chính: "
                          "giới hạn ngày mai thấp so với thói quen của bé.\""],
     ]),
    ("h2", "Vòng phản hồi của phụ huynh"),
    ("p", "Mỗi cảnh báo trong ứng dụng phụ huynh có hai lựa chọn: \"Đúng là bất thường\" (CONFIRMED) và \"Được phép\" "
          "kèm lý do: cuối tuần, ngày lễ hoặc lý do khác (ALLOWED_WEEKEND, ALLOWED_HOLIDAY, ALLOWED_OTHER). Tác động:"),
    ("bullets", [
        "\"Đúng là bất thường\": giữ nguyên ngưỡng; phản hồi trở thành nhãn dương cho đánh giá và huấn luyện lại sau "
        "này.",
        "\"Được phép\": từ đêm sau, tác vụ ban đêm nới ngưỡng của đúng luật, đúng loại ngày và đúng nhóm ứng dụng của "
        "cảnh báo đó (tăng đột biến: tỷ lệ × 1,25; khuya: ngưỡng phút × 1,5), tối đa 2 lần cho mỗi tổ hợp. Mức nới được "
        "tính lại từ đầu mỗi đêm theo toàn bộ lịch sử phản hồi, nên không cần lưu trạng thái riêng.",
    ]),
    ("p", "Giới hạn 2 lần nới là có chủ đích: vài lần phụ huynh bấm nhầm không làm ngưỡng nới quá đà, và hệ thống không "
          "thể bị \"dạy\" để không bao giờ báo nữa. Nới theo tổ hợp (loại ngày, nhóm ứng dụng) giúp phản hồi \"cuối tuần "
          "cho bé chơi game nhiều\" không làm mất cảnh báo game vào ngày đi học."),
    ("h2", "Ứng dụng phụ huynh"),
    ("bullets", [
        "Thông báo cảnh báo hành vi qua FCM, hiện ngay câu giải thích; chạm vào thông báo mở đúng cảnh báo đó.",
        "Màn danh sách cảnh báo của từng trẻ với hai nút phản hồi; cảnh báo đã phản hồi hiện trạng thái đã chọn.",
        "Tab AI Insights: thẻ \"Ngày mai\" (số phút dự đoán, khả năng dùng hết giờ, lý do chính), heatmap thói quen "
        "thứ × giờ 4 tuần gần nhất, mục \"Thói quen & gợi ý\" có ghi nguồn (ví dụ WHO), trạng thái \"cần thêm N ngày "
        "dữ liệu\" khi trẻ chưa đủ 7 ngày, và ô nhập ngày sinh của bé để mô hình biết nhóm tuổi.",
        "Nguyên tắc: AI chỉ dự báo và gợi ý; mọi thay đổi giới hạn vẫn do phụ huynh quyết định và thao tác.",
    ]),
]
