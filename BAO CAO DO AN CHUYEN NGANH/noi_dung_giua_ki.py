"""Nội dung báo cáo giữa kì (dữ liệu thuần, bao_cao_giua_ki.py dựng thành Word/PDF).

Mỗi khối là một tuple:
  ("h1", tiêu đề chương)        ("h2", tiêu đề mục)       ("p", đoạn văn)
  ("bullets", [dòng, ...])      ("table", chú thích, [tiêu đề cột], [[ô, ...], ...])
  ("fig", tên file trong hinh_giua_ki/ hoặc đường dẫn tương đối repo, chú thích, rộng cm)
  ("note", đoạn in nghiêng)
Số liệu lấy từ docs/thesis/01–10 và ml/reports/ (bản ngày 29/11/2026).
"""

NGAY_BAO_CAO = "04/12/2026"

CHUONG_1 = [
    ("h1", "GIỚI THIỆU ĐỀ TÀI"),
    ("h2", "Bối cảnh và vấn đề"),
    ("p", "KidFun V2 là hệ thống quản lý thời gian sử dụng thiết bị cho trẻ em do nhóm xây dựng ở Đồ án cơ sở, "
          "đang vận hành trên Vercel (backend Node.js) và Supabase PostgreSQL, gồm một ứng dụng Flutter cho phụ "
          "huynh và một ứng dụng Android cho trẻ. Phụ huynh đặt giới hạn thời gian theo từng ngày trong tuần, chặn "
          "ứng dụng và website, theo dõi vị trí và nội dung YouTube trẻ xem."),
    ("p", "Các cơ chế này đều mang tính phản ứng: hệ thống chỉ khoá máy hoặc gửi cảnh báo sau khi trẻ đã dùng hết "
          "giới hạn, và phụ huynh chỉ thấy thói quen bất thường của con khi tự mở báo cáo ra xem. Trong khi đó, hành "
          "vi dùng máy của trẻ có chu kỳ rõ: ngày đi học khác cuối tuần, mùa thi khác kỳ nghỉ. Một khảo sát 1.802 trẻ "
          "3–12 tuổi ở bốn thành phố lớn của Việt Nam cho thấy tỷ lệ trẻ dùng thiết bị 3–4 giờ/ngày khoảng 1% vào "
          "ngày thường nhưng lên 7–9% vào cuối tuần và ngày lễ [10]. Tính chu kỳ này làm cho việc dự báo trở nên "
          "khả thi."),
    ("p", "Đề tài đặt mục tiêu chuyển KidFun từ phản ứng sau sự việc sang dự báo và cảnh báo sớm: dữ liệu hành vi "
          "→ mô hình học máy → cảnh báo và gợi ý có giải thích cho phụ huynh."),
    ("h2", "Mục tiêu"),
    ("bullets", [
        "Dự đoán trước một ngày số phút trẻ sẽ dùng máy và khả năng trẻ dùng hết giới hạn phụ huynh đặt.",
        "Tự phát hiện thay đổi bất thường trong thói quen dùng máy, kèm câu giải thích dễ hiểu.",
        "Báo ngay khi trẻ dùng máy lúc khuya mà không làm ứng dụng của trẻ tốn pin.",
        "Học từ xác nhận đúng/sai của phụ huynh để giảm báo nhầm.",
    ]),
    ("h2", "Câu hỏi nghiên cứu"),
    ("table", "Năm câu hỏi nghiên cứu và trạng thái trả lời ở thời điểm giữa kì",
     ["RQ", "Câu hỏi", "Trạng thái"],
     [
         ["RQ1", "Mô hình nào dự đoán tổng thời gian ngày mai tốt nhất (mô hình cơ sở, XGBoost, Prophet, LSTM)? "
                 "Mô hình phức tạp có thật sự hơn mô hình cơ sở khi dữ liệu ngắn?",
          "Đã trả lời trên dữ liệu mô phỏng và 3 bộ công khai, có kiểm định thống kê"],
         ["RQ2", "Xác suất cảnh báo trước một ngày có đủ tin cậy (phân biệt tốt, hiệu chỉnh tốt) không?",
          "Đã trả lời trên dữ liệu mô phỏng"],
         ["RQ3", "Isolation Forest, DBSCAN, Autoencoder bắt được kiểu bất thường nào, precision/recall bao nhiêu?",
          "Đã trả lời trên dữ liệu mô phỏng có nhãn"],
         ["RQ4", "Tầng 1 trên máy báo nhanh hơn chấm theo lô bao nhiêu và tốn thêm bao nhiêu pin?",
          "Đã có kịch bản đo, chưa có số đo máy thật"],
         ["RQ5", "Phản hồi đúng/sai của phụ huynh giảm báo nhầm bao nhiêu mà vẫn giữ recall?",
          "Đã trả lời bằng phụ huynh mô phỏng; chờ phản hồi thật"],
     ]),
    ("h2", "Bốn module"),
    ("table", "Bốn module của đề tài",
     ["Module", "Nội dung", "Mức đầu tư"],
     [
         ["M1 — Dự đoán", "Số phút dùng máy ngày mai và xác suất dùng hết giờ; lý do chính lấy từ SHAP",
          "Trọng tâm"],
         ["M2 — Bất thường", "Tầng 1: luật nhẹ trên máy trẻ (Kotlin). Tầng 2: học máy theo lô trên server",
          "Trọng tâm"],
         ["M3 — Khai phá mẫu", "Heatmap thứ × giờ, nhóm thói quen bằng K-Means", "Gọn"],
         ["M4 — Gợi ý", "Hệ luật gợi ý chỉnh giới hạn, chế độ giảm dần, có dẫn nguồn WHO", "Gọn"],
     ]),
    ("h2", "Cập nhật theo góp ý của giảng viên hướng dẫn"),
    ("p", "Sau buổi duyệt đề tài, giảng viên hướng dẫn góp ý bốn điểm. Cả bốn đã được đưa vào thiết kế ở bản mô tả "
          "đề tài 2.1 (16/10/2026) và đều đã có phần cài đặt chạy được:"),
    ("table", "Bốn góp ý của giảng viên hướng dẫn và cách đã thực hiện",
     ["Góp ý", "Cách thực hiện", "Hiện trạng"],
     [
         ["Báo động ngay lập tức, xử lý trên máy",
          "M2 chia hai tầng; tầng 1 chạy trên máy trẻ, so với mức thường ngày do server tính sẵn",
          "Đã chạy trên app trẻ (Tier1Rules.kt), cùng bộ ca kiểm thử với bản Python"],
         ["Giải thích lý do rõ ràng",
          "Mọi cảnh báo kèm một câu tiếng Việt sinh từ đặc trưng lệch nhiều nhất hoặc SHAP",
          "Đã chạy; đúng loại bất thường 84–99% ở mức giờ"],
         ["Chạy ngầm không tốn pin",
          "Gom dữ liệu theo giờ, gửi theo đợt bằng WorkManager 30 phút/lần; tầng 1 dùng lại lần chạy đó",
          "Đã chạy; chờ số đo pin máy thật"],
         ["Cha mẹ xác nhận đúng/sai",
          "Nút \"Đúng là bất thường\" / \"Được phép\"; phản hồi nới ngưỡng riêng của từng trẻ",
          "Đã chạy trên app phụ huynh; đã đánh giá bằng mô phỏng"],
     ]),
    ("h2", "Phạm vi"),
    ("bullets", [
        "Trong phạm vi: Android; 4 module; thu thập theo giờ gửi theo đợt; tầng 1 trên máy; tầng 2 theo lô; câu "
        "giải thích cho mọi cảnh báo; nút đúng/sai; tab AI Insights trong app phụ huynh.",
        "Ngoài phạm vi: iOS, chạy mô hình học máy trên điện thoại, xử lý thời gian thực qua socket, frontend web.",
    ]),
]

CHUONG_2 = [
    ("h1", "CƠ SỞ LÝ THUYẾT VÀ PHƯƠNG PHÁP ĐÁNH GIÁ"),
    ("p", "Chương này tóm tắt các phương pháp đã dùng. Phần trình bày đầy đủ sẽ có ở báo cáo cuối kì."),
    ("h2", "Dự báo chuỗi thời gian (M1)"),
    ("bullets", [
        "Mô hình cơ sở: naive (bằng ngày gần nhất), seasonal naive (bằng cùng thứ tuần trước), MA7 (trung bình "
        "7 ngày gần nhất). Đây là mốc mà mô hình phức tạp phải vượt.",
        "XGBoost [11]: cây tăng cường độ dốc trên bảng đặc trưng. Dùng một mô hình chung cho mọi trẻ, với đặc trưng "
        "tương đối so với mức thường ngày của chính trẻ, để trẻ mới ít lịch sử vẫn dự đoán được.",
        "Prophet [12]: mỗi trẻ một mô hình cộng tính gồm xu hướng, chu kỳ tuần và biến ngày lễ Việt Nam.",
        "LSTM [13]: mạng hồi quy đọc chuỗi 14 ngày gần nhất.",
    ]),
    ("h2", "Phát hiện bất thường (M2)"),
    ("bullets", [
        "Isolation Forest [14]: điểm bất thường là độ sâu trung bình để cô lập một điểm trong rừng cây ngẫu nhiên.",
        "DBSCAN [15]: phân cụm theo mật độ; điểm nhiễu (không thuộc cụm nào) bị coi là bất thường.",
        "Autoencoder: mạng nén rồi tái tạo vector đặc trưng; sai số tái tạo lớn là bất thường.",
        "z-score theo ngữ cảnh: so phút dùng của một giờ với trung bình và độ lệch chuẩn của cùng giờ, cùng loại "
        "ngày (đi học, cuối tuần, nghỉ) trong 28 ngày của chính trẻ.",
    ]),
    ("h2", "Hiệu chỉnh xác suất và giải thích"),
    ("bullets", [
        "Hiệu chỉnh xác suất: isotonic và Platt (hồi quy logistic trên điểm của mô hình), để \"70%\" thì thực tế "
        "xảy ra khoảng 70%. Đo bằng Brier score và ECE (sai số hiệu chỉnh kỳ vọng).",
        "SHAP [17]: phân rã dự đoán của XGBoost thành đóng góp của từng đặc trưng; đặc trưng đóng góp lớn nhất được "
        "dùng làm \"lý do chính\" trong câu cảnh báo.",
    ]),
    ("h2", "Giao thức đánh giá"),
    ("bullets", [
        "Walk-forward theo tuần: với mỗi tuần kiểm tra, huấn luyện trên mọi ngày trước tuần đó rồi dự đoán các ngày "
        "trong tuần. Chỉ chấm dòng có ít nhất 7 ngày lịch sử.",
        "Chỉ số: MAE, WAPE cho số phút; ROC-AUC, Brier, ECE cho xác suất; PR-AUC, precision, recall, F1 cho bất "
        "thường (dữ liệu lệch lớp nên dùng PR-AUC thay cho ROC-AUC).",
        "Kiểm định: Wilcoxon cặp trên MAE theo từng người, hiệu chỉnh Holm cho nhiều phép so sánh; khoảng tin cậy "
        "95% bằng bootstrap lấy lại theo nguyên người (các ngày của cùng một người phụ thuộc nhau).",
    ]),
]

CHUONG_3 = [
    ("h1", "DỮ LIỆU"),
    ("h2", "Bộ thu thập dữ liệu theo giờ trên app trẻ"),
    ("p", "Trước đồ án, KidFun chỉ lưu tổng thời gian theo ngày của từng ứng dụng (bảng AppUsageLog), nên không biết "
          "trẻ dùng ứng dụng nào vào lúc nào và không thể phát hiện việc dùng máy lúc khuya. Tuần 1 nhóm bổ sung bộ thu "
          "thập theo giờ, triển khai lên production ngay để tích luỹ dữ liệu thật càng sớm càng tốt:"),
    ("bullets", [
        "Nguồn: chuỗi sự kiện UsageStatsManager.queryEvents [6] của Android, ghép thành các khoảng ứng dụng ở tiền "
        "cảnh, ngắt khi tắt màn hình hoặc tắt máy, cắt theo ranh giới giờ rồi cộng dồn thành (giờ, ứng dụng) → số "
        "giây, số lần mở.",
        "Lịch chạy: WorkManager [18] viết bằng Kotlin, 30 phút/lần, chỉ chạy khi có mạng; không khởi động thêm "
        "Flutter engine nên nhẹ pin.",
        "Gửi giá trị tuyệt đối của từng ô (giờ, ứng dụng), server ghi đè: gửi trùng hay gửi lại sau mất mạng đều cho "
        "kết quả đúng.",
        "Bảng mới AppUsageHourly lưu mốc giờ dạng UTC tuyệt đối để tránh lệch 7 giờ khi đổi múi giờ; API "
        "POST /api/child/app-usage/hourly kiểm tra đầu vào chặt chẽ.",
    ]),
    ("p", "Từ 05/11/2026 production đã có dữ liệu theo giờ của 9 trẻ. Nhật ký YouTube trên máy trẻ (tiêu đề, kênh, "
          "thời điểm xem) được hoàn thiện ở tuần 6–7 để làm nguồn cho M3/M4 và màn phụ huynh (xem chương 6)."),
    ("h2", "Bộ dữ liệu công khai"),
    ("p", "Không có bộ dữ liệu công khai nào về trẻ em tải được (ABCD-EARS phải xin quyền). Nhóm dùng các bộ dữ liệu "
          "của người lớn và sinh viên để kiểm chứng phương pháp, và nêu rõ khác biệt hành vi là một hạn chế."),
    ("table", "Các bộ dữ liệu công khai đã khảo sát",
     ["Bộ dữ liệu", "Quy mô", "Phát hiện khi khảo sát (EDA)", "Dùng cho"],
     [
         ["LSApp [1]", "292 người, 3,66 triệu sự kiện, 8 tháng",
          "Mỗi người trung vị chỉ 5 ngày; không có chu kỳ tuần (cuối tuần +1%); không rõ múi giờ", "M1"],
         ["StudentLife [2]", "48 sinh viên, 10 tuần",
          "Ảnh chụp ứng dụng đang chạy 20 phút/lần, không phải số phút thật; trung vị 60 ngày/người; chu kỳ tuần "
          "yếu (tự tương quan trễ 7 ngày 0,16); đi ngủ trung vị 01:48", "M1"],
         ["LiveLab", "34 người, 9.014 người-ngày", "Trung vị 294 ngày/người, chuỗi dài nhất trong các bộ", "M1"],
         ["Tsinghua App Usage [3]", "1.000 người, 1 tuần", "Chỉ 1 tuần/người, là lưu lượng mạng, không có thời "
          "lượng dùng ứng dụng", "Loại"],
     ]),
    ("p", "Kết quả EDA quan trọng nhất: trên cả LSApp và StudentLife, mô hình cơ sở MA7 tốt hơn seasonal naive, và "
          "chu kỳ tuần ở người lớn rất yếu. Vì vậy chu kỳ tuần và lịch học phải đến từ bộ sinh mô phỏng (hiệu chỉnh "
          "theo khảo sát trẻ em) và dữ liệu thật KidFun."),
    ("fig", "ml/reports/studentlife_heatmap_weekday_hour.png",
     "Heatmap thứ × giờ của StudentLife (chỉ số hoạt động theo giờ địa phương)", 13),
    ("h2", "Bộ sinh dữ liệu mô phỏng"),
    ("p", "Để bù lượng dữ liệu trẻ em còn ít và có nhãn bất thường cho M2, nhóm xây dựng bộ sinh dữ liệu mô phỏng "
          "(ml/simulator/), xuất đúng định dạng các bảng của KidFun để cùng một mã tính đặc trưng chạy được trên cả "
          "dữ liệu mô phỏng và dữ liệu thật:"),
    ("bullets", [
        "100 trẻ × 365 ngày (01/09/2025 – 31/08/2026), 4 nhóm tuổi 3–5, 6–10, 11–14, 15–17.",
        "Lịch năm học, mùa thi, Tết, nghỉ hè của Việt Nam; mức dùng trung bình hiệu chỉnh theo các khảo sát [7]–[10].",
        "Phản ứng với giới hạn của phụ huynh: gần hết giờ thì xin thêm, phụ huynh duyệt hoặc từ chối; hết giờ thì "
        "máy bị chặn.",
        "Năm loại bất thường cài sẵn kèm nhãn: dùng khuya, tăng đột biến buổi tối, ứng dụng lạ, cả ngày dùng gấp "
        "nhiều lần, xem video nguy hiểm. Từ tuần 6 sinh thêm sự kiện ra/vào vùng an toàn.",
    ]),
    ("h2", "Bộ đặc trưng"),
    ("p", "M1 chạy lúc 21:00 giờ Việt Nam ngày t để dự đoán ngày t+1, nên mọi đặc trưng chỉ dùng dữ liệu trước 21:00 "
          "(kể cả khi tạo tập huấn luyện), tránh để mô hình nhìn thấy dữ liệu mà lúc chạy thật chưa có."),
    ("table", "Chín nhóm đặc trưng của M1",
     ["Nhóm", "Ví dụ đặc trưng", "Nguồn"],
     [
         ["A. Lịch sử", "Phút ngày t−1, t−7; trung bình, độ lệch 7/14 ngày; phút đến 21:00 hôm nay", "AppUsageHourly"],
         ["B. Lịch", "Thứ (dạng sin/cos), cuối tuần, ngày lễ, ngày đi học, mùa thi, nghỉ hè", "Lịch năm học VN"],
         ["C. Giới hạn", "Giới hạn ngày mai, tỷ lệ so với thói quen, đang giảm dần", "TimeLimit"],
         ["D. Thương lượng", "Số lần, số phút xin thêm giờ 7 ngày; tỷ lệ được duyệt", "TimeExtensionRequest"],
         ["E. Cơ cấu ứng dụng", "Tỷ trọng video, game, mạng xã hội, học tập", "AppUsageHourly"],
         ["F. Khuya", "Phút dùng 22:00–06:00, số đêm thức khuya", "AppUsageHourly"],
         ["G. Giấc ngủ (xấp xỉ)", "Giờ dùng máy cuối cùng, khoảng nghỉ dài nhất trong đêm", "AppUsageHourly"],
         ["H. Nội dung", "Mức nguy hiểm trung bình của video YouTube", "YouTubeLog"],
         ["I. Vị trí", "Phút ở ngoài vùng an toàn", "GeofenceEvent"],
     ]),
    ("p", "M2 dùng đặc trưng theo giờ (phút theo nhóm ứng dụng, số lần mở, z-score so với cùng giờ cùng loại ngày, "
          "giờ khuya, ứng dụng mới) và theo ngày (tổng phút, tỷ lệ so với ngày thường, độ lệch cơ cấu ứng dụng, "
          "video nguy hiểm, số lần xin thêm giờ)."),
]

CHUONG_4 = [
    ("h1", "KIẾN TRÚC VÀ TÍCH HỢP VÀO KIDFUN"),
    ("h2", "Kiến trúc hai tầng"),
    ("p", "Hạ tầng serverless của KidFun (Vercel) không duy trì tiến trình chạy liên tục, nên đề tài không dựng máy "
          "chủ AI thường trực. Hệ thống phát hiện chia hai tầng (Hình 4.1):"),
    ("bullets", [
        "Tầng 1 trên máy trẻ: chạy ngay sau mỗi lần bộ thu thập theo giờ chạy (30 phút/lần), so với mức thường ngày "
        "server gửi xuống (JSON trung vị 9,1 KB), không thêm lần đánh thức máy nào. Khi vượt ngưỡng, máy gửi cảnh "
        "báo lên backend, backend dựng câu tiếng Việt và đẩy FCM cho phụ huynh.",
        "Tầng 2 trên server: tác vụ Python chạy mỗi đêm trên GitHub Actions, tính mức thường ngày cho tầng 1, dự đoán "
        "M1, chấm bất thường M2 mức ngày, tính nhóm thói quen M3 và gợi ý M4 rồi ghi kết quả qua API.",
    ]),
    ("fig", "kien_truc.png", "Kiến trúc hai tầng tích hợp vào KidFun", 15.5),
    ("h2", "Tác vụ ban đêm"),
    ("bullets", [
        "Chạy lúc 21:05 giờ Việt Nam. GitHub thường chạy cron trễ (đo được trễ tới 6–9 giờ), nên mọi bước tính "
        "\"ngày tác vụ\" bằng giờ Việt Nam lùi 12 giờ, chạy trễ vẫn tính đúng ngày.",
        "Không kết nối thẳng cơ sở dữ liệu: chỉ gọi các endpoint /api/cron/* bảo vệ bằng khoá bí mật; API chỉ trả "
        "các cột cần thiết, không có tên, email hay vị trí của trẻ.",
        "Ngưỡng dữ liệu: mức thường ngày và M1 cần ≥ 7 ngày; M2 mức ngày cần ≥ 14 ngày; K-Means chỉ chạy khi có "
        "≥ 6 trẻ đủ dữ liệu.",
        "Chạy lại trong ngày an toàn (ghi đè theo trẻ và ngày, cảnh báo không gửi trùng); có kịch bản kiểm thử đầu "
        "cuối trên cơ sở dữ liệu test, không đụng production.",
    ]),
    ("table", "Các bảng mới thêm vào KidFun cho đề tài",
     ["Bảng", "Ai ghi", "Ai đọc"],
     [
         ["AppUsageHourly", "Máy trẻ", "Tác vụ ban đêm, heatmap"],
         ["BehaviorBaseline", "Tác vụ ban đêm", "Máy trẻ (tầng 1)"],
         ["BehaviorAlert", "Máy trẻ (tầng 1), tác vụ (M1, tầng 2)", "App phụ huynh; phản hồi quay về tác vụ"],
         ["UsagePrediction", "Tác vụ (M1)", "App phụ huynh — thẻ dự đoán"],
         ["HabitInsight", "Tác vụ (M3, M4)", "App phụ huynh — thói quen và gợi ý"],
     ]),
    ("h2", "App phụ huynh"),
    ("bullets", [
        "Thông báo cảnh báo hành vi kèm câu giải thích; màn danh sách cảnh báo với nút \"Đúng là bất thường\" / "
        "\"Được phép\". Phản hồi \"được phép\" nới ngưỡng tầng 1 của đúng loại ngày và nhóm ứng dụng từ đêm sau.",
        "Tab AI Insights: dự đoán hôm nay và ngày mai, heatmap thói quen thứ × giờ, nhóm thói quen và gợi ý. AI chỉ "
        "dự báo và gợi ý; mọi thay đổi giới hạn vẫn do phụ huynh quyết định.",
    ]),
    ("p", "Giai đoạn tích hợp (T7) hoàn thành ngày 11/11/2026. Từ đó tác vụ ban đêm chạy mỗi đêm trên dữ liệu thật "
          "của production, không lỗi."),
]

CHUONG_5 = [
    ("h1", "KẾT QUẢ THỰC NGHIỆM ĐẾN GIỮA KÌ"),
    ("note", "Mọi kết quả trong chương này đo trên dữ liệu mô phỏng hoặc dữ liệu công khai, chưa phải dữ liệu thật "
             "của trẻ dùng KidFun. Đánh giá trên dữ liệu thật thực hiện ở giai đoạn cuối (chương 7)."),
    ("h2", "M1 — dự đoán số phút ngày mai (RQ1)"),
    ("table", "MAE (phút) dự đoán số phút ngày mai, walk-forward theo tuần",
     ["Mô hình", "Mô phỏng (trẻ em)", "LSApp", "StudentLife", "LiveLab"],
     [
         ["XGBoost (tỷ lệ)", "32,9", "85,6", "148,4", "50,3"],
         ["XGBoost (tuyệt đối)", "33,5", "83,9", "150,2", "50,4"],
         ["LSTM", "36,8", "80,2", "142,3", "50,0"],
         ["Prophet", "37,4", "85,8", "168,0", "54,8"],
         ["Seasonal naive", "51,4", "103,8", "184,5", "67,1"],
         ["MA7", "52,3", "81,4", "148,0", "53,2"],
         ["Naive", "68,6", "103,7", "184,9", "66,4"],
         ["Số dự đoán được chấm", "17.955", "945", "984", "4.807"],
     ]),
    ("table", "Kiểm định Wilcoxon cặp so với MA7 (ΔMAE < 0 là sai ít hơn MA7; p đã hiệu chỉnh Holm)",
     ["Bộ dữ liệu", "So sánh", "Thắng / số người", "ΔMAE (KTC 95%)", "p (Holm)", "Kết luận"],
     [
         ["Mô phỏng", "XGBoost − MA7", "100/100", "−19,3 [−22,8; −16,0]", "< 0,001", "Tốt hơn"],
         ["Mô phỏng", "LSTM − MA7", "100/100", "−15,4 [−18,2; −12,8]", "< 0,001", "Tốt hơn"],
         ["LiveLab", "XGBoost − MA7", "32/34", "−2,9 [−3,6; −2,2]", "< 0,001", "Tốt hơn"],
         ["LiveLab", "LSTM − MA7", "31/34", "−3,3 [−4,1; −2,5]", "< 0,001", "Tốt hơn"],
         ["StudentLife", "LSTM − MA7", "29/46", "−6,8 [−12,6; −1,5]", "0,048", "Tốt hơn (sát ngưỡng)"],
         ["StudentLife", "XGBoost − MA7", "23/46", "+0,4 [−5,9; +6,7]", "0,657", "Chưa đủ bằng chứng"],
         ["LSApp", "LSTM − MA7", "45/89", "−0,2 [−3,7; +3,3]", "0,696", "Chưa đủ bằng chứng"],
         ["LSApp", "XGBoost − MA7", "36/89", "+4,2 [+1,5; +7,1]", "0,014", "Kém hơn"],
     ]),
    ("p", "Trả lời RQ1: mô hình phức tạp chỉ tốt hơn rõ ràng khi có tín hiệu riêng của bối cảnh (lịch học, giới hạn "
          "của phụ huynh) và đủ dữ liệu cho mỗi người. Trên dữ liệu trẻ em mô phỏng, XGBoost tốt nhất và tốt hơn MA7 "
          "ở cả 100 trẻ. Trên LiveLab (chuỗi dài, trung vị 294 ngày/người) XGBoost và LSTM cũng tốt hơn MA7 có ý "
          "nghĩa. Ngược lại trên LSApp (trung vị 5 ngày/người) XGBoost còn kém MA7 có ý nghĩa. Khi triển khai, hệ "
          "thống dùng XGBoost cho trẻ đã có ≥ 7 ngày dữ liệu và luôn báo cáo kèm MA7 để đối chiếu."),
    ("p", "Phân tích loại bỏ nhóm đặc trưng trên mô phỏng: chỉ dùng nhóm lịch sử thì MAE tăng từ 34,0 lên 38,0 phút; "
          "lịch Việt Nam (B) đóng góp nhiều nhất, sau đó là giới hạn (C) — đúng các tín hiệu mà dữ liệu công khai "
          "không có. Nhóm vị trí (I) không giúp (bỏ đi MAE giảm 0,1 phút)."),
    ("h2", "M1 — xác suất dùng hết giờ ngày mai (RQ2)"),
    ("p", "Ban đầu nhãn là \"ngày mai vượt giới hạn\". Khi dựng tài khoản demo, nhóm phát hiện nhãn này sai về bản "
          "chất: máy trẻ bị chặn khi hết giờ, nên trẻ chỉ \"vượt\" khi xin thêm giờ và được duyệt, và xác suất bị "
          "chặn trên ở khoảng tỷ lệ phụ huynh duyệt (~0,5). Nhãn được đổi thành \"ngày mai dùng hết giờ\" (dùng ≥ "
          "giới hạn − 5 phút), là điều phụ huynh thực sự cần biết trước."),
    ("table", "Chất lượng xác suất trên dữ liệu mô phỏng (XGBoost phân loại + hiệu chỉnh Platt + kẹp theo số phút)",
     ["Nhãn", "ROC-AUC", "Brier", "ECE"],
     [
         ["\"Vượt giới hạn\" (cũ)", "0,726", "0,192", "0,040"],
         ["\"Dùng hết giờ\" (mới)", "0,854", "0,149", "0,018"],
     ]),
    ("p", "Trả lời RQ2: với nhãn mới, xác suất phân biệt tốt và được hiệu chỉnh tốt (ECE 0,018). Ở ngưỡng cảnh báo "
          "0,8, precision 0,92, recall 0,57, khoảng 2,7 cảnh báo/trẻ/tuần. Bỏ đặc trưng \"số ngày lịch sử\" (trùng "
          "với mùa trong mô phỏng) giúp giảm ECE trên các nhóm trẻ mới bắt đầu dùng."),
    ("h2", "M2 tầng 2 — phát hiện bất thường (RQ3)"),
    ("p", "Các mô hình học không giám sát trên dữ liệu trước 01/03/2026, chấm điểm từ ngày đó. Ngưỡng cảnh báo chọn "
          "theo ngân sách 1% số giờ có dùng máy (mức giờ) và 5% số ngày (mức ngày), không dùng nhãn để chọn."),
    ("table", "Mức giờ (174.369 giờ kiểm tra, 676 giờ bất thường)",
     ["Bộ phát hiện", "PR-AUC (KTC 95%)", "Precision", "Recall", "F1", "Recall khuya"],
     [
         ["z-score theo ngữ cảnh", "0,61 [0,54; 0,69]", "0,33", "0,66", "0,44", "0,96"],
         ["Isolation Forest", "0,59 [0,53; 0,66]", "0,08", "0,74", "0,15", "1,00"],
         ["Luật tầng 1", "0,54 [0,47; 0,61]", "0,19", "0,66", "0,29", "0,99"],
         ["Autoencoder", "0,36 [0,30; 0,43]", "0,12", "0,61", "0,20", "0,42"],
     ]),
    ("table", "Mức ngày (17.854 ngày kiểm tra), sau khi làm sạch nhãn",
     ["Bộ phát hiện", "PR-AUC (KTC 95%)", "Recall", "Ghi chú"],
     [
         ["DBSCAN", "0,767 [0,711; 0,820]", "0,862", "Tốt nhất; hơn Isolation Forest 0,117 [0,076; 0,155]"],
         ["Isolation Forest", "0,649", "0,709", "Dự phòng, nhanh hơn 4 lần"],
         ["Autoencoder", "0,51", "0,50", "Chậm nhất, kém hơn (số trước khi làm sạch nhãn)"],
         ["Luật tầng 1", "0,18", "0,20", "Không hợp cho mức ngày (số trước khi làm sạch nhãn)"],
     ]),
    ("p", "Trả lời RQ3 và ủng hộ kiến trúc hai tầng: luật tầng 1 với chi phí gần bằng 0 đã bắt được 99% giờ dùng khuya, "
          "đủ để báo ngay. Bất thường mức ngày là tổ hợp nhiều tín hiệu (ứng dụng lạ, nội dung, khung giờ) nên cần "
          "DBSCAN hoặc Isolation Forest ở tầng 2. Ở mức giờ, z-score đơn giản lại tốt nhất về F1; khoảng tin cậy "
          "PR-AUC của nó chồng với Isolation Forest nên chưa phân biệt được hai bộ này về PR-AUC."),
    ("p", "Câu giải thích nói đúng loại bất thường đã cài ở 99% trường hợp dùng khuya, 86% ứng dụng lạ, 84% tăng đột "
          "biến (mức giờ). Ví dụ câu sinh ra: \"Bé chơi game lúc 3h trong 38 phút — giờ này bé thường đã ngủ.\"; "
          "\"Hôm nay bé dùng máy 1 giờ 20 phút, gấp 2 lần một ngày đi học bình thường (khoảng 37 phút).\""),
    ("h2", "Tầng 1 và vòng phản hồi của phụ huynh (RQ5)"),
    ("p", "Luật khuya ban đầu dùng khung 22h cố định: 92% cảnh báo là báo nhầm, phần lớn ở trẻ 11–17 tuổi quen ngủ "
          "lúc 23h. Khi cá nhân hoá (chỉ báo khi trẻ thường không dùng máy giờ đó), báo nhầm giảm còn 42% mà recall "
          "giữ nguyên. Vòng phản hồi được đánh giá bằng \"phụ huynh mô phỏng\" trả lời 70% số cảnh báo, có xác suất "
          "bấm nhầm, trong 26 tuần:"),
    ("table", "Hiệu quả của vòng phản hồi trên dữ liệu mô phỏng",
     ["Chính sách", "Báo nhầm 4 tuần đầu", "Báo nhầm 4 tuần cuối", "Cảnh báo/trẻ/tuần", "Recall"],
     [
         ["Khung khuya cố định", "93%", "92%", "2,02", "0,83"],
         ["Khung cố định + phản hồi", "92%", "88%", "1,30", "0,82"],
         ["Khuya cá nhân hoá", "42%", "72%", "0,59", "0,83"],
         ["Cá nhân hoá + phản hồi", "41%", "51%", "0,33", "0,82"],
         ["Cá nhân hoá + phản hồi (bấm nhầm 20%)", "41%", "50%", "0,32", "0,82"],
     ]),
    ("p", "Trả lời RQ5 (trên mô phỏng): phản hồi giảm khoảng 45% số cảnh báo và giảm báo nhầm cuối giai đoạn từ 72% "
          "xuống 51%, recall chỉ mất khoảng 1 điểm, và không nhạy với việc phụ huynh bấm nhầm tới 20% vì mỗi loại "
          "ngày chỉ được nới tối đa 2 lần."),
    ("fig", "ml/reports/m2_feedback.png", "Tỷ lệ báo nhầm và số cảnh báo theo tuần của các chính sách tầng 1", 15.5),
    ("h2", "M3 — nhóm thói quen và M4 — gợi ý"),
    ("bullets", [
        "M3: mỗi trẻ biểu diễn bằng 56 chiều (phân bố 24 giờ ngày học / ngày nghỉ, cơ cấu 5 nhóm ứng dụng, tỷ lệ "
        "khuya, mức dùng); K-Means chọn k = 3 theo silhouette (0,24, các nhóm chưa tách rõ). Vai trò trong ứng dụng "
        "là heatmap và mô tả thói quen, không dùng để ra quyết định.",
        "M4: hệ luật trên 28 ngày gần nhất, 49/100 trẻ có ít nhất một gợi ý (giảm dần, đặt giới hạn, mốc WHO cho trẻ "
        "nhỏ [7], giới hạn game). Gợi ý \"giảm dần\" gắn với tính năng giảm dần sẵn có của KidFun nên phụ huynh làm "
        "được ngay.",
    ]),
    ("fig", "ml/reports/m3_heatmaps.png", "Heatmap thứ × giờ của ba nhóm thói quen (M3, dữ liệu mô phỏng)", 15.5),
]

CHUONG_6 = [
    ("h1", "KIỂM THỬ TRÊN MÁY THẬT VÀ HOÀN THIỆN HỆ THỐNG"),
    ("p", "Đồ án được kiểm thử trên máy Android thật theo các kịch bản kiểm thử (flowtest) viết sẵn trong thư mục "
          "docs/flowtest của repo. Mỗi khi có thay đổi trên app, nhóm cập nhật kịch bản, build APK mới và gửi "
          "checklist cho thành viên phụ trách kiểm thử; kết quả được đối chiếu với log của máy và dữ liệu trên server "
          "trước khi coi là đạt. Đến 29/11/2026 đã có 17 kịch bản."),
    ("table", "Các lỗi chính phát hiện và sửa qua kiểm thử máy thật",
     ["Tuần", "Lỗi / cải tiến", "Kết quả"],
     [
         ["3", "Đồng hồ đếm ngược trên app trẻ lệch và ngừng đếm sau 00:00; kết thúc phiên khi gỡ liên kết",
          "Người test xác nhận đã sửa"],
         ["4", "Máy trẻ đăng ký FCM theo thiết bị; cờ khoá cũ; ngày hạn mức bắt đầu 06:00 giờ VN; thông báo đẩy "
               "chạy nền lỗi làm danh sách chặn không cập nhật", "Đã sửa, flowtest 09–10 đạt"],
         ["4", "API chậm do backend và cơ sở dữ liệu khác vùng → chuyển backend về Sydney",
          "Phản hồi còn khoảng 0,5–0,8 giây"],
         ["5", "Chặn app/web khi app chạy nền; lịch học, giới hạn từng app qua FCM; xin thêm giờ; hạn mức 0 phút",
          "Flowtest 11, 12, 13 đạt"],
         ["6", "Nhật ký YouTube: Shorts thiếu tiêu đề/kênh, ký tự vô hình, tách một video thành nhiều dòng theo "
               "phụ đề khi xem toàn màn hình", "Flowtest 15, 16, 17 bước 1–5 đạt"],
         ["7", "Đọc tên video từ MediaSession khi xem toàn màn hình; bộ theo dõi tự hồi phục; thời điểm xem là lúc "
               "bắt đầu", "Flowtest 17 bước 7–8 đạt"],
         ["7", "Máy trẻ bị khoá oan qua đêm khi tắt màn hình lúc app chạy nền", "Đã sửa, chờ flowtest 05 bước 6"],
     ]),
    ("p", "Một bài học của giai đoạn này là đối chiếu kết quả test với dữ liệu thật: tuần 7, một báo cáo test ghi "
          "\"đạt\" nhưng truy vấn chỉ đọc trên production cho thấy máy trẻ đã ngừng gửi dữ liệu từ hôm trước, nên kết "
          "quả chưa có bằng chứng. Bước test được chạy lại trên APK mới và lần này có dữ liệu đi kèm."),
    ("p", "Song song, nhóm chuẩn bị các công cụ cho đánh giá cuối: công cụ đánh giá M1/M2 trên dữ liệu thật (chỉ đọc "
          "qua API, lưu ảnh chụp dữ liệu một lần, báo cáo không chứa tên trẻ); phiếu khảo sát 20 câu giải thích cho "
          "phụ huynh kèm công cụ chấm điểm; tài khoản demo nạp dữ liệu mô phỏng vào cơ sở dữ liệu test cho buổi bảo vệ."),
]

CHUONG_7 = [
    ("h1", "TIẾN ĐỘ VÀ KẾ HOẠCH CÒN LẠI"),
    ("h2", "Tiến độ so với kế hoạch"),
    ("p", "Phần việc của tuần kế hoạch 1–6 (thiết kế, dữ liệu, M1, M2 hai tầng, phản hồi, M3/M4) hoàn thành trong "
          "tuần lịch 1–2; tích hợp đầu cuối (tuần kế hoạch 7) xong ở tuần lịch 5. Thời gian dư được dùng cho kiểm "
          "thử máy thật và tích luỹ dữ liệu thật, là phần phụ thuộc người test và thời gian (Hình 7.1)."),
    ("fig", "tien_do.png", "Tiến độ thực tế so với kế hoạch gốc 9 tuần", 16),
    ("table", "Nhật ký tiến độ theo tuần",
     ["Tuần", "Thời gian", "Công việc chính"],
     [
         ["1", "12/10 – 18/10", "Chốt đề tài theo 4 góp ý GVHD; bộ thu thập theo giờ (đã triển khai); EDA LSApp, "
                                "StudentLife; đặc tả đặc trưng; quy trình đo pin"],
         ["2", "19/10 – 25/10", "Đặc trưng M1/M2; bộ mô phỏng; M1 đủ 4 mô hình + xác suất; M2 tầng 2; tầng 1 Kotlin; "
                                "phản hồi; M3/M4; API backend; kịch bản test"],
         ["3", "26/10 – 01/11", "Sửa lỗi đồng hồ đếm ngược; API dữ liệu cho tác vụ ban đêm; mức thường ngày từng trẻ; "
                                "chẩn đoán production chưa có dữ liệu"],
         ["4", "02/11 – 08/11", "Sửa 5 lỗi test 03/11; backend về Sydney; đóng gói M1; tác vụ ban đêm trên GitHub "
                                "Actions; bảng dự đoán; lần chạy đầu với dữ liệu thật của 9 trẻ"],
         ["5", "09/11 – 15/11", "Sửa lỗi test 10/11; màn AI Insights; M3/M4 ban đêm; hoàn thành tích hợp (T7); kiểm "
                                "định thống kê"],
         ["6", "16/11 – 22/11", "M1 đổi nhãn \"dùng hết giờ\"; LiveLab; làm sạch nhãn M2; công cụ đánh giá dữ liệu "
                                "thật; phiếu khảo sát; tài khoản demo; nhật ký YouTube"],
         ["7", "23/11 – 29/11", "Nhật ký YouTube qua MediaSession; sửa khoá oan qua đêm; đối chiếu test với "
                                "production"],
     ]),
    ("h2", "Việc còn lại đến 13/12/2026"),
    ("table", "Kế hoạch các tuần còn lại",
     ["Tuần", "Thời gian", "Việc chính", "Kết quả bàn giao"],
     [
         ["8", "30/11 – 06/12", "Báo cáo giữa kì; đo độ trễ tầng 1 và pin (RQ4); đánh giá trên dữ liệu thật "
                                "(chạy lại kiểm định trên đó); gửi phiếu khảo sát câu giải thích; viết chương 1–4 "
                                "báo cáo cuối", "Số liệu RQ4; kết quả trên dữ liệu thật"],
         ["9", "07/12 – 13/12", "Hoàn thiện báo cáo, slide; chạy thử demo; quay video dự phòng; sửa theo góp ý",
          "Báo cáo, slide, demo hoàn chỉnh"],
     ]),
    ("h2", "Rủi ro và hạn chế đã biết"),
    ("bullets", [
        "Dữ liệu thật về trẻ em ít: huấn luyện và so sánh dựa trên dữ liệu mô phỏng và công khai; dữ liệu thật dùng "
        "để kiểm tra cuối và demo. Báo cáo ghi rõ kết quả nào đo trên nguồn nào.",
        "Kết quả trên mô phỏng có thể lạc quan vì bộ sinh theo đúng các quy luật mà bộ đặc trưng mô tả; đã kiểm chứng "
        "thêm trên 3 bộ dữ liệu công khai, nhưng đều là người lớn và sinh viên.",
        "Trẻ thật bắt đầu dùng vào tháng 10–11, mùa ít dùng hết giờ, nên có thể ít cảnh báo M1 trong thời gian "
        "đánh giá.",
        "Số đo pin và độ trễ phụ thuộc máy test chạy liên tục; máy trẻ từng gián đoạn dữ liệu 26–28/11 nên phần đo "
        "dời sang tuần 8.",
        "Phản hồi thật của phụ huynh sẽ ít; RQ5 chủ yếu dựa trên phụ huynh mô phỏng, phản hồi thật dùng để minh hoạ.",
        "Quyền riêng tư: chỉ dùng dữ liệu có đồng ý; tác vụ ban đêm chỉ nhận dữ liệu đã bỏ tên, email, vị trí; báo "
        "cáo không chứa tên trẻ hay nội dung video thật.",
    ]),
]

KET_LUAN = [
    ("h1", "KẾT LUẬN GIỮA KÌ"),
    ("p", "Sau 7 tuần, nhóm đã hoàn thành phần thực nghiệm chính và tích hợp toàn bộ 4 module vào hệ thống KidFun "
          "đang vận hành. RQ1, RQ2, RQ3 đã có câu trả lời kèm kiểm định thống kê trên dữ liệu mô phỏng và dữ liệu "
          "công khai; RQ5 đã có câu trả lời trên mô phỏng. Tác vụ ban đêm chạy mỗi đêm trên dữ liệu thật, tầng 1 chạy "
          "trên máy trẻ, phụ huynh nhận cảnh báo có giải thích và phản hồi được ngay trên app."),
    ("p", "Hai tuần còn lại tập trung vào phần phụ thuộc dữ liệu thật: đo độ trễ và pin cho RQ4, đánh giá lại M1/M2 "
          "trên dữ liệu thật, khảo sát phụ huynh về câu giải thích, và hoàn thiện báo cáo, slide, demo."),
]

TAI_LIEU = [
    "Aliannejadi, M. et al. LSApp: Large dataset of Sequential mobile App usage. University of Amsterdam.",
    "Wang, R. et al. (2014). StudentLife: Assessing Mental Health, Academic Performance and Behavioral Trends of "
    "College Students using Smartphones. ACM UbiComp.",
    "Tsinghua University FIB Lab. Tsinghua App Usage Dataset. fi.ee.tsinghua.edu.cn/appusage/",
    "Aliannejadi, M. et al. (2021). Context-Aware Target Apps Selection and Recommendation for Enhancing Personal "
    "Mobile Assistants. arXiv:2101.03394.",
    "Tsinghua FIB Lab (2019). UbiComp/ISWC 2019 Tutorial on Smartphone App Usage, Understanding, Modelling, and "
    "Prediction.",
    "Android Developers. UsageStatsManager. developer.android.com/reference/android/app/usage/UsageStatsManager",
    "World Health Organization (2019). Guidelines on physical activity, sedentary behaviour and sleep for children "
    "under 5 years of age.",
    "Common Sense Media (2019). The Common Sense Census: Media Use by Tweens and Teens.",
    "Q&Me Vietnam Market Research (2023). Smartphone usage among Vietnamese children.",
    "Tuoi Tre News (2014). 78% of Vietnam children under 6 use digital device: survey (khảo sát 1.051 phụ huynh, "
    "1.802 trẻ 3–12 tuổi).",
    "Chen, T., Guestrin, C. (2016). XGBoost: A Scalable Tree Boosting System. ACM SIGKDD.",
    "Taylor, S. J., Letham, B. (2018). Forecasting at Scale. The American Statistician, 72(1).",
    "Hochreiter, S., Schmidhuber, J. (1997). Long Short-Term Memory. Neural Computation, 9(8).",
    "Liu, F. T., Ting, K. M., Zhou, Z.-H. (2008). Isolation Forest. IEEE ICDM.",
    "Ester, M., Kriegel, H.-P., Sander, J., Xu, X. (1996). A Density-Based Algorithm for Discovering Clusters in "
    "Large Spatial Databases with Noise. KDD.",
    "Agrawal, R., Srikant, R. (1994). Fast Algorithms for Mining Association Rules. VLDB.",
    "Lundberg, S. M., Lee, S.-I. (2017). A Unified Approach to Interpreting Model Predictions. NeurIPS.",
    "Android Developers. WorkManager — Background work. developer.android.com/topic/libraries/architecture/workmanager",
]

CHUONG = [CHUONG_1, CHUONG_2, CHUONG_3, CHUONG_4, CHUONG_5, CHUONG_6, CHUONG_7, KET_LUAN]
