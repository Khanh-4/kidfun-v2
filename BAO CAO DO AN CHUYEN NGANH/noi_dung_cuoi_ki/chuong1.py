"""Chương 1 — Tổng quan."""

CHUONG_1 = [
    ("h1", "TỔNG QUAN"),
    ("h2", "Hệ thống KidFun trước đồ án"),
    ("p", "KidFun V2 gồm ba thành phần. Ứng dụng phụ huynh viết bằng Flutter cho phép đặt giới hạn thời gian theo từng "
          "ngày trong tuần, chặn ứng dụng và website, đặt lịch học (School Mode), duyệt yêu cầu xin thêm giờ, xem vị "
          "trí và vùng an toàn, xem nhật ký YouTube của trẻ. Ứng dụng trẻ cũng viết bằng Flutter nhưng phần chạy nền "
          "(đọc thống kê sử dụng, chặn ứng dụng qua dịch vụ trợ năng, theo dõi YouTube) viết bằng Kotlin. Backend "
          "Node.js/Express chạy dạng serverless trên Vercel, dữ liệu lưu ở PostgreSQL (Supabase), thông báo đẩy qua "
          "Firebase Cloud Messaging [36]."),
    ("p", "Về dữ liệu, KidFun trước đồ án chỉ lưu tổng thời gian dùng theo ngày của từng ứng dụng (bảng AppUsageLog), "
          "cập nhật mỗi 5 phút từ một vòng lặp trong giao diện Flutter. Dữ liệu này không có chiều giờ: hệ thống không "
          "biết trẻ dùng ứng dụng nào vào lúc nào, nên không thể phát hiện việc dùng máy lúc khuya hay vẽ được thói quen "
          "theo giờ. Đây là điểm xuất phát của phần thu thập dữ liệu trong đồ án (chương 3)."),
    ("h2", "Hạn chế của cách tiếp cận phản ứng"),
    ("p", "Mọi cơ chế của KidFun trước đồ án đều xảy ra sau sự việc. Ba tình huống điển hình minh hoạ hạn chế này:"),
    ("bullets", [
        "Trẻ dùng hết giới hạn vào thứ Bảy và liên tục xin thêm giờ. Phụ huynh chỉ biết khi yêu cầu đã đến, trong khi "
        "lẽ ra có thể nâng nhẹ giới hạn cuối tuần từ tối thứ Sáu để tránh tranh cãi.",
        "Trẻ lén dùng máy từ 1 giờ đến 2 giờ sáng. Giới hạn ngày chưa hết nên máy không bị khoá; phụ huynh chỉ thấy khi "
        "mở báo cáo, có khi vài ngày sau.",
        "Thói quen thay đổi dần trong vài tuần, chẳng hạn trẻ chuyển từ xem video sang chơi một trò chơi mới nhiều giờ "
        "mỗi tối. Báo cáo tổng theo ngày không làm nổi bật thay đổi này.",
    ]),
    ("p", "Cả ba tình huống đều cần biết mức bình thường của chính đứa trẻ đó."),
    ("h2", "Các giải pháp hiện có"),
    ("p", "Google Family Link [40] và Screen Time của Apple [41] cung cấp giới hạn thời gian, giờ nghỉ, phê duyệt ứng "
          "dụng và báo cáo tổng hợp. Theo tài liệu công khai nhóm tham khảo, các nền tảng này tập trung vào thực thi giới "
          "hạn và thống kê; nhóm không thấy mô tả tính năng dự báo trước một ngày hay cảnh báo bất thường có giải thích "
          "theo thói quen riêng của từng trẻ, nhưng cũng không khảo sát được toàn bộ ứng dụng thương mại."),
    ("h2", "Nghiên cứu liên quan"),
    ("h3", "Dự đoán hành vi dùng điện thoại"),
    ("p", "Hướng nghiên cứu phổ biến về dữ liệu dùng điện thoại là dự đoán ứng dụng tiếp theo người dùng sẽ mở, phục vụ "
          "trợ lý cá nhân hoặc nạp trước ứng dụng [4], [5]. Các bộ dữ liệu như LSApp [1], StudentLife [2] và LiveLab "
          "[19] được thu từ người lớn và sinh viên, chủ yếu để nghiên cứu chuỗi phiên dùng ứng dụng hoặc liên hệ giữa "
          "hành vi với sức khoẻ tinh thần. Bài toán của đề tài khác ở hai điểm: dự đoán tổng số phút của cả ngày mai "
          "(bài toán dự báo chuỗi thời gian), và dự đoán đó gắn với một ngưỡng do phụ huynh đặt (bài toán xác suất)."),
    ("h3", "Dự báo chuỗi thời gian"),
    ("p", "Với chuỗi ngắn và nhiễu, các mô hình đơn giản như naive hay trung bình trượt thường là mốc rất khó vượt [31]. "
          "Các mô hình phổ biến hiện nay gồm cây tăng cường độ dốc trên bảng đặc trưng (XGBoost [11], dựa trên gradient "
          "boosting của Friedman [38]), mô hình cộng tính có mùa vụ và ngày lễ (Prophet [12]) và mạng hồi quy LSTM "
          "[13]. Đề tài so sánh cả bốn nhóm với ba mô hình cơ sở để trả lời câu hỏi mô hình phức tạp có thật sự đáng "
          "dùng khi mỗi trẻ chỉ có vài tuần dữ liệu."),
    ("h3", "Phát hiện bất thường"),
    ("p", "Phát hiện bất thường trên dữ liệu không nhãn có ba họ phương pháp chính [33]: dựa trên cô lập (Isolation "
          "Forest [14]), dựa trên mật độ (DBSCAN [15]) và dựa trên tái tạo (Autoencoder [30]). Trong bối cảnh dữ liệu "
          "hành vi, bất thường thường mang tính ngữ cảnh: 60 phút chơi game lúc 20 giờ là bình thường nhưng lúc 2 giờ "
          "sáng thì không. Vì vậy đề tài so sánh thêm một z-score đơn giản tính theo cùng giờ và cùng loại ngày của "
          "chính trẻ, và các luật nhẹ có thể chạy trên điện thoại."),
    ("h2", "Câu hỏi nghiên cứu"),
    ("table", "Năm câu hỏi nghiên cứu của đề tài",
     ["RQ", "Câu hỏi", "Trả lời ở"],
     [
         ["RQ1", "Mô hình nào dự đoán tổng thời gian ngày mai tốt nhất (cơ sở, XGBoost, Prophet, LSTM)? Mô hình phức "
                 "tạp có thật sự hơn mô hình cơ sở khi dữ liệu ngắn?", "Mục 5.1"],
         ["RQ2", "Xác suất cảnh báo trước một ngày có đủ tin cậy (phân biệt tốt, hiệu chỉnh tốt) để gửi cho phụ "
                 "huynh không?", "Mục 5.2"],
         ["RQ3", "Isolation Forest, DBSCAN, Autoencoder bắt được kiểu bất thường nào, với precision và recall bao "
                 "nhiêu?", "Mục 5.3"],
         ["RQ4", "Tầng 1 trên máy báo nhanh hơn chấm theo lô bao nhiêu, và tốn thêm bao nhiêu tài nguyên của máy?",
          "Mục 6.3, 6.4"],
         ["RQ5", "Phản hồi đúng/sai của phụ huynh giảm báo nhầm bao nhiêu mà vẫn giữ recall?", "Mục 5.4, 6.5"],
     ]),
    ("h2", "Bốn module"),
    ("table", "Bốn module của đề tài và mức đầu tư",
     ["Module", "Nội dung", "Mức đầu tư", "Chạy ở đâu"],
     [
         ["M1 — Dự đoán", "Số phút dùng máy ngày mai và xác suất dùng hết giờ; lý do chính lấy từ SHAP", "Trọng tâm",
          "Tác vụ ban đêm"],
         ["M2 — Bất thường", "Tầng 1: luật khuya và tăng đột biến trên máy trẻ. Tầng 2: DBSCAN mức ngày trên server",
          "Trọng tâm", "Máy trẻ và tác vụ ban đêm"],
         ["M3 — Khai phá mẫu", "Heatmap thứ × giờ, nhóm thói quen bằng K-Means", "Gọn", "Backend, tác vụ ban đêm"],
         ["M4 — Gợi ý", "Hệ luật gợi ý chỉnh giới hạn, chế độ giảm dần, có dẫn nguồn WHO", "Gọn", "Tác vụ ban đêm"],
     ]),
    ("h2", "Góp ý của giảng viên hướng dẫn"),
    ("p", "Sau buổi duyệt đề tài, giảng viên hướng dẫn góp ý bốn điểm. Cả bốn được đưa vào thiết kế ở bản mô tả đề tài "
          "2.1 (16/10/2026). Bảng 1.3 tóm tắt cách thực hiện và hiện trạng ở thời điểm kết thúc đồ án."),
    ("table", "Bốn góp ý của giảng viên hướng dẫn và kết quả thực hiện",
     ["Góp ý", "Cách thực hiện", "Kết quả cuối"],
     [
         ["Báo động ngay lập tức, xử lý trên máy",
          "M2 chia hai tầng; tầng 1 chạy trên máy trẻ, so với mức thường ngày do server tính sẵn",
          "Tầng 1 báo sau trung vị 64 phút trên dữ liệu thật, 27 phút trên máy ảo có kiểm soát; tầng 2 mất 52,8 giờ"],
         ["Giải thích lý do rõ ràng",
          "Mọi cảnh báo kèm một câu tiếng Việt sinh từ đặc trưng lệch nhiều nhất hoặc SHAP",
          "Câu nói đúng loại bất thường ở 84–99% trường hợp mức giờ (mô phỏng)"],
         ["Chạy ngầm không tốn pin",
          "Gom dữ liệu theo giờ, gửi theo đợt bằng WorkManager 30 phút/lần; tầng 1 chạy ké lần chạy đó",
          "Phần đồ án thêm khoảng 1,7% số request và 48 lần chạy ngắn 0,5 giây mỗi ngày; chưa đo pin trực tiếp"],
         ["Cha mẹ xác nhận đúng/sai",
          "Nút \"Đúng là bất thường\" / \"Được phép\"; phản hồi nới ngưỡng riêng của từng trẻ",
          "43/43 cảnh báo của máy thật có phản hồi; trên mô phỏng giảm 45% số cảnh báo"],
     ]),
]
