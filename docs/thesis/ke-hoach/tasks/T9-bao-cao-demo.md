# T9 — Báo cáo, slide, demo (tuần KH 9, tuần lịch 8–9)

**Điều kiện bắt đầu:** biết hình thức báo cáo (T0.2.1); có kết quả T8. Có thể viết trước các chương 1–3 từ tuần lịch 6.

## T9.1 Báo cáo

**Xong 15/12/2026:** `BAO CAO DO AN CHUYEN NGANH/BaoCaoCuoiKi.pdf` (+ `.docx`), 50 trang, dựng bằng `python3 bao_cao_cuoi_ki.py` (nội dung ở
`noi_dung_cuoi_ki/`, hình ở `hinh_cuoi_ki.py`). Bố cục theo báo cáo giữa kì: mở đầu, 7 chương (tổng quan, cơ sở lý
thuyết, dữ liệu, thiết kế, kết quả thực nghiệm, máy thật + dữ liệu thật, thảo luận), kết luận, 41 tài liệu, phụ lục.

- [x] T9.1.1 Dàn ý theo mẫu báo cáo giữa kì.
- [x] T9.1.2–T9.1.7 Các chương (tên chương khác dàn ý gốc: thêm chương 6 máy thật/dữ liệu thật, chương 7 thảo luận).
- [x] T9.1.8 Hình và bảng (không có "pin trước/sau" vì chưa đo pin).
- [ ] T9.1.9 Gửi GVHD bản nháp; Khánh soát lại bảng phân công (Phụ lục B) và lời cảm ơn.

## T9.2 Slide

- [ ] T9.2.1 15–20 slide: vấn đề → câu hỏi → dữ liệu → mô hình → kết quả → demo → kết luận.
- [ ] T9.2.2 Chuẩn bị câu trả lời cho câu hỏi dễ gặp: vì sao dùng mô phỏng, LSTM không hơn MA7 thì sao, quyền riêng tư.

## T9.3 Demo

- [ ] T9.3.1 Kịch bản demo 5–7 phút: trẻ dùng máy lúc khuya → phụ huynh nhận cảnh báo kèm giải thích → bấm "được
  phép" → mở tab AI Insights xem dự đoán ngày mai.
- [x] T9.3.2 Tài khoản demo có sẵn dữ liệu đẹp (nạp từ bộ mô phỏng vào DB test, **không** vào production) —
  `bash ml/e2e/run_demo.sh`, hướng dẫn ở [demo-bao-ve.md](../../demo-bao-ve.md). Cảnh báo M1 không chắc có trong ngày demo (xem mục 4 ở đó).
- [ ] T9.3.3 Quay video dự phòng phòng khi mạng hoặc máy lỗi lúc bảo vệ.
- [ ] T9.3.4 Chạy thử toàn bộ demo ít nhất 2 lần trước ngày bảo vệ.
