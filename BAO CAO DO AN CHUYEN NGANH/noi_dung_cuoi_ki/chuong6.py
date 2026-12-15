"""Chương 6 — Kiểm thử trên máy thật, độ trễ và chi phí (RQ4), đánh giá trên dữ liệu thật (T8.3)."""

CHUONG_6 = [
    ("h1", "KIỂM THỬ TRÊN MÁY THẬT VÀ DỮ LIỆU THẬT"),
    ("p", "Chương 5 đánh giá mô hình trên dữ liệu có nhãn. Chương này trả lời câu hỏi còn lại: khi chạy trong hệ thống "
          "KidFun thật, trên điện thoại thật, các thành phần có hoạt động đúng không, báo nhanh tới đâu, tốn bao nhiêu, "
          "và kết quả trên dữ liệu thật của một gia đình trông như thế nào."),
    ("h2", "Kiểm thử phần mềm"),
    ("h3", "Kiểm thử tự động"),
    ("table", "Số ca kiểm thử tự động theo thành phần (đếm ngày 15/12/2026)",
     ["Thành phần", "Công cụ", "Số ca", "Nội dung chính"],
     [
         ["Tác vụ học máy (Python)", "pytest", "156", "Đặc trưng, bộ sinh, M1–M4, luật tầng 1, tác vụ ban đêm, "
                                                      "ranh giới ngày giờ Việt Nam"],
         ["Backend (Node.js)", "Jest + Supertest", "≈ 204", "API thu thập, cảnh báo, phản hồi, endpoint cho tác vụ, "
                                                           "phân quyền phụ huynh"],
         ["Ứng dụng trẻ (Kotlin)", "JUnit", "105", "Tách khoảng theo giờ, luật tầng 1 (chung bộ ca với Python), "
                                                  "chọn khung giờ, ghi nhớ cảnh báo đã gửi"],
         ["Ứng dụng phụ huynh (Flutter)", "flutter_test", "77", "Màn cảnh báo, AI Insights, mô hình dữ liệu, các lỗi "
                                                               "đã sửa"],
     ]),
    ("p", "Backend chạy kiểm thử trên một schema PostgreSQL riêng ở máy cục bộ (kidfun_test), không đụng CSDL "
          "production. Bộ ca kiểm thử chung của luật tầng 1 (mục 4.3) bảo đảm bản Kotlin và bản Python cho cùng kết quả "
          "trên mọi ca. Ngoài ra, kịch bản đầu cuối ml/e2e/run_local.sh chạy toàn bộ chuỗi \"nạp dữ liệu mô phỏng → tác "
          "vụ ban đêm → kiểm tra bảng kết quả\" trên CSDL test."),
    ("h3", "Kiểm thử thủ công theo kịch bản"),
    ("p", "Vì các tính năng chạy nền trên Android (WorkManager, dịch vụ trợ năng, Doze) không kiểm tra được đầy đủ bằng "
          "kiểm thử tự động, nhóm viết 19 kịch bản kiểm thử thủ công (docs/flowtest/, đánh số 00–18). Mỗi kịch bản gồm "
          "các bước, kết quả mong đợi và mẫu báo lỗi kèm giờ để đối chiếu log server. Người kiểm thử chạy trên điện "
          "thoại thật và máy ảo Android Studio. Danh sách đầy đủ ở docs/flowtest/README.md. Các kịch "
          "bản liên quan trực tiếp tới đề tài: 01 (bộ thu thập theo giờ; coi như đạt vì production có dữ liệu theo giờ "
          "của 9 trẻ từ 05/11), 02 (cảnh báo tầng 1; chưa có phiếu kết quả, nhưng máy thật đã gửi 37 cảnh báo tầng 1 và "
          "phép đo trên máy ảo đúng 3/3), 11 và 12 (thông báo cảnh báo, phản hồi, xin thêm giờ; đạt), 13 (tab AI "
          "Insights; đạt) và 14 (đo độ trễ và pin; thay bằng phép đo ở mục 6.3)."),
    ("p", "Kịch bản 18 là đợt hồi quy toàn bộ cả hai ứng dụng trước báo cáo cuối kỳ: tài khoản, hồ sơ, ghép nối, đồng hồ, "
          "xin thêm giờ, chặn ứng dụng và website, chế độ đi học, vị trí, vùng an toàn, YouTube, báo cáo và AI Insights. "
          "Đợt này tìm ra 17 lỗi, đã sửa hết trong 17 PR từ #397 đến #413 và kiểm tra lại trên máy ảo. Ví dụ: màn khoá "
          "của trẻ hiển thị sai giờ mở khoá trong khung 00:00–06:00, danh sách ứng dụng phổ biến sai sau nửa đêm, ứng "
          "dụng phụ huynh văng khi Android 15 gửi lệnh khởi động sau khi bị buộc dừng. Phần lớn lỗi nằm ở chức năng có "
          "sẵn của KidFun và đều xoay quanh ranh giới ngày giờ Việt Nam trên server UTC, một loại lỗi chỉ lộ ra trong "
          "khung 00:00–06:59."),
    ("h2", "Tích hợp đầu cuối trên production"),
    ("p", "Các thành phần được triển khai dần lên production theo đúng thứ tự phụ thuộc: bộ thu thập theo giờ (tuần 1, "
          "12–18/10), các mô hình và luật tầng 1 (tuần 2), API dữ liệu cho tác vụ và tính mức thường ngày (tuần 3), "
          "tích hợp đầu cuối gồm tác vụ ban đêm, cảnh báo, phản hồi và tab AI Insights (05–11/11). Đến cuối đồ án, toàn bộ chuỗi chạy thật mỗi ngày: máy trẻ gửi "
          "dữ liệu theo giờ, tác vụ ban đêm dự đoán và chấm điểm, tầng 1 và tầng 2 gửi cảnh báo, phụ huynh nhận thông "
          "báo và phản hồi. Một kịch bản demo (ml/e2e/run_demo.sh) dựng tài khoản minh hoạ với hai trẻ chính và sáu trẻ "
          "nền có dữ liệu mô phỏng, để trình bày đủ mọi màn hình mà không dùng dữ liệu của gia đình thật."),
    ("h2", "Độ trễ cảnh báo hai tầng (RQ4)"),
    ("p", "Kế hoạch ban đầu là người kiểm thử đo độ trễ theo kịch bản 14 (ít nhất 5 lần trên hai dòng máy, kèm đo pin "
          "24 giờ). Do thời gian, phần này được thay bằng ba nguồn số liệu đo được ngay: bảng BehaviorAlert trên "
          "production (cảnh báo thật của cả hai tầng từ 20/10 đến 13/12/2026, chỉ đọc cột thời gian), lịch sử chạy của "
          "tác vụ ban đêm trên GitHub Actions, và một phép đo có kiểm soát trên hai máy ảo (máy trẻ và máy phụ huynh)."),
    ("h3", "Độ trễ trên dữ liệu thật"),
    ("p", "Độ trễ được tính từ đầu giờ (tầng 1) hoặc đầu ngày (tầng 2) có bất thường tới lúc server ghi cảnh báo. Đây là "
          "cận trên, vì bất thường thường bắt đầu muộn hơn đầu giờ hay đầu ngày."),
    ("table", "Độ trễ cảnh báo trên production theo tầng",
     ["Tầng", "Số cảnh báo", "p25", "Trung vị", "p75", "p90", "≤ 60 phút"],
     [
         ["Tầng 1 (khuya + tăng đột biến)", "38", "44 phút", "64 phút", "123 phút", "150 phút", "17/38"],
         ["Tầng 2 (DBSCAN mức ngày)", "6", "52,7 giờ", "52,8 giờ", "53,4 giờ", "55,1 giờ", "0/6"],
     ]),
    ("fig", "rq4_do_tre.png", "Phân bố độ trễ cảnh báo của tầng 1 và tầng 2 trên production (thang log)", 14),
    ("p", "Tầng 1 nhanh hơn tầng 2 khoảng 50 lần khi so trung vị (64 phút so với 52,8 giờ). Kể cả khi tính tầng 2 từ "
          "cuối ngày (cận dưới), tầng 2 vẫn trễ khoảng 28,8 giờ. Khâu gửi thông báo FCM chỉ mất tối đa 2,7 giây ở cả hai "
          "tầng, nên gần như toàn bộ độ trễ nằm ở khâu phát hiện. Tách theo luật trên máy thật: luật khuya 39/47/70 "
          "phút (nhỏ nhất/trung vị/lớn nhất, n = 3), luật tăng đột biến 27/65/178 phút (n = 33)."),
    ("p", "Độ trễ tầng 1 gồm ba phần: thời gian để đủ ngưỡng (khuya ≥ 10 phút, đột biến ≥ 20 phút), thời gian chờ worker "
          "chạy lần kế (WorkManager 30 phút một lần, Android được phép dời khi máy ngủ) và vài giây mạng. Đuôi dài trên "
          "máy thật đến từ luật đột biến cần cộng dồn đủ 20 phút và gấp 3 lần mức thường ngày, và từ Doze dời worker khi "
          "màn hình tắt; nhờ cơ chế xét lại 2 giờ trước, ô giờ bị dời vẫn được báo, chỉ là báo muộn."),
    ("p", "Độ trễ tầng 2 có hai phần. Theo thiết kế, tác vụ hẹn 21:05 giờ Việt Nam và chấm ngày hôm qua (ngày phải đủ "
          "24 giờ mới tính được đặc trưng), nên tối thiểu là 24 giờ + 21 giờ 05 = 45,1 giờ từ đầu ngày. Ngoài ra, lịch "
          "hẹn của GitHub Actions chạy trễ: trên 38 lần chạy từ 05/11 đến 14/12, trễ nhỏ nhất 2,4 giờ, trung vị 7,8 giờ, "
          "p75 10,6 giờ, lớn nhất 22,3 giờ. Cộng lại khoảng 53 giờ, khớp với trung vị đo được. Vậy kể cả khi chuyển tác "
          "vụ sang nơi chạy đúng giờ, tầng 2 vẫn không thể báo sớm hơn khoảng một ngày, và đó là lý do cần tầng 1."),
    ("h3", "Đo có kiểm soát trên máy ảo"),
    ("p", "Đêm 14–15/12/2026, một script điều khiển cả hai máy ảo qua adb: mở trình duyệt trên máy trẻ, cuộn trang mỗi "
          "30 giây trong thời gian dùng rồi tắt màn hình; mỗi 15 giây đọc thanh thông báo của máy phụ huynh và ghi lần "
          "đầu thấy thông báo KidFun. Hồ sơ test chưa có mức thường ngày nên luật khuya chạy ở chế độ 0h–5h."),
    ("table", "Kết quả đo luật khuya trên máy ảo (bản release từ nhánh develop)",
     ["Lần", "Dùng máy (giờ VN)", "Server ghi cảnh báo", "Máy phụ huynh hiện thông báo", "Độ trễ", "Kết quả"],
     [
         ["1", "00:05–00:20", "00:31:54", "00:31:54–58", "26,8 phút", "Đúng 1 cảnh báo"],
         ["2", "01:35–01:50", "02:01:57", "02:01:57–02:02:02", "26,9 phút", "Đúng 1 cảnh báo"],
         ["Đối chứng", "02:15–02:20 (5 phút)", "—", "—", "—", "Không báo (dưới ngưỡng), đúng"],
     ]),
    ("fig", "rq4_emulator.png", "Dòng thời gian của phép đo luật khuya trên máy ảo", 15),
    ("p", "Cả 3/3 lần cho kết quả đúng, không có thông báo thừa trong suốt đêm. Độ trễ khoảng 27 phút tách thành khoảng "
          "10 phút để đủ ngưỡng, khoảng 17 phút chờ worker chạy lần kế (cả hai lần gửi rơi đúng nhịp :01 và :31 của lịch "
          "30 phút, dù màn hình đã tắt) và dưới 1 giây qua server và FCM. Lần 2 cho thấy cơ chế xét lại giờ trước hoạt "
          "động: trẻ dùng máy trong ô 1 giờ, worker chạy lúc 02:01 (đã sang ô 2 giờ) vẫn báo đúng \"lúc 1h\". Máy ảo "
          "không vào Doze sâu như máy thật, nên 27 phút là mức lý tưởng; trên máy thật trung vị luật khuya là 47 phút."),
    ("h2", "Chi phí trên máy trẻ (RQ4)"),
    ("p", "Pin không đo được trên máy ảo, nên phần chi phí dùng hai số đo gián tiếp: số request và số lần đánh thức. "
          "Phần đồ án không thay vòng đồng bộ 5 phút có sẵn mà thêm đúng một worker 30 phút một lần, và tầng 1 chạy ké "
          "trong worker này. Số request của máy trẻ được đếm trong 59 phút từ log của backend (ứng dụng chạy nền, màn "
          "hình sáng)."),
    ("table", "Chi phí của phần đồ án so với phần có sẵn của ứng dụng trẻ, quy ra một ngày",
     ["", "Lần đánh thức / ngày", "Request / ngày"],
     [
         ["Ứng dụng có sẵn", "≥ 1.440 (heartbeat mỗi phút)", "≈ 3.100"],
         ["Phần đồ án", "48 (worker)", "48 + 4 (mức thường ngày) + số cảnh báo ≈ 52"],
         ["Phần đồ án / có sẵn", "≈ 3%", "≈ 1,7%"],
     ]),
    ("p", "Mỗi lần worker chạy mất 0,5–0,6 giây (theo log WorkManager). Worker viết native, không khởi động Flutter "
          "engine, chỉ chạy khi có mạng và Android được phép gộp với tác vụ của ứng dụng khác. Chi phí pin chủ yếu của "
          "ứng dụng trẻ nằm ở các vòng có sẵn (heartbeat 60 giây, đồng bộ 2–5 phút), không nằm ở phần đồ án."),
    ("p", "Trả lời RQ4: tầng 1 báo sau trung vị 64 phút trên dữ liệu thật (khoảng 27 phút trong điều kiện lý tưởng), "
          "nhanh hơn tầng 2 khoảng 50 lần (52,8 giờ), và chỉ thêm khoảng 1,7% số request cùng 48 lần chạy ngắn mỗi ngày. "
          "Mục tiêu \"báo trong vòng một giờ\" đạt được ở khoảng một nửa số cảnh báo (17/38); muốn nhanh hơn phải rút "
          "chu kỳ worker, đổi lại tốn thêm pin. Mức tiêu thụ pin trực tiếp chưa đo được."),
    ("h2", "Đánh giá trên dữ liệu thật (T8.3)"),
    ("p", "Hệ thống có 10 hồ sơ trẻ, nhưng chỉ 2 hồ sơ có dữ liệu theo giờ: một máy thật (gọi là trẻ 4) và một máy ảo "
          "test không dùng để đánh giá. Trong 43 ngày (02/11–14/12/2026), trẻ 4 có dữ liệu 20 ngày, các ngày còn lại máy "
          "offline hoặc không ai dùng; 12 ngày đủ điều kiện cho M1 và 6 ngày cho M2 mức ngày. "
          "Chỉ có một trẻ thật, nên mọi con số dưới đây chỉ mô tả một trường hợp, không phải kiểm định; kiểm định "
          "Wilcoxon theo trẻ cần ít nhất 6 trẻ nên không chạy."),
    ("bullets", [
        "M1: MAE 297,7 phút so với 311,9 phút của MA7 trên 12 ngày, tốt hơn khoảng 4,5%, cùng chiều với kết quả mô "
        "phỏng. Sai số rất lớn vì hành vi thật rất thất thường: trung bình theo tuần dao động từ 64 tới 515 phút mỗi "
        "ngày, máy hay offline nhiều ngày liền. Xác suất dùng hết giờ: chỉ 2/12 ngày dương, Brier 0,31 và AUC 0,20 gần "
        "như không mang thông tin.",
        "Tầng 2: chấm được 6 ngày thì cả 6 bị đánh dấu bất thường. Nguyên nhân có thể là mức thường ngày của trẻ được "
        "tính từ chuỗi có nhiều ngày trống, nên ngày nào có dùng máy cũng lệch xa \"bình thường\". Muốn dùng thực tế, "
        "tầng 2 cần loại ngày máy offline khỏi mức thường ngày.",
        "Tầng 1: 37 cảnh báo (3 khuya, 34 tăng đột biến) trong giai đoạn 20/10–14/12.",
    ]),
    ("table", "Phản hồi của phụ huynh trên cảnh báo thật (hồ sơ máy thật, 20/10–14/12/2026)",
     ["Luật", "Số cảnh báo", "\"Đúng là bất thường\"", "\"Được phép\"", "Tỷ lệ xác nhận đúng"],
     [
         ["Tầng 1 — khuya", "3", "2", "1", "2/3"],
         ["Tầng 1 — tăng đột biến", "34", "12", "22", "35%"],
         ["Tầng 2 — mức ngày", "6", "3", "3", "3/6"],
         ["Tổng", "43", "17", "26", "40%"],
     ]),
    ("p", "Mọi cảnh báo của máy thật đều có phản hồi (43/43), cho thấy nút phản hồi được phụ huynh dùng thật. Phụ huynh "
          "coi khoảng 6/10 cảnh báo là \"được phép\", chủ yếu ở luật tăng đột biến (lý do \"khác\": 19, \"cuối tuần\": "
          "3). Nếu coi \"được phép\" là báo nhầm thì tỷ lệ là 60%, cao hơn 42% của mô phỏng. Tuy vậy \"được phép\" không "
          "hẳn là báo sai: phụ huynh có thể biết bé dùng nhiều và đồng ý."),
    ("fig", "t83_theo_tuan.png", "Cảnh báo tăng đột biến của máy thật theo tuần, chia cho số ngày có dữ liệu", 13),
    ("p", "Về RQ5 trên dữ liệu thật: số cảnh báo tuyệt đối giảm (18 → 5 → 2) sau tuần có 12 phản hồi \"được phép\", "
          "nhưng chia theo số ngày có dữ liệu thì không thấy giảm rõ (1,3; 3,6; 2,5; 2,0 cảnh báo mỗi ngày trên 6, 5, 2, "
          "1 ngày có dữ liệu). Phần lớn mức giảm đến từ việc máy offline nhiều hơn. Tuần 16/11 trẻ dùng trung bình 515 "
          "phút mỗi ngày, gấp khoảng 5 lần các tuần khác, nên số cảnh báo cao tuần đó phản ánh đúng hành vi lạ. Kết "
          "luận: dữ liệu thật chưa đủ để trả lời RQ5; câu trả lời vẫn dựa trên mô phỏng."),
]
