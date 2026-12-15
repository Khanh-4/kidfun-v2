"""Lời cảm ơn, danh mục từ viết tắt, phần mở đầu."""

LOI_CAM_ON = [
    "Nhóm xin gửi lời cảm ơn chân thành đến thầy Dương Thành Phết, giảng viên hướng dẫn, đã góp ý cho đề tài ngay từ "
    "buổi duyệt đầu tiên. Bốn góp ý của thầy (báo động ngay trên máy, giải thích lý do rõ ràng, chạy ngầm không tốn "
    "pin, cho cha mẹ xác nhận đúng/sai) đã trở thành bốn trục thiết kế của toàn bộ hệ thống trình bày trong báo cáo "
    "này.",
    "Nhóm cũng cảm ơn quý thầy cô Khoa Công nghệ Thông tin, Trường Đại học Công nghệ TP. Hồ Chí Minh đã truyền đạt "
    "kiến thức nền tảng về công nghệ phần mềm, cơ sở dữ liệu và học máy, là cơ sở để nhóm thực hiện đồ án.",
    "Cảm ơn các gia đình đã đồng ý cho dùng thử ứng dụng KidFun trong thời gian thực hiện đồ án. Dữ liệu và phản hồi "
    "thật của các gia đình, dù còn ít, đã giúp nhóm phát hiện nhiều điều mà dữ liệu mô phỏng không cho thấy.",
    "Do thời gian và kinh nghiệm còn hạn chế, báo cáo khó tránh khỏi thiếu sót. Nhóm rất mong nhận được ý kiến đóng "
    "góp của quý thầy cô để hoàn thiện đề tài.",
]

TU_VIET_TAT = [
    ["API", "Application Programming Interface — giao diện lập trình ứng dụng"],
    ["ARI", "Adjusted Rand Index — chỉ số đo độ khớp giữa hai cách phân nhóm"],
    ["AUC", "Area Under the Curve — diện tích dưới đường cong (ROC-AUC, PR-AUC)"],
    ["CSDL", "Cơ sở dữ liệu"],
    ["DBSCAN", "Density-Based Spatial Clustering of Applications with Noise"],
    ["ECE", "Expected Calibration Error — sai số hiệu chỉnh kỳ vọng"],
    ["EDA", "Exploratory Data Analysis — phân tích dữ liệu khám phá"],
    ["FCM", "Firebase Cloud Messaging — dịch vụ thông báo đẩy"],
    ["GVHD", "Giảng viên hướng dẫn"],
    ["JSON", "JavaScript Object Notation"],
    ["KTC", "Khoảng tin cậy"],
    ["LSTM", "Long Short-Term Memory — mạng hồi quy bộ nhớ dài–ngắn"],
    ["MA7", "Moving Average 7 — trung bình 7 ngày gần nhất"],
    ["MAE", "Mean Absolute Error — sai số tuyệt đối trung bình"],
    ["M1–M4", "Bốn module của đề tài: dự đoán, bất thường, khai phá mẫu, gợi ý"],
    ["PR", "Precision–Recall; trong mục kiểm thử: Pull Request trên GitHub"],
    ["RMSE", "Root Mean Squared Error — căn bậc hai sai số bình phương trung bình"],
    ["ROC", "Receiver Operating Characteristic"],
    ["RQ", "Research Question — câu hỏi nghiên cứu"],
    ["SHAP", "SHapley Additive exPlanations — phương pháp giải thích dự đoán"],
    ["UTC", "Coordinated Universal Time — giờ phối hợp quốc tế"],
    ["VN", "Việt Nam (giờ VN = UTC+7)"],
    ["WAPE", "Weighted Absolute Percentage Error — sai số phần trăm tuyệt đối có trọng số"],
    ["WHO", "World Health Organization — Tổ chức Y tế Thế giới"],
]

MO_DAU = [
    ("h1", "MỞ ĐẦU"),
    ("h2", "1. Lý do chọn đề tài"),
    ("p", "Trẻ em Việt Nam tiếp xúc với điện thoại và máy tính bảng ngày càng sớm. Khảo sát 1.051 phụ huynh với 1.802 "
          "trẻ 3–12 tuổi ở bốn thành phố lớn cho thấy 78% trẻ dưới 6 tuổi đã dùng thiết bị số, và tỷ lệ trẻ dùng 3–4 "
          "giờ mỗi ngày tăng từ khoảng 1% vào ngày thường lên 7–9% vào cuối tuần và ngày lễ [10]. Tổ chức Y tế Thế giới "
          "khuyến nghị trẻ 2–4 tuổi không nên ngồi trước màn hình quá 1 giờ mỗi ngày [7]. Khoảng cách giữa khuyến nghị "
          "và thực tế là lý do các ứng dụng quản lý thời gian dùng thiết bị (parental control) ra đời."),
    ("p", "KidFun là hệ thống quản lý thời gian dùng thiết bị cho trẻ do nhóm xây dựng từ Đồ án cơ sở, đang vận hành "
          "thật với ứng dụng Flutter cho phụ huynh, ứng dụng Android cho trẻ và backend Node.js trên Vercel. Giống phần "
          "lớn ứng dụng cùng loại, KidFun hoạt động theo kiểu phản ứng: khi trẻ dùng hết giới hạn thì máy bị khoá, khi "
          "trẻ mở ứng dụng bị cấm thì ứng dụng bị chặn. Phụ huynh chỉ biết con có thói quen bất thường, chẳng hạn dùng "
          "máy lúc 2 giờ sáng, khi tự mở báo cáo ra xem, thường là sau vài ngày."),
    ("p", "Trong khi đó, hành vi dùng máy của trẻ có tính chu kỳ khá rõ: ngày đi học khác cuối tuần, mùa thi khác kỳ "
          "nghỉ hè, buổi tối khác buổi sáng. Tính chu kỳ này làm cho việc dự báo trở nên khả thi, và độ lệch khỏi chu kỳ "
          "chính là tín hiệu của bất thường. Đề tài vì vậy đặt câu hỏi: có thể dùng học máy để chuyển KidFun từ phản ứng "
          "sau sự việc sang dự báo và cảnh báo sớm, với những ràng buộc rất thực tế của một ứng dụng chạy trên điện "
          "thoại của trẻ (pin, mạng, quyền riêng tư) và một hạ tầng serverless không có máy chủ chạy liên tục hay không."),
    ("h2", "2. Mục tiêu đề tài"),
    ("bullets", [
        "Dự đoán trước một ngày số phút trẻ sẽ dùng máy và khả năng trẻ dùng hết giới hạn phụ huynh đặt, để phụ huynh "
        "điều chỉnh từ tối hôm trước.",
        "Tự phát hiện thay đổi bất thường trong thói quen dùng máy (dùng khuya, tăng đột biến, ứng dụng lạ, nội dung "
        "không phù hợp), kèm một câu giải thích tiếng Việt dễ hiểu.",
        "Báo ngay khi trẻ dùng máy lúc khuya mà không làm ứng dụng của trẻ tốn thêm pin đáng kể.",
        "Học từ xác nhận đúng/sai của phụ huynh để giảm báo nhầm theo thời gian.",
        "Tích hợp toàn bộ vào hệ thống KidFun đang vận hành.",
    ]),
    ("h2", "3. Đối tượng và phạm vi nghiên cứu"),
    ("p", "Đối tượng nghiên cứu là chuỗi thời gian dùng ứng dụng theo giờ của trẻ trên thiết bị Android, cùng các tín "
          "hiệu đặc thù của một hệ thống quản lý thời gian dùng thiết bị: giới hạn phụ huynh đặt, yêu cầu xin thêm giờ, "
          "lịch học, nội dung YouTube và vị trí."),
    ("bullets", [
        "Trong phạm vi: Android; bốn module M1–M4; thu thập theo giờ và gửi theo đợt; tầng 1 chạy trên máy trẻ; tầng 2 "
        "chạy theo lô mỗi đêm; câu giải thích cho mọi cảnh báo; nút đúng/sai cho phụ huynh; tab AI Insights trong ứng "
        "dụng phụ huynh.",
        "Ngoài phạm vi: iOS; chạy mô hình học máy trên điện thoại; xử lý thời gian thực; giao diện web.",
    ]),
    ("h2", "4. Phương pháp nghiên cứu"),
    ("p", "Đề tài kết hợp nghiên cứu tài liệu; phân tích dữ liệu khám phá trên ba bộ dữ liệu công khai (LSApp, "
          "StudentLife, LiveLab); xây dựng bộ sinh dữ liệu mô phỏng 100 trẻ × 365 ngày theo bối cảnh Việt Nam có nhãn "
          "bất thường; thực nghiệm có đối chứng với mô hình cơ sở theo giao thức walk-forward, kiểm định Wilcoxon có "
          "hiệu chỉnh Holm và khoảng tin cậy bootstrap theo người; và kiểm thử trên điện thoại thật, máy ảo Android "
          "theo 19 kịch bản viết sẵn, đo độ trễ và chi phí trên dữ liệu production."),
    ("h2", "5. Đóng góp của đề tài"),
    ("bullets", [
        "Bộ thu thập dữ liệu dùng ứng dụng theo giờ chạy ngầm trên Android, chạy trên production từ tuần đầu.",
        "Bộ sinh dữ liệu mô phỏng hành vi dùng máy của trẻ theo lịch Việt Nam, kèm năm loại bất thường có nhãn.",
        "So sánh có kiểm định thống kê bảy phương pháp dự báo trên bốn bộ dữ liệu, cho thấy khi nào mô hình phức tạp "
        "mới thật sự hơn mô hình trung bình 7 ngày.",
        "Kiến trúc phát hiện bất thường hai tầng phù hợp hạ tầng serverless: luật nhẹ trên máy trẻ báo trong khoảng "
        "một giờ, mô hình DBSCAN chạy theo lô mỗi đêm cho bất thường mức ngày.",
        "Vòng phản hồi của phụ huynh nới ngưỡng theo từng loại ngày và nhóm ứng dụng, giảm khoảng 45% số cảnh báo mà "
        "recall chỉ mất khoảng 1 điểm (trên mô phỏng).",
    ]),
    ("h2", "6. Bố cục báo cáo"),
    ("p", "Ngoài mở đầu và kết luận, báo cáo gồm bảy chương: tổng quan và câu hỏi nghiên cứu (chương 1), cơ sở lý "
          "thuyết (chương 2), dữ liệu (chương 3), thiết kế và tích hợp (chương 4), kết quả thực nghiệm (chương 5), kiểm "
          "thử trên máy thật và dữ liệu thật (chương 6), thảo luận (chương 7)."),
]
