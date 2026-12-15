"""Chương 5 — Kết quả thực nghiệm (RQ1, RQ2, RQ3, RQ5 trên mô phỏng, M3, M4)."""

CHUONG_5 = [
    ("h1", "KẾT QUẢ THỰC NGHIỆM"),
    ("p", "Chương này trình bày kết quả của bốn module trên dữ liệu mô phỏng và ba bộ dữ liệu công khai. Mọi con số đều "
          "lấy từ các báo cáo sinh tự động trong thư mục ml/reports/ của kho mã và có thể chạy lại bằng các lệnh ghi "
          "trong docs/thesis/. Kết quả trên dữ liệu thật và máy thật ở chương 6."),
    ("h2", "M1: dự đoán số phút ngày mai (RQ1)"),
    ("h3", "Kết quả trên dữ liệu mô phỏng"),
    ("p", "Tập kiểm tra gồm 17.955 dự đoán của 100 trẻ, từ 02/03/2026 đến 31/08/2026, theo giao thức walk-forward theo "
          "tuần. Bảng 5.1 và Hình 5.1 so sánh bảy mô hình."),
    ("table", "So sánh bảy mô hình dự đoán số phút ngày mai trên dữ liệu mô phỏng",
     ["Mô hình", "MAE (phút)", "RMSE (phút)", "WAPE", "Thời gian chạy (giây)"],
     [
         ["XGBoost (tỷ lệ)", "32,9", "55,1", "13,1%", "29,5"],
         ["XGBoost (tuyệt đối)", "33,5", "55,2", "13,3%", "31,1"],
         ["LSTM", "36,8", "59,2", "14,6%", "61,4"],
         ["Prophet", "37,4", "60,3", "14,9%", "69,5"],
         ["Seasonal naive", "51,4", "87,3", "20,4%", "0"],
         ["MA7", "52,3", "81,5", "20,8%", "0"],
         ["Naive", "68,6", "107,9", "26,8%", "0"],
     ]),
    ("fig", "m1_mae.png", "MAE của các mô hình M1 trên bốn bộ dữ liệu", 15),
    ("p", "XGBoost biến thể tỷ lệ tốt nhất, giảm MAE 37% so với MA7 (32,9 so với 52,3 phút). Mọi mô hình học máy đều "
          "vượt rõ ba mô hình cơ sở. Khác với dữ liệu người lớn, seasonal naive ở đây tốt hơn MA7 một chút về MAE, phản "
          "ánh chu kỳ tuần mạnh mà bộ sinh cài vào (ngày đi học khác cuối tuần 1,45 lần). LSTM và Prophet đứng giữa; "
          "thời gian chạy của chúng gấp đôi XGBoost trên cùng máy."),
    ("p", "Theo nhóm tuổi, MAE của XGBoost là 18,9 / 29,1 / 34,9 / 55,9 phút (3–5 / 6–10 / 11–14 / 15–17 tuổi), so với "
          "25,1 / 41,8 / 58,8 / 98,1 phút của MA7. Sai số tăng theo tuổi vì trẻ lớn dùng máy nhiều hơn (mức nền 442 phút ở nhóm 15–17 so với 82 phút ở nhóm "
          "3–5); tính theo phần trăm, các nhóm tương đương nhau. Cuối tuần khó dự đoán nhất. Đáng chú ý, MA7 sai nhiều "
          "nhất ở cuối tuần (74,1 phút, so với 43,9 của XGBoost) vì trung bình bảy ngày bị kéo xuống bởi năm ngày đi học, trong khi XGBoost "
          "biết ngày mai là thứ Bảy qua nhóm đặc trưng lịch."),
    ("h3", "Kết quả trên dữ liệu công khai"),
    ("table", "MAE (phút) của M1 trên ba bộ dữ liệu công khai",
     ["Mô hình", "LSApp", "StudentLife", "LiveLab"],
     [
         ["LSTM", "80,2", "142,3", "50,0"],
         ["XGBoost (tỷ lệ)", "85,6", "148,4", "50,3"],
         ["XGBoost (tuyệt đối)", "83,9", "—", "—"],
         ["Prophet", "85,8", "—", "54,8"],
         ["MA7", "81,4", "148,0", "53,2"],
     ]),
    ("p", "Trên dữ liệu người lớn, bức tranh khác hẳn. Ở LSApp (trung vị 5 ngày mỗi người) và StudentLife (chu kỳ tuần "
          "yếu, số phút chỉ là chỉ số hoạt động gián tiếp), mọi mô hình đều chỉ ngang MA7. Ở LiveLab, nơi mỗi người có "
          "chuỗi gần một năm, LSTM và XGBoost giảm MAE khoảng 3 phút so với MA7. Bảng 5.3 kiểm tra xem các khác biệt "
          "này có ý nghĩa thống kê hay không."),
    ("h3", "Kiểm định thống kê"),
    ("table", "Kiểm định Wilcoxon cặp trên MAE theo người, so với MA7 (hiệu chỉnh Holm)",
     ["Bộ dữ liệu", "So sánh", "Số người thắng MA7", "ΔMAE [KTC 95%]", "p (Holm)"],
     [
         ["Mô phỏng", "XGBoost vs MA7", "100/100", "−19,3 [−22,8; −16,0]", "< 0,001"],
         ["Mô phỏng", "LSTM vs MA7", "100/100", "−15,4 [−18,2; −12,8]", "< 0,001"],
         ["LiveLab", "XGBoost vs MA7", "32/34", "−2,9", "< 0,001"],
         ["LiveLab", "LSTM vs MA7", "31/34", "−3,3", "< 0,001"],
         ["StudentLife", "LSTM vs MA7", "29/46", "−6,8", "0,048"],
         ["StudentLife", "XGBoost vs MA7", "23/46", "+0,4", "0,657"],
         ["LSApp", "XGBoost vs MA7", "36/89", "+4,2 [+1,5; +7,1]", "0,014 (kém hơn)"],
         ["LSApp", "LSTM vs MA7", "45/89", "−0,2", "0,696"],
     ]),
    ("p", "Kết quả kiểm định trả lời RQ1 một cách có điều kiện. Mô hình học máy thật sự tốt hơn MA7 khi có đủ hai yếu "
          "tố: chuỗi đủ dài và tín hiệu có cấu trúc (chu kỳ tuần, lịch, giới hạn). Trên dữ liệu mô phỏng, cả 100 trẻ "
          "đều được dự đoán tốt hơn; trên LiveLab, 32/34 người. Khi chuỗi quá ngắn như LSApp, XGBoost còn kém MA7 có ý "
          "nghĩa thống kê (p = 0,014): mô hình dùng chung học theo những người có nhiều dữ liệu và áp sai cho người có "
          "ít. Với StudentLife, LSTM chỉ vừa qua ngưỡng 5% sau hiệu chỉnh. Hệ quả cho triển khai: KidFun cần một mốc "
          "tối thiểu về số ngày dữ liệu trước khi đưa dự đoán của mô hình ra (đề tài chọn 7 ngày), và với trẻ mới thì "
          "MA7 là phương án dự phòng hợp lý."),
    ("h3", "Phân tích loại bỏ nhóm đặc trưng"),
    ("table", "Ảnh hưởng của từng nhóm đặc trưng tới MAE của XGBoost (mô phỏng, mốc đầy đủ 33,6 phút)",
     ["Cấu hình", "MAE (phút)", "ΔMAE so với đầy đủ"],
     [
         ["Chỉ nhóm A (lịch sử)", "37,3", "+3,7"],
         ["Bỏ A. Lịch sử", "36,3", "+2,6"],
         ["Bỏ B. Lịch", "35,9", "+2,2"],
         ["Bỏ C. Giới hạn", "34,3", "+0,6"],
         ["Bỏ E, F, G (cơ cấu ứng dụng, khuya, giấc ngủ)", "33,6–33,8", "≤ +0,1"],
         ["Bỏ D, H, I (thương lượng, nội dung, vị trí)", "≈ 33,6", "≤ ±0,1"],
     ]),
    ("p", "Lịch sử và lịch là hai nhóm quan trọng nhất; giới hạn của phụ huynh đứng thứ ba. Các nhóm còn lại gần như "
          "không đóng góp cho bài toán số phút. Nhóm vị trí (I) được thêm ở tuần 6 cũng không giúp gì. Điều này hợp lý "
          "vì bộ sinh chỉ cho việc ra ngoài làm giảm dùng máy vào giờ vốn đã ít dùng. Nhóm đặc trưng không giúp M1 vẫn "
          "có thể có ích cho M2 (khuya, nội dung) hoặc cho câu giải thích."),
    ("h2", "M1: xác suất dùng hết giờ (RQ2)"),
    ("p", "Tập kiểm tra gồm 12.938 ngày của các trẻ có giới hạn, 62,8% số ngày trẻ dùng hết giờ (dùng ≥ giới hạn − 5 "
          "phút). Nhãn ban đầu là \"dùng ≥ giới hạn\" cho AUC 0,726, Brier 0,192, ECE 0,040. Phân tích lỗi cho thấy "
          "nhiều ngày trẻ dừng chỉ 1–4 phút trước giới hạn, do khoảng 30 phút giữa hai lần đồng bộ của máy trẻ. Đổi "
          "sang nhãn có biên 5 phút phản ánh đúng ý nghĩa \"chạm giới hạn\" hơn."),
    ("table", "So sánh các cách tính xác suất dùng hết giờ ngày mai (mô phỏng)",
     ["Phương pháp", "ROC-AUC", "Brier", "ECE"],
     [
         ["So MA7 với giới hạn (cơ sở)", "0,733", "0,235", "0,136"],
         ["Hồi quy số phút rồi suy xác suất từ phần dư", "0,836", "0,177", "0,144"],
         ["XGBoost phân loại, không hiệu chỉnh", "0,861", "0,146", "0,020"],
         ["XGBoost + isotonic", "0,853", "0,149", "0,014"],
         ["XGBoost + Platt", "0,855", "0,149", "0,017"],
         ["XGBoost + Platt, kẹp theo số phút dự đoán (gói triển khai)", "0,855", "0,149", "0,015"],
     ]),
    ("fig", "m1_tin_cay.png", "Biểu đồ tin cậy của xác suất dùng hết giờ (XGBoost + Platt, mô phỏng)", 11),
    ("p", "XGBoost phân loại có AUC cao nhất, nhưng gói triển khai dùng bản hiệu chỉnh Platt vì hai lý do. Thứ nhất, "
          "xác suất đúng nghĩa: Hình 5.2 cho thấy trong năm khoảng xác suất, tỷ lệ thực tế khớp với dự đoán tới hai chữ "
          "số thập phân (ví dụ khoảng 0,8–1,0: dự đoán 0,921, thực tế 0,922 trên 5.083 ngày). Thứ hai, isotonic gộp "
          "nhiều điểm số vào cùng một mức nên nhiều trẻ khác nhau nhận đúng một con số, khó giải thích với phụ huynh. "
          "Cuối cùng, xác suất được kẹp cho nhất quán với số phút dự đoán (dự đoán vượt giới hạn thì xác suất ít nhất "
          "0,5 và ngược lại), để thẻ \"Ngày mai\" không nói hai điều trái nhau."),
    ("p", "Tại ngưỡng gửi cảnh báo 0,8, precision 0,92 và recall 0,57: khi hệ thống báo \"ngày mai bé có khả năng dùng "
          "hết giờ\" thì đúng khoảng 9 trên 10 lần, và bắt được hơn một nửa số ngày dùng hết giờ. Trung bình mỗi trẻ "
          "nhận khoảng 2,7 cảnh báo mỗi tuần. Ngưỡng cao được chọn có chủ đích: cảnh báo sai làm phụ huynh mất tin "
          "tưởng nhanh hơn cảnh báo bỏ sót."),
    ("p", "Một thí nghiệm bổ sung (m1_fresh_children) kiểm tra trẻ mới liên kết, có ít ngày dữ liệu. Đặc trưng "
          "history_days (số ngày đã có dữ liệu) làm ECE xấu đi với nhóm này, vì mô hình học được rằng \"ít ngày\" đi "
          "kèm một kiểu hành vi trong dữ liệu mô phỏng mà dữ liệu thật không có; bỏ đặc trưng này cải thiện ECE. Với "
          "nhóm trẻ mô phỏng bắt đầu từ tháng 10, chỉ khoảng 6% số ngày có xác suất ≥ 0,8, nên trẻ mới nhận rất ít "
          "cảnh báo M1."),
    ("h2", "M2: phát hiện bất thường (RQ3)"),
    ("h3", "Mức giờ"),
    ("p", "Tập kiểm tra mức giờ gồm 174.369 giờ có dùng máy, trong đó 676 giờ bất thường (0,39%). Ngưỡng của mỗi bộ "
          "phát hiện chọn theo ngân sách 1% số giờ trên tập huấn luyện."),
    ("table", "Kết quả phát hiện bất thường mức giờ (mô phỏng)",
     ["Bộ phát hiện", "PR-AUC [KTC 95%]", "Precision", "Recall", "F1", "Recall loại khuya"],
     [
         ["z-score theo ngữ cảnh", "0,61 [0,54; 0,69]", "0,33", "0,66", "0,44", "0,96"],
         ["Isolation Forest", "0,59", "0,08", "0,74", "0,15", "1,00"],
         ["Luật tầng 1", "0,54", "0,19", "0,66", "0,29", "0,99"],
         ["Autoencoder", "0,36", "0,12", "0,61", "0,20", "0,42"],
     ]),
    ("fig", "m2_prauc.png", "PR-AUC của các bộ phát hiện bất thường ở mức giờ và mức ngày", 15),
    ("p", "Ở mức giờ, z-score đơn giản theo ngữ cảnh (cùng giờ, cùng loại ngày của chính trẻ) tốt nhất cả về PR-AUC lẫn "
          "F1. Isolation Forest có recall cao nhưng precision chỉ 0,08, tức cứ 12 cảnh báo mới có 1 đúng. Autoencoder "
          "kém nhất và gần như bỏ lỡ dùng khuya (recall 0,42): sai số tái tạo bị chi phối bởi các giờ dùng nhiều, còn "
          "20–55 phút lúc 2 giờ sáng không tạo sai số tái tạo lớn. Luật tầng 1 có PR-AUC thấp hơn z-score nhưng bắt "
          "gần hết dùng khuya (0,99) và chạy được trên điện thoại mà không cần mô hình. Đây là cơ sở để giữ luật cho "
          "tầng 1 và đẩy mô hình về tầng 2."),
    ("h3", "Mức ngày"),
    ("p", "Tập kiểm tra mức ngày gồm 17.854 ngày, 845 ngày bất thường. Lần chấm đầu, DBSCAN đạt PR-AUC 0,70, Isolation "
          "Forest 0,60, Autoencoder 0,51, luật mức ngày 0,18 và tỷ lệ so với thường ngày 0,13. Phân tích lỗi phát hiện "
          "vấn đề nhãn binge_day nêu ở mục 3.3: phần lớn ngày \"dùng gấp 2,5 lần\" của trẻ có giới hạn đã bị máy chặn "
          "nên không thể phát hiện. Sau khi loại nhãn không quan sát được:"),
    ("table", "Kết quả phát hiện bất thường mức ngày sau khi làm sạch nhãn (mô phỏng)",
     ["Bộ phát hiện", "PR-AUC [KTC 95%]", "Recall", "Recall loại binge"],
     [
         ["DBSCAN (khoảng cách tới điểm lõi)", "0,767 [0,711; 0,820]", "0,862", "0,49"],
         ["Isolation Forest", "0,649", "0,709", "—"],
     ]),
    ("p", "DBSCAN hơn Isolation Forest 0,117 điểm PR-AUC, KTC 95% bootstrap theo người [0,076; 0,155] không chứa 0, nên "
          "khác biệt có ý nghĩa. Recall loại binge tăng từ 0,27 lên 0,49 khi chỉ chấm các ngày thật sự quan sát được. "
          "DBSCAN được chọn cho tầng 2. Cách giải thích trực quan: một ngày bình thường của trẻ thuộc một trong vài "
          "\"kiểu ngày\" quen thuộc (ngày học, cuối tuần, ngày nghỉ), và ngày bất thường nằm xa mọi kiểu đó."),
    ("h3", "Độ đúng của câu giải thích"),
    ("table", "Tỷ lệ câu giải thích nói đúng loại bất thường thật (mô phỏng)",
     ["Loại bất thường", "Mức giờ", "Mức ngày"],
     [
         ["Dùng khuya", "99%", "88%"],
         ["Ứng dụng mới", "86%", "77%"],
         ["Tăng đột biến", "84%", "52%"],
         ["Nội dung nguy hiểm", "—", "100%"],
         ["Cả ngày dùng nhiều", "—", "30%"],
     ]),
    ("p", "Câu giải thích được sinh từ đặc trưng lệch nhiều nhất, sau đó so với loại bất thường cài trong dữ liệu. Ở "
          "mức giờ, câu đúng loại 84–99%. Ở mức ngày, binge chỉ 30% vì một ngày dùng nhiều gấp 2,5 lần thường cũng làm "
          "lệch các đặc trưng khác (khuya, nhóm ứng dụng) và câu giải thích chọn nhầm đặc trưng đó. Đây là điểm cần cải "
          "thiện: ưu tiên đặc trưng \"tổng phút\" khi nhiều đặc trưng cùng lệch."),
    ("h2", "Luật khuya cá nhân hoá và vòng phản hồi (RQ5 trên mô phỏng)"),
    ("p", "Khi chạy luật tầng 1 trên 26 tuần mô phỏng, luật khuya với khung 22 giờ cố định cho 92% báo nhầm: trẻ 11–17 "
          "tuổi có giờ ngủ thường lệ 22–23 giờ nên giờ 22 là giờ dùng máy bình thường của các em. Thêm điều kiện \"mức "
          "thường ngày của trẻ ở giờ đó không quá 3 phút\" (luật cá nhân hoá) giảm báo nhầm xuống 42%. Sau đó, vòng "
          "phản hồi được mô phỏng bằng cách giả định phụ huynh bấm \"Được phép\" cho cảnh báo sai và \"Đúng\" cho cảnh "
          "báo đúng."),
    ("table", "Mô phỏng vòng phản hồi trên 26 tuần (luật tầng 1)",
     ["Cấu hình", "Báo nhầm 4 tuần đầu", "Báo nhầm 4 tuần cuối", "Cảnh báo / trẻ / tuần (cuối)", "Recall"],
     [
         ["Khung cố định", "93%", "92", "2,02", "0,83"],
         ["Khung cố định + phản hồi", "92%", "88", "1,30", "0,82"],
         ["Cá nhân hoá", "42%", "72", "0,59", "0,83"],
         ["Cá nhân hoá + phản hồi", "41%", "51", "0,33", "0,82"],
         ["Cá nhân hoá + phản hồi, 10–20% phụ huynh bấm nhầm", "41%", "50", "0,32", "0,82"],
     ]),
    ("p", "Mô phỏng giả định phụ huynh trả lời 70% số cảnh báo. Hai cơ chế bổ trợ nhau. Cá nhân hoá luật giảm tỷ lệ báo "
          "nhầm ở 4 tuần đầu từ 93% xuống 42%. Tuy vậy, không có phản hồi thì tỷ lệ này tăng lên 72% ở 4 tuần cuối, do "
          "thói quen trẻ thay đổi theo mùa (nghỉ hè) trong khi ngưỡng giữ nguyên. Phản hồi kéo tỷ lệ báo nhầm cuối kỳ "
          "về 51% và giảm số cảnh báo từ 0,59 xuống 0,33 mỗi trẻ mỗi tuần (khoảng 45%), trong khi recall chỉ mất 1 "
          "điểm (0,83 xuống 0,82). Kết quả gần như không đổi khi 10–20% phụ huynh bấm nhầm, nhờ giới hạn 2 lần nới "
          "mỗi tổ hợp (loại ngày, nhóm ứng dụng)."),
    ("h2", "M3: khai phá mẫu thói quen"),
    ("p", "M3 có hai phần. Heatmap thứ × giờ 4 tuần gần nhất được backend tính trực tiếp từ AppUsageHourly cho mọi trẻ. "
          "Nhóm thói quen được tính bằng K-Means trên một vector cho mỗi trẻ: phân bố 24 giờ của ngày đi học và của ngày "
          "không đi học (tỷ lệ, 48 chiều), cơ cấu nhóm ứng dụng, tỷ lệ dùng khuya, tỷ số ngày nghỉ / ngày học và "
          "log mức dùng trung bình; các chiều được chuẩn hoá trước khi phân cụm."),
    ("bullets", [
        "Chọn k = 3 theo silhouette (0,24). Silhouette thấp cho thấy các nhóm chồng lấn nhiều; đây là điều thường gặp "
        "với dữ liệu hành vi, nên M3 chỉ dùng nhóm để mô tả, không dùng để ra quyết định.",
        "ARI giữa nhóm tìm được và nhóm tuổi là 0,34: nhóm thói quen có liên quan đến tuổi nhưng không trùng khớp, tức "
        "là mang thông tin riêng.",
        "Ba nhóm có 33, 32 và 35 trẻ, dùng trung bình 134, 143 và 402 phút mỗi ngày. Hai nhóm đầu hầu như không dùng "
        "khuya (tỷ lệ khuya 0,5% và 1,2%) và có mức dùng gần nhau nhưng khác cơ cấu (nhóm 0 phổ biến ở trẻ 6–10 tuổi, "
        "ít mạng xã hội; nhóm 1 phổ biến ở trẻ 3–5 tuổi). Nhóm 2 hay dùng khuya (11%), nghiêng về mạng xã hội, phổ "
        "biến ở trẻ 15–17 tuổi.",
    ]),
    ("h2", "M4: gợi ý cho phụ huynh"),
    ("p", "M4 là hệ luật, không phải mô hình học máy. Mỗi gợi ý có điều kiện kích hoạt rõ ràng, một câu đề xuất và "
          "nguồn tham khảo khi có. Trên 100 trẻ mô phỏng, 49 trẻ nhận ít nhất một gợi ý: giảm dần giới hạn 20 trẻ (chạm giới "
          "hạn ở ≥ 50% ngày đi học và xin thêm ≥ 2 lần/tuần), đặt giới hạn 18 trẻ (chưa có giới hạn), khuyến nghị WHO 10 "
          "trẻ (trẻ 3–5 tuổi chưa có giới hạn, dùng quá 1 giờ/ngày [7]) và giới hạn game 3 trẻ (game chiếm ≥ 50% thời "
          "gian)."),
    ("p", "Nguyên tắc của M4 là không tự thay đổi cài đặt: gợi ý chỉ hiển thị trong tab AI Insights, phụ huynh tự quyết "
          "và tự thao tác. Do là hệ luật, M4 không có chỉ số độ chính xác; việc đánh giá gợi ý có hữu ích hay không cần "
          "khảo sát phụ huynh, phần đã được lược bỏ (chương 7)."),
]
