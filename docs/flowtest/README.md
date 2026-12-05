# Flowtest — kịch bản test KidFun cho người test

Mỗi file là **một luồng test**: làm theo từng bước, so với **Kết quả mong đợi**, đánh dấu `[x]` đạt hoặc ghi lỗi.
Người code (Khanh) không có máy để test, nên kết quả của bạn là căn cứ duy nhất để biết tính năng chạy đúng
trên điện thoại thật.

## Thứ tự làm

| # | File | Nội dung | Thời gian | Ai làm |
|---|---|---|---|---|
| 0 | [00-chuan-bi.md](00-chuan-bi.md) | Lấy code, đặt file cấu hình, chạy app, xem log | 30–60 phút (một lần) | Người test |
| 1 | [01-thu-thap-theo-gio.md](01-thu-thap-theo-gio.md) | Bộ thu thập thời gian dùng app theo giờ (PR #303) | ~2 giờ (chủ yếu là chờ) | Người test + Khanh kiểm tra DB |
| 2 | [02-canh-bao-tang1.md](02-canh-bao-tang1.md) | Cảnh báo dùng máy bất thường ngay trên máy trẻ (PR #313, #315) | 1 đêm + 30 phút | Người test |
| 3 | [03-hoi-quy-app-phu-huynh.md](03-hoi-quy-app-phu-huynh.md) | App phụ huynh vẫn chạy đúng sau sửa lỗi phân quyền (PR #314) | ~45 phút | Người test |
| 4 | [04-do-pin.md](04-do-pin.md) | Đo pin 2 lần: bản cũ (mốc) và bản mới | 2 × 24 giờ | Người test |
| 5 | [05-dong-ho-dem-nguoc.md](05-dong-ho-dem-nguoc.md) | Đồng hồ đếm ngược app trẻ: đổi hạn mức, tắt màn hình, ra khỏi app, qua 00:00; **bước 5 mới**: hạn mức 0 phút không làm nhảy đồng hồ sau heartbeat (PR #351) | ~1 giờ (bước 4 lúc 23:55–00:15) | Người test |
| 6 | [06-chan-doan-du-lieu-dung-app.md](06-chan-doan-du-lieu-dung-app.md) | **Làm trước luồng 1 & 2** — chẩn đoán vì sao server không nhận dữ liệu dùng app (máy ảo được) | ~20 phút, báo Khanh trong 1 giờ | Người test |
| 7 | [07-kiem-tra-quyen-app-tre.md](07-kiem-tra-quyen-app-tre.md) | App trẻ tự rà soát quyền thiếu ở màn ghép nối & màn hình trẻ, pop-up tổng hợp (sửa lỗi báo cáo 02/11) | ~30 phút | Người test |
| 8 | [08-youtube-activity.md](08-youtube-activity.md) | YouTube Activity: log lên app phụ huynh sau khi rời YouTube; thu thập cây giao diện YouTube để sửa tên kênh (sửa lỗi báo cáo 02/11) | ~20 phút | Người test |
| 9 | [09-sua-loi-test-03-11.md](09-sua-loi-test-03-11.md) | Kiểm tra lại 5 lỗi báo cáo 03/11: vị trí, chặn app, lọc web, khởi động lại, khoá qua đêm & giới hạn app reset **06:00** (PR #333) | ~40 phút + sáng hôm sau | Người test |
| 10 | [10-chan-app-web-khi-chay-nen.md](10-chan-app-web-khi-chay-nen.md) | Chặn app / lọc web khi app trẻ chạy nền — sửa push FCM nền văng lỗi (báo cáo 05/11, PR #334); tốc độ API sau khi chuyển syd1 (#335); để máy trẻ thu dữ liệu 7–14 ngày cho đồ án | ~25 phút + nhiều ngày | Người test |
| 11 | [11-canh-bao-hanh-vi-phu-huynh.md](11-canh-bao-hanh-vi-phu-huynh.md) | App phụ huynh: thông báo cảnh báo hành vi kèm lý do, mở đúng cảnh báo, nút "Đúng là bất thường" / "Được phép" (đồ án T7.4) | ~20 phút | Người test + Khanh gửi cảnh báo thử |
| 12 | [12-xin-them-gio.md](12-xin-them-gio.md) | Xin thêm giờ: máy trẻ không nhận nhầm thông báo phụ huynh, nhận kết quả duyệt/từ chối qua FCM, duyệt khi đã hết giờ = +N phút kể từ lúc duyệt (báo cáo 10/11) | ~20 phút | Người test |
| 13 | [13-ai-insights.md](13-ai-insights.md) | Màn AI Insights (T7.5): nhập ngày sinh cho bé, thẻ "Ngày mai", heatmap thói quen theo giờ, "Thói quen & gợi ý" có nguồn, trạng thái "cần thêm N ngày"; Khánh kiểm log cron | ~15 phút | Người test + Khanh |
| 14 | [14-do-tre-canh-bao-va-pin.md](14-do-tre-canh-bao-va-pin.md) | **Đo** cho đồ án (T8.1, T8.2): độ trễ cảnh báo tầng 1 khi dùng máy 0h–2h sáng và chơi game đột biến buổi chiều, precision/recall; đo pin bản mốc `5b0a0b0` so với bản mới (thêm file netstats / jobscheduler / alarm) | 3 đêm + 3 chiều mỗi máy (≥ 2 máy) + 2 × 24 giờ đo pin | Người test + Khanh nạp mức thường ngày giả |
| 15 | [15-youtube-ten-kenh-handle.md](15-youtube-ten-kenh-handle.md) | YouTube: ghi tên kênh dạng @handle dưới tiêu đề video (giao diện YouTube mới, báo cáo 16/11); không lấy nhầm @ trong bình luận | ~15 phút | Người test |
| 16 | [16-hoi-quy-dot-16-11.md](16-hoi-quy-dot-16-11.md) | Hồi quy đợt 16/11: gỡ Socket.IO không làm hỏng đăng nhập/ghép nối/chạy nền/xoá thiết bị (PR #366); thẻ AI Insights ghi "Khả năng dùng hết giờ", cảnh báo M1 từ 80% (PR #372); log tác vụ ban đêm gói mới | ~30 phút + sáng hôm sau | Người test + Khanh gửi dự đoán thử |
| 17 | [17-youtube-shorts.md](17-youtube-shorts.md) | YouTube Shorts: ghi tiêu đề + `@người đăng` (báo cáo 17/11, Luồng 15 Bước 3); lướt nhiều Short không lấy nhầm @ của Short bên cạnh; video thường không hỏng; Bước 5 (19/11): @người đăng video thường + lọc ký tự điều khiển | ~15 phút | Người test |
| 18 | [18-hoi-quy-toan-bo.md](18-hoi-quy-toan-bo.md) | **Hồi quy toàn bộ app trước báo cáo đồ án (12/2026)**: tài khoản, hồ sơ, ghép nối, đồng hồ, xin giờ, chặn app/web, chế độ đi học, vị trí + vùng an toàn, SOS, YouTube, báo cáo, AI Insights, độ ổn định mạng (bắt lỗi "connection error"), qua đêm 00:00/06:00; mục ⭐ dùng trong demo | 3 buổi × ~2 giờ + 1 đêm | Người test + Khanh kiểm log |

Luồng 2 và 4 cần nhiều thời gian, nên bắt đầu sớm. Luồng 4 dùng bản **release** và **không** chạy song song với
luồng 1–3 trên cùng máy (cài bản khác lên giữa chừng sẽ làm sai số đo pin).

## Cách gửi kết quả

Với mỗi file đã làm, gửi lại cho Khanh:

1. File `.md` đã đánh dấu `[x]` / `[ ]` (hoặc chụp màn hình phần checklist).
2. Phần **Ghi chép** ở cuối file đã điền.
3. Khi có bước **không đạt**: dùng mẫu báo lỗi dưới đây.

### Mẫu báo lỗi

```
Luồng / bước: (vd 02 – bước 3)
Mã commit đang test: (lệnh: git rev-parse --short HEAD)
Máy / Android: (vd Samsung A52, Android 14)
Đã làm gì: …
Mong đợi: …
Thực tế: …
Giờ xảy ra: (giờ:phút, để Khanh đối chiếu log server)
Log: dán đoạn Logcat liên quan (xem 00-chuan-bi.md mục 5)
Ảnh/quay màn hình: (nếu có)
```

## Quy ước trong các file

- **Máy trẻ** = điện thoại cài app ở chế độ con; **máy phụ huynh** = máy đăng nhập tài khoản phụ huynh
  (có thể là emulator trong Android Studio).
- Giờ luôn là **giờ Việt Nam**.
- Ô `Khanh kiểm tra` = bước người test không tự xem được (cần xem database); chỉ cần báo giờ đã làm để Khanh tra.
