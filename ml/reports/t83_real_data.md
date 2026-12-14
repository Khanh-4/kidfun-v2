# T8.3 — M1 / M2 trên dữ liệu thật

10 trẻ, dữ liệu 2026-11-02 → 2026-12-15. Số thứ tự trẻ thay cho mã hồ sơ.

## M1 — dự đoán số phút ngày mai (gói production) so với MA7

Tóm tắt: số trẻ = 1, số ngày = 12, MAE gói M1 = 297.713, MAE MA7 = 311.891, trẻ gói M1 thắng = 1, ngày có giới hạn = 12, % dùng hết giờ thật = 16.667, % ngày p ≥ 0,8 = 8.333, Brier = 0.31, ROC-AUC = 0.2

| trẻ   |   số ngày |   MAE gói M1 |   MAE MA7 |
|:------|----------:|-------------:|----------:|
| trẻ 4 |        12 |        297.7 |     311.9 |

## M2 mức ngày (DBSCAN) — cảnh báo trên mỗi trẻ mỗi tuần

| trẻ   |   số ngày chấm |   số cảnh báo |   cảnh báo/tuần |
|:------|---------------:|--------------:|----------------:|
| trẻ 4 |              6 |             6 |               7 |

## Phản hồi tầng 1 (API hiện chỉ trả "được phép")

| rule   | feedback        |   số phản hồi |
|:-------|:----------------|--------------:|
| night  | ALLOWED_WEEKEND |             1 |
| spike  | ALLOWED_OTHER   |            19 |
| spike  | ALLOWED_WEEKEND |             3 |
