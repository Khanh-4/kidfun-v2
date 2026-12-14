# Đồ án chuyên ngành — RQ4: độ trễ cảnh báo hai tầng và chi phí trên máy trẻ (T8.1, T8.2, bản thu gọn)

> **RQ4:** tầng 1 (luật trên máy trẻ) báo nhanh hơn tầng 2 (chấm theo lô ban đêm) bao nhiêu, và tốn thêm bao nhiêu?
>
> **Phạm vi (quyết định 14/12):** không chờ người test chạy flowtest 14 (≥ 5 lần × 2 dòng máy, đo pin 24 giờ). Thay
> bằng ba nguồn số liệu đo được ngay:
> 1. bảng `BehaviorAlert` trên production (cảnh báo **thật** của cả hai tầng, 20/10–13/12/2026, chỉ đọc thời gian);
> 2. lịch sử chạy của tác vụ ban đêm trên GitHub Actions;
> 3. emulator (máy trẻ + máy phụ huynh, bản release `develop` 7e1b69f): đếm request trong 59 phút và chạy kịch bản
>    luật khuya có ghi giờ chính xác.
>
> Pin thật **không** đo được trên emulator, nên phần chi phí dùng số đo gián tiếp (số lần đánh thức, số request).

## 1. Độ trễ trên dữ liệu thật

Độ trễ = `createdAt − slotStart`, tức tính từ **đầu giờ** (tầng 1) hoặc **đầu ngày** (tầng 2) có bất thường, tới lúc
server ghi cảnh báo. Đây là cận trên: bất thường thường bắt đầu muộn hơn đầu giờ / đầu ngày.

| Tầng | Số cảnh báo | p25 | Trung vị | p75 | p90 | ≤ 60 phút |
|---|---|---|---|---|---|---|
| Tầng 1 (khuya + tăng đột biến) | 38 | 44 phút | **64 phút** | 123 phút | 150 phút | 17/38 |
| Tầng 2 (`day_anomaly`) | 6 | 52,7 giờ | **52,8 giờ** | 53,4 giờ | 55,1 giờ | 0/6 |

Tách theo luật (tầng 1):

| Luật | Máy | n | Nhỏ nhất | Trung vị | Lớn nhất |
|---|---|---|---|---|---|
| khuya | máy thật | 3 | 39 phút | 47 phút | 70 phút |
| khuya | emulator (12/12) | 2 | 20 phút | 20 phút | 20 phút |
| tăng đột biến | máy thật | 33 | 27 phút | 65 phút | 178 phút |

- **Tầng 1 nhanh hơn tầng 2 khoảng 50 lần** (64 phút so với 52,8 giờ, so trung vị). Kể cả khi tính tầng 2 từ **cuối**
  ngày (cận dưới), tầng 2 vẫn trễ khoảng 28,8 giờ.
- **Gửi FCM** (`notifiedAt − createdAt`) mất tối đa 2,7 giây ở cả hai tầng, nên gần như toàn bộ độ trễ nằm ở khâu
  phát hiện, không ở khâu gửi.

### 1.1. Vì sao tầng 1 mất khoảng một giờ

Độ trễ tầng 1 = thời gian để đủ ngưỡng (khuya ≥ 10 phút, tăng đột biến ≥ 20 phút) + thời gian chờ worker chạy lần kế
(WorkManager 30 phút/lần, Android được phép dời khi máy ngủ) + vài giây mạng.

- Trên emulator, worker chạy **đúng 30 phút một lần** (15:01:16 → 15:31:16 → 16:01:17), nên độ trễ luật khuya chỉ
  khoảng 20 phút.
- Trên máy thật, đuôi dài (p75 123 phút, lớn nhất 178 phút) đến từ hai nguyên nhân. Thứ nhất, luật tăng đột biến cần
  cộng dồn đủ 20 phút **và** gấp 3 lần mức thường ngày, nên có khi tới cuối giờ mới đủ. Thứ hai, Android dời worker khi
  màn hình tắt (Doze). Luật xét lại 2 giờ trước đó (`LOOKBACK_HOURS = 2`), nên ô giờ bị trễ vẫn được báo, chỉ là báo
  muộn.

### 1.2. Vì sao tầng 2 mất hơn hai ngày

Tác vụ ban đêm hẹn **21:05 giờ VN** và chấm **ngày hôm qua** (ngày phải đủ 24 giờ mới tính được đặc trưng mức ngày).
Theo thiết kế, độ trễ từ đầu ngày tối thiểu là 24 giờ + 21 giờ 05 = **45,1 giờ**.

Ngoài ra, lịch `schedule` của GitHub Actions chạy **trễ hơn giờ hẹn** khá nhiều. Trên 38 lần chạy (05/11–14/12), độ
trễ là: nhỏ nhất 2,4 giờ, trung vị **7,8 giờ**, p75 10,6 giờ, lớn nhất 22,3 giờ. Cộng lại khoảng 45 + 7,8 ≈ 53 giờ,
khớp với trung vị đo được (52,8 giờ).

Nói cách khác, kể cả khi chuyển tác vụ sang chỗ chạy đúng giờ, tầng 2 vẫn không thể báo sớm hơn khoảng một ngày. Đây là
lý do cần tầng 1.

## 2. Đo có kiểm soát trên emulator (kịch bản A1, đêm 14–15/12/2026)

Một script điều khiển cả hai emulator qua adb. Nó mở Chrome trên máy trẻ, vuốt trang mỗi 30 giây trong thời gian dùng,
rồi tắt màn hình. Mỗi 15 giây, script đọc thanh thông báo của máy phụ huynh và ghi lần đầu thấy thông báo KidFun.
Giờ server ghi cảnh báo lấy từ `BehaviorAlert` (hồ sơ test). Hồ sơ này chưa có mức thường ngày, nên luật khuya báo
theo khung 0h–5h (`AFTER_MIDNIGHT`).

| Lần | Dùng máy (giờ VN) | Máy trẻ gửi / server ghi | Máy phụ huynh hiện thông báo | Độ trễ từ lúc bắt đầu dùng | Kết quả |
|---|---|---|---|---|---|
| 1 | 00:05:06–00:20:26 | 00:31:54 | 00:31:54–58 | **26,8 phút** | đúng 1 cảnh báo "lúc 0h trong 15 phút" |
| 2 | 01:35:05–01:50:25 | 02:01:57 | 02:01:57–02:02:02 | **26,9 phút** | đúng 1 cảnh báo "lúc 1h trong 15 phút" |
| Đối chứng | 02:15:04–02:20:12 (5 phút) | — | — | — | không báo (dưới ngưỡng 10 phút), đúng |

- **3/3 lần đúng** (2 lần báo đúng, lần đối chứng không báo), không có thông báo thừa trong suốt đêm.
- Độ trễ tách thành: khoảng 10 phút để đủ ngưỡng, khoảng 17 phút chờ worker chạy lần kế (cả hai lần gửi đều rơi
  đúng nhịp :01 / :31 của lịch 30 phút bắt đầu từ 15:01, dù màn hình đã tắt), và dưới 1 giây gửi qua server + FCM.
- Lần 2 cho thấy cơ chế xét lại giờ trước hoạt động: trẻ dùng máy trong ô 1h, nhưng tới lần chạy 02:01 (đã sang ô 2h)
  worker mới báo, và vẫn báo đúng "lúc 1h".
- So sánh: cũng lần dùng máy này, tầng 2 sớm nhất phải đợi tới 21:05 tối hôm sau mới chấm (khoảng 45 giờ, cộng độ trễ
  GitHub ở mục 1.2).
- Hạn chế riêng của mục này: chỉ 2 lần báo + 1 đối chứng trên một máy ảo. Emulator không vào chế độ Doze sâu như máy
  thật, nên 27 phút là mức lý tưởng; trên máy thật (mục 1) trung vị luật khuya là 47 phút.
- Log thô (giờ UTC) giữ ở máy Khánh, không commit. Đồng hồ emulator lệch server dưới 1 giây.

## 3. Chi phí trên máy trẻ (thay cho đo pin)

Phần đồ án **không thay** vòng đồng bộ 5 phút cũ (vẫn cần cho giới hạn theo app, xem `01-thiet-ke-thu-thap-theo-gio.md`
mục 2.3). Phần đồ án thêm **một** worker Kotlin 30 phút/lần (`HourlyUsageWorker`). Tầng 1 chạy ké trong worker này,
nên không thêm lần đánh thức nào.

Đếm request của máy trẻ trong 59 phút (15:04–16:03 VN, 14/12, KidFun chạy nền, màn hình sáng), lấy từ log `morgan` của
backend:

| Endpoint | Request / 59 phút | Thuộc |
|---|---|---|
| `POST /api/child/session/heartbeat` | 59 | app có sẵn (60 giây/lần) |
| `GET /api/child/blocked-videos` | 32 | app có sẵn (2 phút/lần) |
| `GET /api/child/blocked-apps` | 14 | app có sẵn (vòng 5 phút) |
| `GET /api/child/policy` | 12 | app có sẵn (vòng 5 phút) |
| `POST /api/child/app-usage` | 12 | app có sẵn (vòng 5 phút) |
| **`POST /api/child/app-usage/hourly`** | **2** | **đồ án** (worker 30 phút) |
| `GET /api/child/behavior-baseline` | 0 (6 giờ/lần, đã tải lúc 15:01) | **đồ án** (tầng 1) |
| `POST /api/child/behavior-alerts` | 0 (chỉ khi có cảnh báo) | **đồ án** (tầng 1) |

Quy ra một ngày:

| | Lần đánh thức / ngày | Request / ngày |
|---|---|---|
| App có sẵn (đo được ở trên) | ≥ 1 440 (heartbeat mỗi phút) | ≈ 3 100 (129/giờ × 24) |
| Phần đồ án | 48 (worker) | 48 + 4 (mức thường ngày) + số cảnh báo ≈ **52** |
| Phần đồ án / app có sẵn | ≈ 3% | ≈ **1,7%** |

- Mỗi lần worker chạy mất **0,5–0,6 giây** (log `WM-WorkerWrapper`: Starting → SUCCESS).
- Worker là WorkManager native, không khởi động Flutter engine nền (góp ý GVHD số 3). Nó chỉ chạy khi có mạng, và
  Android được phép gộp với tác vụ của app khác.
- **Kết luận phần chi phí:** phần đồ án thêm khoảng 1,7% số request và 48 lần đánh thức ngắn mỗi ngày. Chi phí pin chủ
  yếu của app trẻ nằm ở các vòng có sẵn (heartbeat 60 giây, đồng bộ 2–5 phút), không nằm ở tầng 1.

## 4. Trả lời RQ4

- **Nhanh hơn bao nhiêu:** tầng 1 báo sau trung vị **64 phút** (dữ liệu thật, n = 38; đo có kiểm soát trên emulator:
  **27 phút** từ lúc trẻ bắt đầu dùng máy, 3/3 lần đúng), tầng 2 sau trung vị
  **52,8 giờ** (n = 6), tức nhanh hơn khoảng **50 lần**. Tầng 2 chậm một phần do thiết kế (phải đủ ngày, chấm lúc
  21:05 ngày sau), một phần do lịch GitHub Actions trễ trung vị 7,8 giờ.
- **Tốn thêm bao nhiêu:** khoảng **1,7%** số request và **48** lần đánh thức ngắn (0,5 giây) mỗi ngày so với lượng app
  vốn có. Tầng 1 chạy ké worker nên không thêm lần đánh thức nào.

## 5. Hạn chế

- **Chưa đo pin thật** (mAh, % pin do app). Số đánh thức và số request chỉ là số đo gián tiếp. Đo 24 giờ trên máy thật
  theo `04-huong-dan-do-pin.md` là hướng phát triển.
- **Độ trễ ở mục 1 tính từ đầu giờ / đầu ngày**, không từ lúc trẻ bắt đầu dùng máy. Giờ bắt đầu chính xác chỉ có ở
  mục 2 (emulator, 3 lần chạy, một máy ảo).
- **Mẫu nhỏ:** tầng 2 có 6 cảnh báo, luật khuya trên máy thật có 3. Hầu hết cảnh báo đến từ **một** máy thật, nên chưa
  nói được về sự khác nhau giữa các dòng máy (ví dụ Xiaomi, Samsung dời tác vụ nền mạnh hơn).
- Cửa sổ đếm request chỉ 59 phút với màn hình sáng. Khi màn hình tắt, Android dời các vòng `Timer.periodic` và worker,
  nên số request thật mỗi ngày thấp hơn ước tính; tỷ lệ 1,7% là ước tính cho lúc máy đang dùng.
- Câu hỏi "phụ huynh có xác nhận đúng không" thuộc RQ5 / T8.3 (36/38 cảnh báo tầng 1 có phản hồi, 14 là "đúng là bất
  thường"), không thuộc RQ4.
