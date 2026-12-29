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

- [x] T9.2.1 `SlideThuyetTrinh.pptx`: 12 slide + 2 dự phòng, dựng bằng `slide_thuyet_trinh.py` (giảng viên yêu cầu 10–15 slide,
  trình bày 8 phút, hỏi đáp 4 phút). Còn chèn video demo vào slide Demo.
  File `.pptx` bản 1 đã gộp phần nhóm sửa trên Google Slides, nên **đừng chạy lại `slide_thuyet_trinh.py`** (ghi đè mất).
  Biểu đồ vẽ bằng hình khối vì Google Slides không hiện biểu đồ PowerPoint.
  Bản 2 để so sánh: `SlideThuyetTrinh_v2.pptx` (đồ án cơ sở → góp ý của GVHD → áp dụng → kết quả → demo), Khánh chọn sau.
- [x] T9.2.2 Chuẩn bị câu trả lời cho câu hỏi dễ gặp: vì sao dùng mô phỏng, LSTM không hơn MA7 thì sao, quyền riêng tư (`LoiNoiVaHoiDap.docx`).
- [x] T9.2.3 Giấy in nộp: bìa, phiếu phân công, phiếu nhận xét GVHD (`InNop/`, PDF + Word). Cột tự đánh giá để nhóm tự điền.

## T9.3 Demo

- [ ] T9.3.1 Kịch bản demo 5–7 phút: trẻ dùng máy lúc khuya → phụ huynh nhận cảnh báo kèm giải thích → bấm "được
  phép" → mở tab AI Insights xem dự đoán ngày mai.
- [x] T9.3.2 Tài khoản demo có sẵn dữ liệu đẹp (nạp từ bộ mô phỏng vào DB test, **không** vào production) —
  `bash ml/e2e/run_demo.sh`, hướng dẫn ở [demo-bao-ve.md](../../demo-bao-ve.md). Cảnh báo M1 không chắc có trong ngày demo (xem mục 4 ở đó).
- [ ] T9.3.3 Quay video dự phòng phòng khi mạng hoặc máy lỗi lúc bảo vệ.
- [ ] T9.3.4 Chạy thử toàn bộ demo ít nhất 2 lần trước ngày bảo vệ.
