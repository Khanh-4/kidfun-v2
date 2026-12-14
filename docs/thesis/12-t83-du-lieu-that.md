# Đồ án chuyên ngành — T8.3: M1, M2 và phản hồi phụ huynh trên dữ liệu thật

> Số liệu: `ml/reports/t83_real_data.md`, sinh bằng `python -m models.real_eval` ngày 15/12/2026. Lệnh chỉ đọc qua
> `GET /api/cron/thesis-data`, giống tác vụ ban đêm. Snapshot nằm trong `ml/data/real/` (không commit). Tỷ lệ phụ
> huynh xác nhận lấy từ bảng `BehaviorAlert` (chỉ đọc), vì `thesis-data` chưa trả phản hồi `CONFIRMED`. Báo cáo chỉ
> dùng số thứ tự "trẻ k", không có mã hồ sơ hay tên.

## 1. Dữ liệu thật có được

| | Giá trị |
|---|---|
| Hồ sơ trẻ trong hệ thống | 10 |
| Hồ sơ có dữ liệu theo giờ | **2**: một máy thật (trẻ 4) và một emulator test (3 ngày, không dùng để đánh giá) |
| Khoảng thời gian | 02/11 – 14/12/2026 (43 ngày) |
| Số ngày trẻ 4 có dữ liệu | **20 / 43**; các ngày còn lại máy offline hoặc không ai dùng |
| Ngày đủ điều kiện M1 (có ≥ 7 ngày lịch sử và có ngày kế tiếp) | 12 |
| Ngày đủ điều kiện M2 mức ngày (≥ 14 ngày dữ liệu trước đó) | 6 |

Chỉ có **một trẻ thật**, nên mọi con số dưới đây là **mô tả** một trường hợp, không phải kiểm định. Wilcoxon theo trẻ
(T8.4) cần ≥ 6 trẻ nên không chạy.

## 2. M1 — dự đoán số phút ngày mai (T8.3.2)

| | Gói M1 production | MA7 (cơ sở) |
|---|---|---|
| MAE (12 ngày, trẻ 4) | **297,7 phút** | 311,9 phút |

- Gói M1 tốt hơn MA7 khoảng **4,5%**, cùng chiều với kết quả trên dữ liệu mô phỏng (`07-ket-qua-m1-hoan-chinh.md`),
  nhưng 12 ngày của một trẻ không đủ để nói là hơn thật.
- Sai số rất lớn (gần 5 giờ) vì hành vi dùng máy thật rất thất thường: trung bình theo tuần dao động từ 64 tới
  515 phút/ngày, và máy hay offline nhiều ngày liền. Mô hình huấn luyện trên dữ liệu mô phỏng (đều đặn hơn) chưa quen
  kiểu dữ liệu này.
- Xác suất "dùng hết giờ": chỉ 2/12 ngày thật sự dùng hết giờ. Brier 0,31, ROC-AUC 0,20. Với 2 ngày dương, hai số này
  gần như không mang thông tin. 1/12 ngày có p ≥ 0,8 (ngưỡng server gửi cảnh báo dự đoán).

## 3. M2 — phát hiện bất thường (T8.3.3)

**Tầng 2 mức ngày (DBSCAN):** chấm được 6 ngày thì cả **6** đều bị đánh dấu bất thường (7 cảnh báo/tuần). Lý do có
thể: mức thường ngày của trẻ 4 được tính từ chuỗi có nhiều ngày trống, nên gần như ngày nào có dùng máy cũng lệch xa
"bình thường". Muốn dùng được ngoài thực tế, tầng 2 cần loại các ngày máy offline khỏi mức thường ngày.

**Phụ huynh xác nhận** (bảng `BehaviorAlert`, hồ sơ máy thật, 20/10 – 14/12):

| Luật | Số cảnh báo | "Đúng là bất thường" | "Được phép" | Tỷ lệ xác nhận đúng |
|---|---|---|---|---|
| Tầng 1 — khuya | 3 | 2 | 1 | 2/3 |
| Tầng 1 — tăng đột biến | 34 | 12 | 22 | **35%** |
| Tầng 2 — mức ngày | 6 | 3 | 3 | 3/6 |
| **Tổng** | 43 | 17 | 26 | **40%** |

- Mọi cảnh báo của máy thật đều có phản hồi. Phụ huynh coi khoảng 6/10 cảnh báo là "được phép", chủ yếu ở luật tăng
  đột biến (lý do "khác": 19, "cuối tuần": 3).
- Trên dữ liệu mô phỏng, luật tầng 1 đã cá nhân hoá có tỷ lệ báo nhầm 42% (`09-tang1-phan-hoi-m3-m4.md`). Trên dữ liệu
  thật, nếu coi "được phép" là báo nhầm thì tỷ lệ này là 60%, cao hơn mô phỏng. Tuy vậy, "được phép" không hẳn là báo
  sai: có thể phụ huynh biết bé dùng nhiều và đồng ý.

## 4. Phản hồi có giảm báo nhầm không — RQ5 trên dữ liệu thật (T8.3.4)

Cảnh báo tăng đột biến của máy thật theo tuần, chia cho số ngày máy có dữ liệu:

| Tuần (từ) | Ngày có dữ liệu | Cảnh báo | Cảnh báo / ngày | "Được phép" trong tuần |
|---|---|---|---|---|
| 09/11 | 6 | 8 | 1,3 | 4 |
| 16/11 | 5 | 18 | 3,6 | 12 |
| 23/11 | 2 | 5 | 2,5 | 5 |
| 30/11 | 1 | 2 | 2,0 | 0 |

- Số cảnh báo tuyệt đối giảm (18 → 5 → 2) sau tuần có 12 phản hồi "được phép", nhưng **chia theo ngày có dữ liệu thì
  không thấy giảm rõ**. Phần lớn mức giảm đến từ việc máy offline nhiều hơn.
- Tuần 16/11 trẻ dùng trung bình 515 phút/ngày (gấp khoảng 5 lần các tuần khác), nên số cảnh báo cao tuần đó là phản
  ánh đúng hành vi lạ, không phải lỗi luật.
- **Kết luận:** dữ liệu thật **không đủ** để trả lời RQ5. Câu trả lời cho RQ5 vẫn dựa trên mô phỏng (`09`): phản hồi
  giảm báo nhầm mà giữ recall.

## 5. Tóm tắt T8.3

- Hệ thống chạy đầu cuối trên dữ liệu thật: thu thập theo giờ → M1 dự đoán mỗi tối → tầng 1 trên máy và tầng 2 ban đêm
  gửi cảnh báo → phụ huynh phản hồi (43/43 cảnh báo có phản hồi).
- Về **độ chính xác**, dữ liệu thật chỉ có một trẻ, 20 ngày, nên chỉ dùng để mô tả. Kết luận định lượng của RQ1–RQ3,
  RQ5 vẫn dựa trên dữ liệu mô phỏng và hai bộ dữ liệu công khai (`06`–`09`).
- Ba bài học cho bản sau: (1) loại ngày máy offline khỏi mức thường ngày của tầng 2; (2) huấn luyện lại hoặc hiệu chỉnh
  M1 khi có thêm dữ liệu thật; (3) thêm phản hồi `CONFIRMED` vào `thesis-data` để tác vụ ban đêm tự tính tỷ lệ xác
  nhận.
