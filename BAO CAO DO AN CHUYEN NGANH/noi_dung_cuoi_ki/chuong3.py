"""Chương 3 — Dữ liệu."""

CHUONG_3 = [
    ("h1", "DỮ LIỆU"),
    ("p", "Đề tài dùng ba nguồn dữ liệu với vai trò khác nhau: dữ liệu thật thu từ ứng dụng KidFun (để demo và kiểm tra "
          "cuối), các bộ dữ liệu công khai về hành vi dùng điện thoại (để kiểm chứng phương pháp trên dữ liệu thật của "
          "người khác) và bộ sinh dữ liệu mô phỏng (để huấn luyện, so sánh và có nhãn bất thường). Chương này mô tả "
          "từng nguồn, rồi trình bày bộ đặc trưng dùng chung cho cả ba."),
    ("h2", "Bộ thu thập dữ liệu theo giờ trên ứng dụng trẻ"),
    ("p", "Việc đầu tiên của đồ án là bổ sung chiều giờ cho dữ liệu, và triển khai lên production ngay tuần 1 để dữ "
          "liệu thật tích luỹ càng sớm càng tốt. Bộ thu thập gồm bốn bước (Hình 3.1)."),
    ("fig", "thu_thap.png", "Các bước của bộ thu thập dữ liệu theo giờ trên ứng dụng trẻ", 15.5),
    ("bullets", [
        "Nguồn sự kiện: UsageStatsManager.queryEvents [6] trả chuỗi sự kiện ACTIVITY_RESUMED / ACTIVITY_PAUSED của "
        "từng ứng dụng, cùng sự kiện tắt màn hình (SCREEN_NON_INTERACTIVE) và tắt máy (DEVICE_SHUTDOWN).",
        "Ghép khoảng: ghép sự kiện mở và đóng thành các khoảng tiền cảnh [đầu, cuối) của từng ứng dụng. Khoảng chưa đóng "
        "(ứng dụng đang mở) được cắt ở thời điểm hiện tại; khoảng bị ngắt khi màn hình tắt để không đếm thời gian màn "
        "hình tối. Mở lại cùng ứng dụng trong vòng 2 giây không tính là lần mở mới. Bỏ qua chính KidFun và màn hình "
        "chính (launcher).",
        "Cắt theo giờ: cắt khoảng theo ranh giới giờ UTC. Việt Nam là UTC+7 và không đổi giờ mùa hè, nên ranh giới giờ "
        "UTC trùng ranh giới giờ Việt Nam, máy không cần xử lý múi giờ.",
        "Cộng dồn và gửi: cộng thành các ô (giờ, ứng dụng) → số giây, số lần mở. Mỗi lần chạy tính lại toàn bộ các giờ "
        "từ 00:00 hôm qua, gửi giá trị tuyệt đối của các ô đã thay đổi; server ghi đè theo khoá (thiết bị, ứng dụng, "
        "giờ). Gửi trùng, gửi lại sau mất mạng hay worker chạy hai lần đều cho kết quả đúng, không cần cơ chế đánh dấu "
        "phức tạp.",
    ]),
    ("p", "Dữ liệu lưu ở bảng AppUsageHourly với khoá duy nhất (thiết bị, mã gói, hourStart); hourStart là mốc giờ UTC "
          "tuyệt đối, usageSeconds trong 0–3.600. Lịch chạy dùng WorkManager [18] viết bằng Kotlin, 30 phút một lần, chỉ chạy khi có mạng. Viết native thay vì "
          "dùng plugin Dart giúp không phải khởi động thêm một Flutter engine chạy nền mỗi lần, đúng góp ý \"chạy ngầm "
          "không tốn pin\" của giảng viên hướng dẫn. Worker đọc mã thiết bị từ bộ nhớ chia sẻ của Flutter; chưa liên "
          "kết thì bỏ qua, khi gỡ liên kết thì huỷ lịch."),
    ("p", "API POST /api/child/app-usage/hourly kiểm tra đầu vào chặt: mỗi lần 1–500 ô, hourStart phải tròn giờ, không ở "
          "tương lai và không cũ hơn 7 ngày, usageSeconds trong 0–3.600; mã thiết bị sai trả 404 để worker ngừng gửi. "
          "Toàn bộ ô trong một lần gửi được ghi trong một giao dịch. Bảng bật bảo mật mức dòng (RLS) của Supabase, chỉ "
          "backend đọc ghi. Phần tách khoảng theo giờ có kiểm thử đơn vị cho các ca khó: khoảng vắt qua hai giờ, qua "
          "nửa đêm, ứng dụng đang mở, màn hình tắt giữa chừng, sự kiện đóng không có sự kiện mở trước đó."),
    ("h2", "Bộ dữ liệu công khai"),
    ("p", "Nhóm tìm nhưng không có bộ dữ liệu công khai nào về hành vi dùng điện thoại của trẻ em tải được trực tiếp "
          "(bộ ABCD-EARS phải xin quyền từ Viện Sức khoẻ Tâm thần Hoa Kỳ). Bốn bộ dữ liệu của người lớn và sinh viên được "
          "thẩm định, ba bộ được dùng (Bảng 3.1)."),
    ("table", "Các bộ dữ liệu công khai đã thẩm định",
     ["Bộ dữ liệu", "Đối tượng, quy mô", "Ngày dữ liệu / người (trung vị)", "Dùng cho", "Ghi chú"],
     [
         ["LSApp [1]", "292 người, 87 ứng dụng, 3,66 triệu sự kiện", "5", "M1 (so sánh)",
          "Dấu thời gian không rõ múi giờ"],
         ["StudentLife [2]", "48 sinh viên Dartmouth, 10 tuần", "60", "M1 (so sánh)",
          "Chỉ có ảnh chụp ứng dụng trên cùng mỗi 20 phút, không có số phút thật"],
         ["LiveLab [19]", "34 sinh viên dùng iPhone, 9.014 người-ngày", "294", "M1 (so sánh)",
          "Chuỗi dài nhất; bổ sung ở tuần 6"],
         ["Tsinghua App Usage [3]", "Người dùng một mạng di động", "7", "Không dùng",
          "Chỉ 1 tuần mỗi người và là bản ghi lưu lượng mạng, không có thời lượng dùng ứng dụng"],
     ]),
    ("h3", "LSApp"),
    ("p", "LSApp được thu trong khoảng 8 tháng (09/2017–05/2018), nhưng mỗi người chỉ có trung vị 5 ngày dữ liệu, chỉ "
          "67–69 người có từ 14 ngày trở lên. Hai phát hiện của EDA ảnh hưởng trực tiếp đến thiết kế. Thứ nhất, chuỗi "
          "quá ngắn để huấn luyện mô hình riêng cho từng người, nên M1 dùng một mô hình chung với đặc trưng tương đối so "
          "với mức thường ngày của chính người đó; đây cũng là cách phù hợp với trẻ mới liên kết KidFun. Thứ hai, người "
          "lớn trong LSApp gần như không có chu kỳ tuần: cuối tuần chỉ hơn ngày thường 1%, tự tương quan trễ 7 ngày "
          "trung vị 0,04, nên seasonal naive còn kém naive. MA7 là mô hình cơ sở tốt nhất (MAE 90 phút trên mức dùng "
          "trung bình 157 phút/ngày). Dấu thời gian không ghi múi giờ, nên LSApp không được dùng để đánh giá phát hiện "
          "dùng máy lúc khuya."),
    ("h3", "StudentLife"),
    ("p", "StudentLife có dấu thời gian Unix và địa điểm biết trước nên đổi chính xác được sang giờ địa phương. Tuy vậy "
          "bảng dùng ứng dụng thực chất là ảnh chụp danh sách tác vụ mỗi 20 phút, và 84,8% ảnh chụp bị loại (ứng dụng "
          "thu thập của nghiên cứu, màn hình chính, khoá máy). Nhóm dựng một \"chỉ số hoạt động\" (số ảnh chụp còn lại "
          "× 20 phút) để so sánh tương đối. Chu kỳ tuần có nhưng yếu (tự tương quan trễ 7 ngày 0,16), 29,3% hoạt động "
          "rơi vào 22:00–06:00, giờ đi ngủ ước lượng trung vị 01:48 đêm thường và 02:18 đêm thứ Sáu, thứ Bảy. "
          "Hệ quả: ngưỡng \"khuya\" của tầng 1 không thể lấy một mốc chung từ dữ liệu người lớn, mà phải dựa vào thói "
          "quen của chính trẻ."),
    ("h3", "LiveLab"),
    ("p", "LiveLab là bộ dữ liệu được bổ sung ở tuần 6 để thay Tsinghua App Usage. Đây là bộ có chuỗi dài nhất (trung vị "
          "294 ngày mỗi người), cho phép kiểm tra câu hỏi: khi mỗi người có đủ dữ liệu, mô hình học máy có vượt MA7 "
          "không. Kết quả ở chương 5 cho thấy có."),
    ("p", "Kết luận chung của phần EDA: trên cả ba bộ, MA7 là mô hình cơ sở mạnh nhất, và chu kỳ tuần ở người lớn yếu "
          "hơn nhiều so với kỳ vọng ở trẻ em có lịch học cố định. Vì vậy chu kỳ tuần, lịch học và tín hiệu giới hạn "
          "phải đến từ bộ sinh mô phỏng và dữ liệu thật của KidFun."),
    ("h2", "Bộ sinh dữ liệu mô phỏng"),
    ("p", "Bộ sinh (ml/simulator/) tạo dữ liệu hành vi của 100 trẻ trong 365 ngày (01/09/2025–31/08/2026), xuất đúng "
          "tên cột các bảng của KidFun (AppUsageHourly, TimeLimit, TimeExtensionRequest, YouTubeLog, GeofenceEvent) để "
          "cùng một mã tính đặc trưng chạy được trên cả dữ liệu mô phỏng và dữ liệu thật. Các tham số chính ở Bảng 3.2."),
    ("table", "Tham số chính của bộ sinh dữ liệu mô phỏng",
     ["Thành phần", "Giá trị", "Căn cứ"],
     [
         ["Mức nền ngày đi học", "3–5 tuổi 82 phút; 6–10 tuổi 150 phút; 11–14 tuổi 284 phút; 15–17 tuổi 442 phút",
          "Q&Me 2023 [9]; Common Sense Census 2019 [8]; nhóm 6–10 nội suy"],
         ["Hệ số loại ngày", "Đi học 1,0; cuối tuần 1,45; ngày nghỉ 1,6; mùa thi × 0,8", "Khảo sát trẻ Việt Nam [10]"],
         ["Cơ cấu ứng dụng", "Video, game, mạng xã hội, học tập, khác; thay đổi theo nhóm tuổi (trẻ nhỏ 75% video, "
                             "15–17 tuổi 35% mạng xã hội)", "Giả định của nhóm"],
         ["Giờ ngủ thường lệ", "20, 21, 22, 23 giờ theo bốn nhóm tuổi", "Giả định của nhóm"],
         ["Nhiễu theo ngày", "Tự hồi quy bậc 1, φ = 0,5, σ = 0,25; 2% ngày mất dữ liệu", "Để chuỗi không quá đều"],
         ["Giới hạn của phụ huynh", "70% trẻ có giới hạn; chạm giới hạn thì 60% xin thêm 15 hoặc 30 phút; phụ huynh "
                                    "duyệt theo xác suất riêng từng gia đình; hết giờ thì máy bị chặn", "Mô phỏng hành vi KidFun"],
         ["Lịch", "Năm học, mùa thi, Tết, nghỉ hè, ngày lễ Việt Nam", "ml/config/vn_school_calendar.csv"],
         ["Vị trí", "60% trẻ có vùng Nhà, Trường; đi học, đi chơi vào giờ dùng máy ít", "Bổ sung tuần 6"],
     ]),
    ("p", "Sau 28 ngày khởi động (để có mức thường ngày), bộ sinh cài trung bình một bất thường mỗi 20 ngày cho mỗi trẻ, "
          "thuộc năm loại, kèm nhãn ghi vào tệp riêng:"),
    ("table", "Năm loại bất thường cài sẵn trong dữ liệu mô phỏng",
     ["Loại", "Cách cài", "Mức chấm"],
     [
         ["Dùng khuya (night_use)", "Chơi game 20–55 phút ở 1–2 giờ trong khoảng 0h–3h sáng", "Giờ và ngày"],
         ["Tăng đột biến (spike)", "Game, video hoặc mạng xã hội lúc 19–21h tăng 3–5 lần so với thường lệ", "Giờ và ngày"],
         ["Ứng dụng lạ (new_app)", "Một ứng dụng chưa từng xuất hiện được dùng 30–60 phút trong một giờ 15–20h", "Giờ và ngày"],
         ["Cả ngày dùng nhiều (binge_day)", "Cả ngày dùng gấp 2,5 lần bình thường", "Ngày"],
         ["Nội dung nguy hiểm (danger_content)", "Ba video YouTube mức nguy hiểm 4–5 trong cùng một giờ", "Ngày"],
     ]),
    ("p", "Một chi tiết quan trọng phát hiện trong quá trình đánh giá: bất thường được cài trước khi áp giới hạn, nên với "
          "trẻ có giới hạn, một ngày \"định dùng gấp 2,5 lần\" bị máy chặn và trông như một ngày chạm giới hạn bình "
          "thường. Bộ sinh vì vậy ghi thêm cột observable (dùng thật ≥ 1,5 lần ngày bình thường); chỉ 11% ngày binge của "
          "trẻ có giới hạn còn thấy được, so với 73% ở trẻ không giới hạn. Nhãn không quan sát được bị loại khỏi tập "
          "đánh giá, giống nguyên tắc ở mức giờ (chỉ giữ giờ còn dùng máy)."),
    ("h2", "Bộ đặc trưng"),
    ("p", "M1 chạy lúc 21:00 giờ Việt Nam ngày t để dự đoán ngày t+1. Vì vậy mọi đặc trưng chỉ dùng các ô giờ trước "
          "21:00 của ngày t, kể cả khi tạo tập huấn luyện từ dữ liệu quá khứ. Nếu không cắt đúng mốc này, mô hình sẽ "
          "được nhìn thấy ba giờ cuối ngày mà lúc chạy thật chưa có, cho kết quả đánh giá lạc quan giả tạo. Ngày thiếu "
          "dữ liệu (máy tắt, mất quyền) được coi là thiếu chứ không phải 0 phút."),
    ("table", "Chín nhóm đặc trưng của M1",
     ["Nhóm", "Ví dụ đặc trưng", "Nguồn"],
     [
         ["A. Lịch sử", "Phút ngày t−1, t−7; trung bình, độ lệch chuẩn 7 và 14 ngày; phút đến 21:00 hôm nay và tỷ lệ "
                        "so với cùng mốc 7 ngày trước", "AppUsageHourly"],
         ["B. Lịch", "Thứ dạng sin/cos, cuối tuần, ngày lễ, ngày đi học, mùa thi, nghỉ hè, số ngày tới kỳ nghỉ (chặn "
                     "ở 14)", "Lịch năm học Việt Nam"],
         ["C. Giới hạn", "Giới hạn ngày mai, tỷ lệ giới hạn so với thói quen, đang giảm dần", "TimeLimit"],
         ["D. Thương lượng", "Số lần, số phút xin thêm giờ 7 ngày; tỷ lệ được duyệt; số lần xin hôm nay",
          "TimeExtensionRequest"],
         ["E. Cơ cấu ứng dụng", "Tỷ trọng video, game, mạng xã hội, học tập trong 7 ngày", "AppUsageHourly"],
         ["F. Khuya", "Phút dùng 22:00–06:00 đêm qua, 7 ngày; số đêm thức khuya", "AppUsageHourly"],
         ["G. Giấc ngủ (xấp xỉ)", "Giờ dùng cuối cùng trước 06:00, khoảng nghỉ dài nhất trong đêm", "AppUsageHourly"],
         ["H. Nội dung", "Mức nguy hiểm trung bình, số video mức ≥ 4 trong 7 ngày", "YouTubeLog"],
         ["I. Vị trí", "Phút ở ngoài vùng an toàn trong 7 ngày", "GeofenceEvent"],
     ]),
    ("p", "M2 dùng hai bộ đặc trưng. Mức giờ (đơn vị chấm điểm là một giờ của một trẻ): phút dùng tổng và theo nhóm ứng "
          "dụng, số lần mở, z-score so với cùng giờ cùng loại ngày, cờ giờ khuya, phút của ứng dụng chưa từng dùng quá "
          "10 phút trong 28 ngày trước. Mức ngày: tổng phút, tỷ lệ so với trung bình 28 ngày cùng loại ngày, phút khuya, "
          "giờ dùng nhiều nhất, số giờ có dùng, độ lệch cơ cấu ứng dụng (khoảng cách L1 giữa hai vector tỷ trọng), phút "
          "ứng dụng mới, số video nguy hiểm, số lần xin thêm giờ."),
    ("h2", "Dữ liệu thật và quyền riêng tư"),
    ("p", "Dữ liệu thật của KidFun gồm các bảng AppUsageHourly, TimeLimit, TimeExtensionRequest, YouTubeLog và "
          "BehaviorAlert của các gia đình đã đồng ý dùng thử. Nguyên tắc xử lý:"),
    ("bullets", [
        "Tác vụ học máy chỉ đọc dữ liệu qua một endpoint có khoá bí mật, trả các cột cần thiết, không có tên, email "
        "hay toạ độ.",
                "Kho mã không chứa tên trẻ hay tiêu đề video thật; mọi truy vấn production đều chỉ đọc.",
    ]),
]
