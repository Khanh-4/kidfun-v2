"""Chương 7 — Thảo luận, giới hạn, tiến độ."""

CHUONG_7 = [
    ("h1", "THẢO LUẬN"),
    ("h2", "Trả lời năm câu hỏi nghiên cứu"),
    ("table", "Tóm tắt câu trả lời cho năm câu hỏi nghiên cứu",
     ["RQ", "Câu trả lời", "Bằng chứng chính", "Mức chắc chắn"],
     [
         ["RQ1", "XGBoost (tỷ lệ) tốt nhất khi dữ liệu có cấu trúc; khi chuỗi quá ngắn, không mô hình nào hơn MA7",
          "MAE 32,9 vs 52,3 (mô phỏng, 100/100 trẻ); LiveLab 32/34 người; LSApp XGBoost kém MA7 (p = 0,014)",
          "Cao trên mô phỏng và LiveLab; chưa kiểm chứng trên trẻ thật"],
         ["RQ2", "Có, xác suất sau hiệu chỉnh Platt đủ tin cậy để gửi ở ngưỡng 0,8",
          "AUC 0,855, ECE 0,015; precision 0,92 tại ngưỡng 0,8", "Cao trên mô phỏng; dữ liệu thật quá ít ngày dương"],
         ["RQ3", "Mức giờ: z-score theo ngữ cảnh tốt nhất; mức ngày: DBSCAN tốt nhất; Autoencoder bỏ lỡ dùng khuya",
          "PR-AUC giờ 0,61; ngày 0,767, hơn Isolation Forest 0,117 [0,076; 0,155]",
          "Cao trên mô phỏng; nhãn bất thường do nhóm tự cài"],
         ["RQ4", "Tầng 1 nhanh hơn tầng 2 khoảng 50 lần, thêm khoảng 1,7% request",
          "Trung vị 64 phút vs 52,8 giờ (production); 27 phút trên máy ảo", "Trung bình: một máy thật, chưa đo pin"],
         ["RQ5", "Phản hồi giảm 45% số cảnh báo, recall chỉ mất 1 điểm",
          "0,59 → 0,33 cảnh báo/trẻ/tuần (mô phỏng); bền với 10–20% bấm nhầm",
          "Trung bình: dữ liệu thật chưa đủ để xác nhận"],
     ]),
    ("h2", "Những điều rút ra"),
    ("bullets", [
        "Mô hình cơ sở mạnh hơn kỳ vọng. MA7 hầu như không thua trên dữ liệu người lớn ngắn và nhiễu. Không có kiểm định "
        "thống kê, một bảng MAE đơn lẻ dễ dẫn tới kết luận sai (LSApp: XGBoost chỉ kém MA7 khoảng 4 phút trên bảng MAE, "
        "nhưng kiểm định cho thấy kém có ý nghĩa thống kê).",
        "Đơn giản thường thắng ở mức giờ. z-score theo ngữ cảnh của chính trẻ tốt hơn Isolation Forest và Autoencoder. "
        "Bất thường trong hành vi dùng máy chủ yếu mang tính ngữ cảnh, nên mô hình nào biết đúng ngữ cảnh (giờ, loại "
        "ngày, thói quen riêng) sẽ có lợi thế hơn mô hình phức tạp nhưng không biết ngữ cảnh.",
        "Kiến trúc quyết định nhiều hơn mô hình. Con số quan trọng nhất với phụ huynh là cảnh báo đến sau bao lâu; con "
        "số này do vị trí chạy (máy trẻ hay tác vụ ban đêm) quyết định, không do việc chọn Isolation Forest hay DBSCAN.",
        "Nhãn và cách đo quan trọng ngang mô hình. Hai cải thiện lớn nhất của đề tài không đến từ mô hình mà từ sửa "
        "nhãn: nhãn \"dùng hết giờ\" có biên 5 phút (AUC 0,726 → 0,855) và loại nhãn binge không quan sát được (PR-AUC "
        "DBSCAN 0,70 → 0,767).",
        "Cá nhân hoá luật trước, phản hồi sau. Khung khuya cố định cho 92% báo nhầm và phản hồi không cứu được; cá nhân "
        "hoá theo thói quen của trẻ mới là bước giảm báo nhầm chính, phản hồi tinh chỉnh tiếp.",
    ]),
    ("h2", "Các mối đe doạ đến tính hợp lệ"),
    ("h3", "Tính hợp lệ bên ngoài"),
    ("bullets", [
        "Phần lớn kết quả định lượng dựa trên dữ liệu mô phỏng do chính nhóm thiết kế. Mô hình được đánh giá trên đúng "
        "cấu trúc mà bộ sinh đã cài (chu kỳ tuần, lịch, giới hạn), nên kết quả mô phỏng là cận trên của hiệu năng thật. "
        "Chênh lệch này đã thấy ở dữ liệu thật: MAE gần 300 phút so với 33 phút trên mô phỏng.",
        "Ba bộ dữ liệu công khai đều của người lớn hoặc sinh viên ở Mỹ, không phải trẻ em Việt Nam.",
        "Dữ liệu thật chỉ có một trẻ trong 20 ngày có dữ liệu, không đủ cho bất kỳ kết luận định lượng nào.",
    ]),
    ("h3", "Tính hợp lệ bên trong"),
    ("bullets", [
        "Nhãn bất thường do nhóm cài, nên đánh giá M2 đo khả năng tìm đúng loại bất thường đã định nghĩa trước. Bất "
        "thường thật có thể có dạng khác.",
        "Siêu tham số của LSTM và Autoencoder chưa được dò kỹ; chúng có thể tốt hơn nếu được tinh chỉnh thêm. Kết luận "
        "\"XGBoost tốt nhất\" vì vậy là kết luận trong điều kiện thời gian của đồ án.",
        "Ngưỡng luật tầng 1 (10 phút, gấp 3 lần, 20 phút) được chọn bằng tay từ quan sát dữ liệu mô phỏng, không qua tối "
        "ưu hoá.",
    ]),
    ("h3", "Tính hợp lệ của phép đo"),
    ("bullets", [
        "Độ trễ được tính từ đầu giờ hay đầu ngày có bất thường, là cận trên của độ trễ thật.",
        "Chi phí pin không đo trực tiếp; số request và số lần đánh thức chỉ là đại lượng gián tiếp.",
        "\"Được phép\" của phụ huynh không đồng nghĩa với báo nhầm, nên tỷ lệ 60% trên dữ liệu thật không so trực tiếp "
        "được với tỷ lệ báo nhầm trên mô phỏng.",
    ]),
    ("h2", "Những phần đã lược bỏ so với kế hoạch"),
    ("bullets", [
        "Apriori cho M3: bỏ, để dành thời gian cho tích hợp và kiểm thử trên máy thật.",
        "Đo pin 24 giờ và đo độ trễ theo kịch bản 14: thay bằng dữ liệu production (n = 38), phép đo trên máy ảo, số "
        "request và số lần đánh thức, vì người kiểm thử không đủ thời gian và máy ảo không đo được pin.",
        "Khảo sát phụ huynh (T8.5): bỏ theo quyết định của nhóm ngày 14/12 do không đủ số gia đình tham gia.",
        "Bộ dữ liệu Tsinghua: thay bằng LiveLab vì chỉ có 1 tuần mỗi người và không có thời lượng dùng ứng dụng.",
    ]),
    ("h2", "Tiến độ thực hiện"),
    ("p", "Đồ án thực hiện trong 9 tuần, từ 12/10 đến 13/12/2026. Phần học máy (T1–T6) hoàn thành nhanh hơn kế hoạch "
          "nhờ làm song song bộ sinh mô phỏng và mô hình ngay từ tuần 2. Thời gian còn lại dồn cho tích hợp và kiểm thử "
          "trên máy thật, phần tốn công hơn dự kiến: nhiều lỗi chỉ xuất hiện trên điện thoại thật (Doze, hãng tắt ứng "
          "dụng nền, ranh giới ngày giờ Việt Nam), phải sửa qua nhiều vòng kiểm thử với người kiểm thử. Toàn bộ thay đổi "
          "đi qua nhánh riêng và pull request, từ PR #300 đến #416."),
    ("fig", "tien_do_cuoi.png", "Tiến độ thực hiện theo tuần: kế hoạch và thực tế", 15),
]
