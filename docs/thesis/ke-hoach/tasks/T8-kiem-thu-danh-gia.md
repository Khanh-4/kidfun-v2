# T8 — Kiểm thử máy thật và đánh giá cuối (tuần KH 8, tuần lịch 6–7)

**Mục tiêu:** có số liệu thật cho RQ4, kiểm tra lại RQ1–RQ5 trên dữ liệu thật đã thu, và kết luận có kiểm định thống kê.

**Điều kiện bắt đầu:** T7 chạy đầu cuối; dữ liệu thật đã tích luỹ ≥ 2 tuần trên máy test.

## T8.1 Độ trễ cảnh báo tầng 1 (RQ4)

- [x] T8.1.1 Viết kịch bản: dùng máy lúc 0h–2h sáng và tăng đột biến game buổi chiều, ghi giờ bắt đầu chính xác
  ([flowtest 14](../../../flowtest/14-do-tre-canh-bao-va-pin.md) phần A, 12/11).
- [x] T8.1.2 ~~Người test chạy ≥ 5 lần mỗi kịch bản trên ≥ 2 dòng máy~~ — **thu gọn 14/12**: Khánh quyết định không
  chờ người test; chạy luật khuya trên emulator (máy trẻ + máy phụ huynh), vài lần trong một đêm, ghi rõ hạn chế
  (máy ảo, ít lần lặp, một dòng máy).
- [x] T8.1.3 Tính độ trễ = giờ phụ huynh nhận FCM − giờ bắt đầu bất thường; so với chấm theo lô (sáng hôm sau).
- [x] T8.1.4 Đếm precision/recall của luật tầng 1 trên các lần chạy: emulator đêm 14–15/12 đúng 3/3 (2 báo đúng, 1 đối chứng
  không báo), trễ 26,8 và 26,9 phút từ lúc bắt đầu dùng; phần trên dữ liệu thật thuộc T8.3.

  Kết quả: [11-rq4-do-tre-va-chi-phi.md](../../11-rq4-do-tre-va-chi-phi.md) — dữ liệu thật trên production:
  tầng 1 trung vị 64 phút (n = 38), tầng 2 trung vị 52,8 giờ (n = 6).

## T8.2 Tiêu hao pin (RQ4)

- [ ] T8.2.1 ~~Đo 24h bản mốc `5b0a0b0` (đồng bộ 5 phút/lần) và bản mới (gửi theo đợt + tầng 1), cùng máy, cùng kịch
  bản, theo `docs/flowtest/04-do-pin.md` + flowtest 14 phần B (chờ: người test). Rủi ro: bản mốc còn Socket.IO mà
  server đã bỏ → có thể kết nối lại liên tục, làm pin bản mốc tốn hơn thực tế.~~ — **thu gọn 14/12**: emulator
  không đo được pin thật; thay bằng số đo gián tiếp ở T8.2.2, đo pin thật ghi vào hạn chế.
- [x] T8.2.2 Bảng so sánh (gián tiếp, trên emulator): số lần worker đánh thức, số request mạng, dữ liệu gửi đi của
  phần đồ án, so với đồng bộ 5 phút/lần đang có sẵn trong app.

## T8.3 Đánh giá trên dữ liệu thật

- [x] T8.3.1 Xuất dữ liệu thật đã ẩn danh từ production (hỏi Khánh trước khi truy vấn production).
  Công cụ đã sẵn (16/11): `python -m models.real_eval --url … --save-pages data/real/snapshot.json` (chỉ đọc qua
  `thesis-data`, lưu snapshot một lần, báo cáo chỉ in "trẻ k") → `ml/reports/t83_real_data.md`; chạy thử trên DB test OK.
  Thiếu: API chỉ trả phản hồi ALLOWED_* của tầng 1 → chưa tính được tỷ lệ phụ huynh xác nhận đúng (T8.3.3).
- [x] T8.3.2 Chạy lại M1 trên dữ liệu thật: MAE so với MA7 (biết trước là ít dữ liệu, báo cáo trung thực).
  15/12: một trẻ thật, 12 ngày; gói M1 297,7 phút so với MA7 311,9 phút (chỉ mô tả).
- [x] T8.3.3 Chạy lại M2 tầng 2 và tầng 1: số cảnh báo/trẻ/tuần, tỷ lệ phụ huynh xác nhận đúng.
  15/12: tầng 2 đánh dấu 6/6 ngày; phụ huynh xác nhận đúng 17/43 (40%), lấy từ `BehaviorAlert`.
- [x] T8.3.4 RQ5 trên phản hồi thật: số báo nhầm trước và sau khi nới ngưỡng theo phản hồi.
  15/12: không đủ dữ liệu để kết luận (chia theo ngày có dữ liệu thì không thấy giảm rõ).

  Kết quả: [12-t83-du-lieu-that.md](../../12-t83-du-lieu-that.md).

## T8.4 Kiểm định thống kê

- [x] T8.4.1 Wilcoxon cặp trên sai số theo từng trẻ (XGBoost so với MA7, LSTM so với MA7), báo cáo p-value
  (`ml/models/significance.py`, hiệu chỉnh Holm; 12/11 trên mô phỏng + LSApp + StudentLife).
- [x] T8.4.2 Khoảng tin cậy bootstrap 95% cho MAE và PR-AUC chính (bootstrap theo nguyên người;
  `ml/reports/t8_significance.md`).
- [x] T8.4.3 Cập nhật bảng ở `docs/thesis/07`, `08` (thêm cột khoảng tin cậy). Chạy lại trên dữ liệu thật khi
  có T8.3.

## T8.5 Câu giải thích

- [x] T8.5.1 Chọn 20 câu giải thích (cả đúng và sai), làm phiếu khảo sát ngắn — `python -m models.survey --sim
  data/sim` → `ml/reports/t85_survey.md` (14 câu app dựng đúng + 6 câu ghép tình huống với câu của ngày khác, loại
  khác), đáp án `t85_answer_key.csv` (không gửi phụ huynh), mẫu nhập `t85_responses_template.csv` (16/11).
- [ ] T8.5.2 ~~Nhờ 5–10 phụ huynh chấm mức dễ hiểu 1–5 và đúng/sai.~~ — **bỏ 14/12** (Khánh quyết định): không câu hỏi nghiên cứu nào phụ thuộc; phiếu đã làm xong (T8.5.1), ghi vào hạn chế / hướng phát triển.
- [ ] T8.5.3 (bỏ cùng T8.5.2) Tính tỷ lệ câu đúng và điểm trung bình — công cụ sẵn: `python -m models.survey --score phan_hoi.csv`
  (điểm dễ hiểu TB, % câu đúng được công nhận, % câu sai bị phát hiện, % "Không chắc").

## T8.6 Bàn giao

- [x] T8.6.1 ~~`docs/thesis/13-danh-gia-cuoi.md`~~ → gộp vào báo cáo cuối kì `BAO CAO DO AN CHUYEN NGANH/BaoCaoCuoiKi.pdf` (15/12): chương 7 trả lời RQ1–RQ5
  kèm số liệu, mối đe doạ tính hợp lệ, phần lược bỏ.
- [x] T8.6.2 (15/12) Cập nhật [03-rui-ro-va-ton-dong.md](../03-rui-ro-va-ton-dong.md) và [README](../README.md).
