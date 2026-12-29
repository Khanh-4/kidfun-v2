"""Lời nói từng slide và câu trả lời Q&A (dùng cho ghi chú trong .pptx và file .docx in ra)."""

# (tiêu đề ngắn, số giây, lời nói)
LOI_NOI = [
    ("Bìa", 15,
     "Kính chào quý thầy cô. Nhóm em trình bày đề tài ứng dụng học máy để dự đoán và phát hiện bất thường "
     "trong việc dùng điện thoại của trẻ."),
    ("Vấn đề", 40,
     "KidFun là ứng dụng giúp phụ huynh quản lý thời gian dùng máy của con. Trước đồ án, mọi cơ chế đều chạy "
     "sau khi sự việc xảy ra. Ví dụ bé dùng máy lúc một giờ sáng mà chưa hết giới hạn thì máy không khoá, có khi "
     "vài ngày sau phụ huynh mới thấy trong báo cáo. Muốn báo sớm, hệ thống phải biết mức bình thường "
     "của chính bé đó, chứ không dùng một ngưỡng chung cho mọi trẻ."),
    ("Bốn module", 40,
     "Nhóm em làm bốn module. M1 dự đoán ngày mai bé dùng bao nhiêu phút và có hết giờ không. M2 phát hiện "
     "lúc bé dùng máy khác thói quen. Đây là hai phần trọng tâm. M3 tìm khung giờ và nhóm thói quen, M4 gợi ý "
     "chỉnh giới hạn. Nguyên tắc là hệ thống chỉ dự báo và gợi ý, còn quyết định vẫn là của phụ huynh."),
    ("Kiến trúc", 45,
     "Hệ thống chia hai tầng. Tầng một chạy ngay trên máy trẻ, dùng luật nhẹ, ba mươi phút một lần, so với mức "
     "thường ngày của bé. Tầng hai là tác vụ Python chạy mỗi đêm, tính mức thường ngày, chạy dự đoán và chấm "
     "bất thường của cả ngày. Backend chỉ nhận, lưu và gửi thông báo. Nhờ vậy nhóm không cần máy chủ AI chạy liên "
     "tục, và máy trẻ không phải chạy mô hình nặng."),
    ("Dữ liệu", 40,
     "Khó khăn lớn nhất là dữ liệu. Ba bộ công khai đều là người lớn và sinh viên, không có giới hạn do phụ "
     "huynh đặt. Dữ liệu thật thì chỉ có một bé. Vì vậy nhóm em viết bộ sinh mô phỏng một trăm trẻ trong một năm, "
     "mức dùng dựa trên khảo sát đã công bố và lịch học Việt Nam. Các kết quả sau đây phần lớn là trên mô phỏng."),
    ("M1", 55,
     "Với M1, nhóm so sánh các mô hình với mốc đơn giản là trung bình bảy ngày. XGBoost tốt nhất, sai trung bình "
     "ba mươi ba phút, trong khi trung bình bảy ngày sai năm mươi hai phút, và tốt hơn ở cả một trăm trẻ. Về khả "
     "năng dùng hết giờ, hệ thống chỉ báo khi xác suất từ tám mươi phần trăm, và khi báo thì đúng chín mươi hai phần "
     "trăm. Nhưng học máy không phải lúc nào cũng hơn. Trên bộ LSApp, mỗi người chỉ có khoảng năm ngày dữ liệu, "
     "XGBoost còn kém trung bình bảy ngày. Vì vậy hệ thống cần ít nhất bảy ngày mới dự đoán."),
    ("M2", 45,
     "Với M2, ở mức từng giờ, cách tốt nhất lại là cách đơn giản: z-score so với cùng giờ, cùng loại ngày của chính "
     "bé. Autoencoder phức tạp hơn nhưng bỏ sót nhiều lần dùng khuya. Trên máy trẻ, nhóm dùng luật vì nhẹ mà vẫn bắt được "
     "chín mươi chín phần trăm lần dùng khuya. Ở mức cả ngày thì DBSCAN tốt nhất, hơn "
     "Isolation Forest có ý nghĩa thống kê. Mỗi cảnh báo đều kèm một câu giải thích dễ hiểu như trên slide."),
    ("Tốc độ", 40,
     "Về tốc độ, trên hệ thống thật, tầng một báo sau trung vị sáu mươi tư phút, còn tầng hai mất hơn hai ngày, vì "
     "phải đợi hết ngày và tác vụ đêm hay chạy trễ. Đó là lý do cần tầng một. Chi phí thêm trên máy trẻ khoảng một "
     "phẩy bảy phần trăm số request. Nhóm chưa đo được pin trực tiếp."),
    ("Phản hồi", 30,
     "Nếu dùng một khung giờ khuya chung, chín mươi hai phần trăm cảnh báo là nhầm. Khi so với thói quen của từng bé và "
     "cho phụ huynh bấm Được phép, số cảnh báo giảm từ khoảng hai xuống một phần ba mỗi tuần, mà tỷ lệ bắt được "
     "gần như không đổi."),
    ("Demo", 50,
     "[Mở demo trực tiếp; nếu máy hoặc mạng trục trặc thì bấm video.] Đây là bé An, tài khoản minh hoạ. Phụ huynh "
     "thấy cảnh báo kèm lý do, và bấm Đúng là bất thường hoặc Được phép. Sang bé Minh, thẻ Ngày mai cho biết số phút dự "
     "đoán và khả năng dùng hết giờ. Bên dưới là bản đồ nhiệt thói quen và gợi ý cho phụ huynh."),
    ("Dữ liệu thật", 40,
     "Nhóm em cũng muốn nói rõ hạn chế. Trên bé thật duy nhất, M1 sai gần ba trăm phút, vẫn hơn trung bình bảy ngày "
     "một chút nhưng chưa dùng được. Tầng hai báo cả sáu trên sáu ngày, có thể vì những ngày máy offline làm lệch "
     "mức thường ngày. Phụ huynh xác nhận bốn mươi phần trăm cảnh báo là đúng. Một bé thì chưa đủ để kết luận."),
    ("Kết luận", 30,
     "Tóm lại, nhóm đã đưa học máy vào KidFun, chạy mỗi ngày trên hệ thống thật. Việc cần làm tiếp là sửa cách tính "
     "mức thường ngày, thu thêm dữ liệu trẻ thật và đo pin. Em cảm ơn thầy cô đã lắng nghe và mong nhận được góp ý."),
]

DU_PHONG = [
    ("Dự phòng: M1 trên bốn bộ dữ liệu", "Mở khi bị hỏi vì sao chọn XGBoost hoặc vì sao dùng mô phỏng."),
    ("Dự phòng: quyền riêng tư", "Mở khi bị hỏi dữ liệu của trẻ được bảo vệ thế nào."),
]

HOI_DAP = [
    ("Vì sao dùng dữ liệu mô phỏng? Kết quả có đáng tin không?",
     "Nhóm không tìm được bộ dữ liệu công khai nào về trẻ em có giới hạn giờ do phụ huynh đặt, còn dữ liệu thật mới có "
     "một bé. Mức dùng trong mô phỏng dựa trên khảo sát Q&Me 2023, Common Sense 2019 và lịch học Việt Nam. Kết quả mô "
     "phỏng là mức cao nhất có thể mong đợi, không phải hiệu năng thật. Nhóm có thử lại trên ba bộ công khai: ở "
     "LiveLab, XGBoost hơn trung bình 7 ngày ở 32/34 người."),
    ("Vì sao chọn XGBoost mà không chọn LSTM?",
     "Trên mô phỏng, XGBoost sai 32,9 phút, LSTM 36,8 phút, và LSTM chạy lâu gấp đôi. XGBoost cũng dễ rút ra lý do bằng "
     "SHAP. Trên dữ liệu công khai, LSTM ngang hoặc nhỉnh hơn, và nhóm chưa dò kỹ siêu tham số của LSTM, nên kết luận "
     "này chỉ đúng trong phạm vi đồ án."),
    ("Dữ liệu thật sai gần 300 phút thì dùng làm gì?",
     "Đúng là chưa dùng được với bé này. Trung bình theo tuần của bé dao động từ 64 đến 515 phút mỗi ngày và máy hay "
     "offline. Trung bình 7 ngày cũng sai 312 phút. Nhóm cần dữ liệu của ít nhất 6 trẻ để kiểm định và huấn luyện lại."),
    ("Báo nhầm nhiều thì xử lý sao?",
     "Có hai lớp. Luật so với thói quen của từng bé, giảm báo nhầm 4 tuần đầu từ 93% xuống 42% trên mô phỏng. Phụ "
     "huynh bấm Được phép thì hệ thống nới ngưỡng cho đúng loại ngày và nhóm ứng dụng đó, tối đa 2 lần để không bị tắt "
     "hẳn cảnh báo."),
    ("Dữ liệu của trẻ được bảo vệ thế nào?",
     "Tác vụ học máy chỉ nhận các cột cần thiết, không có tên, email hay toạ độ. Endpoint có khoá bí mật. Phụ "
     "huynh chỉ xem được hồ sơ của con mình. Dữ liệu thật đến từ gia đình đã đồng ý dùng thử."),
    ("Có tốn pin máy của trẻ không?",
     "Nhóm chưa đo pin trực tiếp. Số đo gián tiếp là thêm 48 lần chạy mỗi ngày, mỗi lần khoảng nửa giây, và khoảng 1,7% "
     "số request so với phần có sẵn của ứng dụng."),
    ("Vì sao tầng hai trễ hơn hai ngày?",
     "Tác vụ chấm ngày hôm qua vì cần đủ 24 giờ dữ liệu, nên sớm nhất cũng khoảng 45 giờ tính từ đầu ngày đó. GitHub "
     "Actions còn chạy trễ trung vị 7,8 giờ. Chuyển sang lịch chạy đúng giờ sẽ bỏ được phần trễ này."),
    ("Khác gì Google Family Link hay Screen Time?",
     "Theo tài liệu công khai nhóm đọc, hai sản phẩm đó tập trung vào giới hạn và thống kê. Nhóm không thấy mô tả tính "
     "năng dự báo trước một ngày hay cảnh báo có giải thích theo thói quen riêng, nhưng cũng chưa khảo sát hết các ứng "
     "dụng trên thị trường."),
    ("PR-AUC là gì, vì sao không dùng độ chính xác?",
     "Giờ bất thường chỉ chiếm 0,39%. Mô hình không bao giờ báo gì cũng đạt hơn 99% độ chính xác. PR-AUC đo việc bắt đúng "
     "các trường hợp hiếm, càng gần 1 càng tốt."),
]
