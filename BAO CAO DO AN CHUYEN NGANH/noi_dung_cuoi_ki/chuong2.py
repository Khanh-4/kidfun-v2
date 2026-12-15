"""Chương 2 — Cơ sở lý thuyết và phương pháp đánh giá."""

CHUONG_2 = [
    ("h1", "CƠ SỞ LÝ THUYẾT VÀ PHƯƠNG PHÁP ĐÁNH GIÁ"),
    ("p", "Chương này trình bày các phương pháp được dùng trong bốn module và giao thức đánh giá chung. Ký hiệu: yₜ là "
          "tổng số phút trẻ dùng máy trong ngày t, ŷₜ là giá trị dự đoán, L là giới hạn phụ huynh đặt cho ngày đó."),
    ("h2", "Dự báo chuỗi thời gian"),
    ("h3", "Mô hình cơ sở"),
    ("p", "Ba mô hình cơ sở không cần huấn luyện được dùng làm mốc mà mọi mô hình học máy phải vượt [31]:"),
    ("eq", "Naive:  ŷₜ₊₁ = yₜ        Seasonal naive:  ŷₜ₊₁ = yₜ₋₆        MA7:  ŷₜ₊₁ = (1/7) · Σᵢ₌₀..₆ yₜ₋ᵢ"),
    ("p", "Naive giả định ngày mai giống hôm nay. Seasonal naive giả định ngày mai giống cùng thứ của tuần trước, hợp "
          "với dữ liệu có chu kỳ tuần mạnh. MA7 lấy trung bình bảy ngày gần nhất, làm mượt nhiễu từng ngày nhưng phản "
          "ứng chậm với thay đổi. Kết quả EDA ở chương 3 cho thấy MA7 là mốc khó vượt nhất trên dữ liệu người lớn."),
    ("h3", "XGBoost"),
    ("p", "XGBoost [11] là một cài đặt của gradient boosting [38]: mô hình là tổng của K cây hồi quy, mỗi cây mới được "
          "học để sửa phần sai số còn lại của các cây trước. Hàm mục tiêu ở bước k gồm sai số trên dữ liệu và một số "
          "hạng phạt độ phức tạp của cây:"),
    ("eq", "ŷ = Σₖ fₖ(x),     Obj = Σᵢ l(yᵢ, ŷᵢ) + Σₖ [ γ·Tₖ + ½·λ·‖wₖ‖² ]"),
    ("p", "trong đó Tₖ là số lá và wₖ là vector giá trị lá của cây k. XGBoost làm việc trên bảng đặc trưng nên dễ đưa "
          "các tín hiệu ngoài chuỗi như lịch học, giới hạn của phụ huynh hay số lần xin thêm giờ vào mô hình. Đề tài "
          "dùng một mô hình chung cho mọi trẻ thay vì mỗi trẻ một mô hình, với hai biến thể mục tiêu: dự đoán trực "
          "tiếp số phút (\"tuyệt đối\") và dự đoán tỷ lệ so với mức thường ngày của chính trẻ rồi nhân ngược lại "
          "(\"tỷ lệ\"). Biến thể tỷ lệ giúp một mô hình dùng chung được cho trẻ dùng 60 phút và trẻ dùng 400 phút mỗi "
          "ngày."),
    ("h3", "Prophet"),
    ("p", "Prophet [12] phân rã chuỗi thành các thành phần cộng tính: y(t) = g(t) + s(t) + h(t) + εₜ, với g là xu "
          "hướng tuyến tính từng đoạn, s là mùa vụ biểu diễn bằng chuỗi Fourier (ở đây là chu kỳ tuần), h là hiệu ứng "
          "ngày lễ. Đề tài đưa vào lịch ngày lễ và kỳ nghỉ của Việt Nam. Prophet học riêng cho từng người nên cần chuỗi "
          "đủ dài, và không dùng được các đặc trưng như giới hạn hay số lần xin thêm giờ một cách tự nhiên."),
    ("h3", "LSTM"),
    ("p", "LSTM [13] là mạng hồi quy có ô nhớ cₜ và ba cổng (quên fₜ, vào iₜ, ra oₜ) điều khiển việc giữ hay quên "
          "thông tin qua các bước thời gian:"),
    ("eq", "cₜ = fₜ ⊙ cₜ₋₁ + iₜ ⊙ tanh(W_c·[hₜ₋₁, xₜ] + b_c),     hₜ = oₜ ⊙ tanh(cₜ)"),
    ("p", "Mạng dùng trong đề tài đọc chuỗi 14 ngày gần nhất (số phút đã chuẩn hoá theo từng người cùng các cờ lịch), "
          "một lớp 32 nút ẩn, huấn luyện 12 epoch, dùng chung cho mọi người. Siêu tham số chưa được dò kỹ; đây là một "
          "hạn chế được nêu ở chương 7."),
    ("h2", "Xác suất và hiệu chỉnh xác suất"),
    ("p", "Bên cạnh số phút, phụ huynh cần biết khả năng ngày mai trẻ dùng hết giới hạn. Đây là bài toán phân loại nhị "
          "phân với nhãn z = 1 nếu y ≥ L − 5 phút. Một mô hình phân loại cho điểm số s ∈ [0, 1], nhưng điểm số này "
          "chưa chắc là xác suất đúng nghĩa: mô hình nói \"80%\" thì trong thực tế có đúng khoảng 80% số ngày như vậy "
          "trẻ dùng hết giờ hay không. Tính chất này gọi là hiệu chỉnh (calibration)."),
    ("bullets", [
        "Platt scaling [20]: học một hồi quy logistic trên điểm số, p = 1 / (1 + exp(a·s + b)), với a, b ước lượng "
        "trên tập hiệu chỉnh. Cho xác suất liên tục, ít tham số.",
        "Hồi quy isotonic [21]: học một hàm bậc thang không giảm từ điểm số sang xác suất. Linh hoạt hơn nhưng gộp "
        "nhiều điểm số khác nhau vào cùng một mức, nên hai trẻ rất khác nhau có thể nhận cùng một xác suất.",
    ]),
    ("p", "Chất lượng xác suất được đo bằng ba chỉ số. ROC-AUC đo khả năng xếp hạng (ngày dùng hết giờ có điểm cao hơn "
          "ngày không). Brier score [23] là sai số bình phương trung bình giữa xác suất và nhãn. ECE [22] chia xác suất "
          "thành M khoảng, so xác suất trung bình với tỷ lệ thực tế trong từng khoảng:"),
    ("eq", "Brier = (1/n) · Σᵢ (pᵢ − zᵢ)²,     ECE = Σₘ (|Bₘ| / n) · | acc(Bₘ) − conf(Bₘ) |"),
    ("h2", "Phát hiện bất thường"),
    ("h3", "Isolation Forest"),
    ("p", "Isolation Forest [14] dựa trên nhận xét rằng điểm bất thường vừa hiếm vừa khác biệt nên dễ bị cô lập: chia "
          "ngẫu nhiên không gian đặc trưng bằng các nhát cắt, điểm bất thường bị tách riêng sau ít nhát cắt hơn. Điểm "
          "bất thường của x là s(x) = 2^(−E[h(x)] / c(n)), với h(x) là độ sâu của x trong một cây cô lập và c(n) là độ "
          "sâu trung bình chuẩn hoá. s gần 1 là bất thường. Phương pháp nhanh và không cần giả định phân phối."),
    ("h3", "DBSCAN"),
    ("p", "DBSCAN [15] phân cụm theo mật độ với hai tham số: bán kính ε và số điểm tối thiểu minPts. Một điểm là điểm "
          "lõi nếu có ít nhất minPts điểm trong bán kính ε; các điểm lõi liền kề tạo thành cụm; điểm không thuộc cụm "
          "nào là nhiễu. DBSCAN không có hàm dự đoán cho điểm mới, nên đề tài học các điểm lõi trên tập huấn luyện "
          "(đặc trưng đã chuẩn hoá, minPts = 10, ε = phân vị 95 của khoảng cách tới láng giềng thứ 10) rồi lấy khoảng "
          "cách từ một ngày mới tới điểm lõi gần nhất làm điểm bất thường liên tục; khoảng cách lớn hơn ε tương ứng với "
          "nhiễu theo DBSCAN. Điểm liên tục cho phép chọn ngưỡng theo ngân sách cảnh báo. Ưu điểm của DBSCAN với dữ liệu ngày là không cần "
          "biết trước số cụm, và một ngày bình thường có thể thuộc nhiều kiểu khác nhau (ngày học, cuối tuần, ngày nghỉ)."),
    ("h3", "Autoencoder"),
    ("p", "Autoencoder [30] là mạng nơ-ron nén vector đặc trưng xuống một lớp ẩn nhỏ rồi tái tạo lại. Được huấn luyện "
          "trên dữ liệu chủ yếu là bình thường, mạng tái tạo tốt các mẫu bình thường và tái tạo kém các mẫu lạ; sai số "
          "tái tạo ‖x − x̂‖² được dùng làm điểm bất thường."),
    ("h3", "z-score theo ngữ cảnh và luật"),
    ("p", "z-score theo ngữ cảnh so phút dùng của một giờ với trung bình μ và độ lệch chuẩn σ của cùng giờ, cùng loại "
          "ngày (đi học, cuối tuần, nghỉ) trong 28 ngày gần nhất của chính trẻ: z = (x − μ) / max(σ, 5 phút). Chặn σ "
          "dưới ở 5 phút để tránh chia cho số rất nhỏ khi trẻ gần như không bao giờ dùng máy giờ đó. Luật tầng 1 là "
          "phiên bản đơn giản hơn nữa, chỉ cần so sánh với mức thường ngày (chi tiết ở chương 4)."),
    ("h2", "Giải thích dự đoán bằng SHAP"),
    ("p", "SHAP [17] phân rã một dự đoán thành tổng đóng góp của từng đặc trưng dựa trên giá trị Shapley của lý thuyết "
          "trò chơi: f(x) = φ₀ + Σⱼ φⱼ, với φ₀ là giá trị kỳ vọng và φⱼ là đóng góp của đặc trưng j. Với mô hình cây "
          "như XGBoost, giá trị SHAP tính chính xác được trong thời gian đa thức [39] và có sẵn trong XGBoost. Đề tài "
          "lấy đặc trưng có |φⱼ| lớn nhất cùng chiều với dự đoán làm \"lý do chính\" trong câu cảnh báo M1, sau đó dịch "
          "sang tiếng Việt theo mẫu câu (ví dụ \"giới hạn ngày mai thấp so với thói quen của bé\")."),
    ("h2", "Phân cụm K-Means"),
    ("p", "K-Means [28] chia n điểm thành k cụm bằng cách lặp hai bước: gán mỗi điểm về tâm gần nhất, rồi cập nhật tâm "
          "bằng trung bình các điểm trong cụm, nhằm cực tiểu tổng bình phương khoảng cách trong cụm. Số cụm k được "
          "chọn theo hệ số silhouette [27]: s(i) = (b(i) − a(i)) / max(a(i), b(i)), với a(i) là khoảng cách trung bình "
          "tới các điểm cùng cụm và b(i) là khoảng cách trung bình tới cụm gần nhất khác. Silhouette gần 1 là cụm tách "
          "biệt rõ, gần 0 là các cụm chồng lên nhau. ARI [29] được dùng để đo độ khớp giữa cụm tìm được và nhóm tuổi."),
    ("h2", "Giao thức và chỉ số đánh giá"),
    ("h3", "Walk-forward theo tuần"),
    ("p", "Dữ liệu thời gian không được xáo trộn ngẫu nhiên khi chia tập, vì như vậy mô hình sẽ được học từ tương lai. "
          "Đề tài dùng giao thức walk-forward [31]: với mỗi tuần kiểm tra, huấn luyện trên mọi ngày trước tuần đó rồi dự "
          "đoán các ngày trong tuần, sau đó trượt sang tuần kế tiếp. Chỉ chấm các dòng có ít nhất 7 ngày lịch sử, để "
          "mọi mô hình, kể cả MA7, đều có dự đoán trên cùng một tập dòng."),
    ("h3", "Chỉ số cho số phút"),
    ("eq", "MAE = (1/n) · Σ |yᵢ − ŷᵢ|,     RMSE = √[(1/n) · Σ (yᵢ − ŷᵢ)²],     WAPE = Σ |yᵢ − ŷᵢ| / Σ yᵢ"),
    ("p", "MAE có đơn vị phút nên dễ giải thích cho phụ huynh (\"dự đoán lệch trung bình 33 phút\"). WAPE quy về phần "
          "trăm để so sánh giữa các bộ dữ liệu có mức dùng khác nhau."),
    ("h3", "Chỉ số cho bất thường"),
    ("p", "Dữ liệu bất thường lệch lớp rất mạnh (chưa tới 0,4% số giờ là bất thường), nên ROC-AUC dễ cho số cao giả tạo. "
          "Đề tài dùng PR-AUC (diện tích dưới đường precision–recall) làm chỉ số chính [32], kèm precision, recall và "
          "F1 tại ngưỡng vận hành. Ngưỡng vận hành chọn theo ngân sách cảnh báo (1% số giờ có dùng máy ở mức giờ, 5% số "
          "ngày ở mức ngày) trên tập huấn luyện, không dùng nhãn, để mô phỏng đúng điều kiện triển khai khi không có "
          "nhãn."),
    ("h3", "Kiểm định thống kê"),
    ("p", "Để biết một mô hình có thật sự tốt hơn MA7 hay chỉ hơn do may, đề tài dùng ba công cụ:"),
    ("bullets", [
        "Kiểm định Wilcoxon cặp có dấu [24] trên MAE theo từng người: mỗi người cho một cặp (MAE mô hình, MAE MA7). "
        "Kiểm định phi tham số, không giả định phân phối chuẩn của chênh lệch. Phương án ban đầu là Diebold–Mariano "
        "[34], nhưng kiểm định này dành cho một chuỗi dài, trong khi dữ liệu ở đây là nhiều chuỗi ngắn.",
        "Hiệu chỉnh Holm [25] cho nhiều phép so sánh: mỗi bộ dữ liệu có hai phép so sánh (XGBoost và LSTM với MA7), "
        "p-value được nhân hệ số theo thứ tự để giữ tỷ lệ sai loại I chung ở 5%.",
        "Khoảng tin cậy 95% bằng bootstrap [26] lấy lại theo nguyên người (2.000 lần cho M1, 1.000 lần cho M2). Các "
        "ngày của cùng một người phụ thuộc nhau; lấy lại từng dòng sẽ cho khoảng hẹp giả tạo.",
    ]),
]
