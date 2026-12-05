# Luồng 18 — Hồi quy toàn bộ app trước báo cáo đồ án (12/2026)

Mục tiêu: chạy lại **mọi tính năng** của app phụ huynh và app trẻ trên máy thật, một lần, bằng APK build từ `develop`
mới nhất. Kết quả luồng này là căn cứ để Khanh sửa lỗi lần cuối trước buổi báo cáo (còn ~2 tuần) và chọn phần nào đưa
vào demo.

- Mục đánh dấu **⭐** sẽ xuất hiện trong demo bảo vệ: **bắt buộc đạt**, làm trước nếu thiếu thời gian.
- Mỗi mục ghi `[x]` khi đạt. Khi không đạt: ghi số mục + **giờ:phút xảy ra** vào bảng cuối file, gửi Logcat theo
  [mẫu báo lỗi](README.md#mẫu-báo-lỗi). Lỗi ⭐ thì báo Khanh **ngay**, không đợi làm xong cả file.
- Không ghi tên thật của bé hay tiêu đề video thật vào file này; dùng "Bé Test" và mô tả chung ("video hoạt hình").

## Lịch làm gợi ý

| Buổi | Phần | Thời gian |
|---|---|---|
| Buổi 1 | 0, A, B, C, D, E | ~2,5 giờ |
| Buổi 2 | F, G, H, I, J | ~2,5 giờ |
| Buổi 3 | K, L | ~1,5 giờ |
| Qua đêm (bắt đầu tối buổi 1 hoặc 2) | M | 23:50–00:10 và sáng sau 06:00 |

## Phần 0 — Chuẩn bị

1. `git checkout develop && git pull && git rev-parse --short HEAD` → ghi mã commit vào bảng cuối file.
2. Build và cài **cả hai** app từ cùng mã commit đó: máy trẻ (máy thật) và máy phụ huynh (máy thật hoặc emulator).
   Cách build xem [00-chuan-bi.md](00-chuan-bi.md).
3. Dùng **tài khoản phụ huynh test** và hồ sơ **"Bé Test"**. Phần A tạo thêm 1 tài khoản mới để thử đăng ký — tài
   khoản đó dùng xong có thể bỏ.
4. Máy trẻ: bật Wi-Fi/4G ổn định, pin > 50%, **tắt tối ưu pin cho KidFun** (Cài đặt → Ứng dụng → KidFun → Pin →
   Không hạn chế).
5. Logcat máy trẻ, ô lọc:
   ```
   tag:flutter | tag:AppLimit | tag:SchoolMode | tag:WebFilter | tag:YouTubeTracker | tag:HourlyUsageWorker | tag:Tier1Client
   ```
   Để Logcat chạy suốt buổi; khi có lỗi, copy đoạn quanh giờ lỗi.

- [ ] Hai app cùng mã commit, mở được, không văng.

---

## Phần A — Tài khoản phụ huynh

| # | Làm | Mong đợi | Đạt |
|---|---|---|---|
| A1 | Mở app lần đầu → chọn vai trò **Phụ huynh** | Vào màn đăng nhập | [ ] |
| A2 | **Đăng ký** tài khoản mới bằng email chưa dùng | Tạo được, vào trang chủ (chưa có hồ sơ: "Chưa có hồ sơ nào") | [ ] |
| A3 | Đăng ký lại **cùng email** đó | Báo lỗi email đã tồn tại, không văng | [ ] |
| A4 | Đăng xuất → đăng nhập bằng email + **sai mật khẩu** | Báo lỗi rõ ràng, không vào được | [ ] |
| A5 | Bỏ trống email hoặc mật khẩu → bấm đăng nhập | "Vui lòng nhập đủ email và mật khẩu" | [ ] |
| A6 ⭐ | Đăng nhập **tài khoản test** bằng email + đúng mật khẩu | Vào trang chủ, thấy "Bé Test" | [ ] |
| A7 | Đăng xuất → **Đăng nhập bằng Google** | Vào được; nếu tài khoản Google mới thì được hỏi số điện thoại | [ ] |
| A8 | **Quên mật khẩu**: nhập email tài khoản phụ (A2) → nhận OTP qua email → nhập OTP + mật khẩu mới | Đổi được; mật khẩu mới đăng nhập được, mật khẩu cũ thì không | [ ] |
| A9 | Quên mật khẩu: nhập OTP 5 số / mật khẩu mới 5 ký tự | "OTP phải đủ 6 chữ số" / "Mật khẩu mới phải từ 6 ký tự" | [ ] |
| A10 ⭐ | Đăng nhập tài khoản test → vuốt tắt hẳn app → mở lại | Vẫn đăng nhập, không phải nhập lại | [ ] |

## Phần B — Hồ sơ trẻ

| # | Làm | Mong đợi | Đạt |
|---|---|---|---|
| B1 | Tạo hồ sơ mới "Bé Phụ" (có ngày sinh) | Hiện trong "Hồ sơ các bé" | [ ] |
| B2 | Sửa "Bé Phụ": đổi tên, đổi ngày sinh → Lưu → mở lại | Giá trị mới được giữ | [ ] |
| B3 | Tạo hồ sơ **không** nhập ngày sinh | Thẻ hồ sơ ghi "Chưa cập nhật ngày sinh" | [ ] |
| B4 | Xoá "Bé Phụ" và hồ sơ B3 (trong màn sửa hồ sơ) | Hỏi xác nhận; xoá xong biến mất khỏi danh sách | [ ] |
| B5 ⭐ | Mở "Bé Test": tên, ngày sinh đúng; các mục chức năng đều mở được | Không có màn trắng / "Không tìm thấy" / xoay mãi | [ ] |

## Phần C — Ghép nối và quản lý thiết bị

Nếu máy trẻ đang liên kết với "Bé Test" và đang thu dữ liệu: **không** gỡ liên kết để làm C1–C4. Dùng máy thứ hai
(hoặc emulator) cho C1–C4 nếu có; còn C8–C9 để **cuối buổi 3** (gỡ liên kết cắt chuỗi dữ liệu dùng cho đồ án). Ghi
giờ gỡ và giờ ghép lại.

| # | Làm | Mong đợi | Đạt |
|---|---|---|---|
| C1 | Máy chưa liên kết: mở app → vai trò **Trẻ em** | "Thiết bị chưa liên kết", nút **Quét mã QR** | [ ] |
| C2 | Máy phụ huynh: Thiết bị → thêm thiết bị → hiện mã QR. Máy trẻ quét | Ghép thành công | [ ] |
| C3 | Sau ghép: app hỏi lần lượt các quyền (Dữ liệu sử dụng, Trợ năng, Quản trị thiết bị, Thông báo, Vị trí "Luôn cho phép", Micro) | Mỗi quyền mở đúng trang cài đặt; cấp xong quay lại app | [ ] |
| C4 | Cố ý **tắt quyền Trợ năng** của KidFun rồi mở lại app trẻ | Pop-up liệt kê quyền còn thiếu, bấm vào mở đúng trang | [ ] |
| C5 ⭐ | Máy phụ huynh → Thiết bị | Máy trẻ **trực tuyến**, gán đúng "Bé Test" | [ ] |
| C6 | Tắt mạng máy trẻ 3 phút | Phụ huynh thấy máy trẻ **ngoại tuyến** (có thể trễ 1–2 phút); bật mạng lại → trực tuyến | [ ] |
| C7 | "Gán hồ sơ" thiết bị sang hồ sơ khác rồi gán lại "Bé Test" | "Đã cập nhật hồ sơ thiết bị"; máy trẻ nhận giới hạn của hồ sơ đang gán | [ ] |
| C8 | (Cuối buổi 3) Phụ huynh **Xoá thiết bị** | "Đã xoá thiết bị thành công"; máy trẻ tự về màn ghép nối trong ~1 phút, báo "Bố mẹ đã gỡ thiết bị này…" | [ ] |
| C9 | (Cuối buổi 3) Ghép lại máy trẻ với "Bé Test" | Ghép được; dữ liệu cũ của bé vẫn còn bên phụ huynh | [ ] |

## Phần D — Giới hạn thời gian và đồng hồ đếm ngược

| # | Làm | Mong đợi | Đạt |
|---|---|---|---|
| D1 ⭐ | Phụ huynh: Giới hạn thời gian → sửa giới hạn **hôm nay** → Lưu → mở lại màn | Giá trị mới được giữ | [ ] |
| D2 ⭐ | Nhìn máy trẻ ngay sau D1 | Trong ~10 giây đồng hồ đổi theo; "Đã dùng" giữ nguyên (±5 giây) | [ ] |
| D3 | Tăng rồi giảm hạn mức 3 lần liên tiếp | "Đã dùng" không trôi; còn lại = hạn mức − đã dùng | [ ] |
| D4 | Bấm Home, dùng app khác 5 phút, quay lại KidFun | Còn lại giảm ~5 phút; phụ huynh thấy đã dùng tăng ~5 phút | [ ] |
| D5 | Đang mở KidFun, tắt màn hình 2 phút, mở lại | Còn lại gần như không đổi (lệch ≤ 10 giây) | [ ] |
| D6 | Chỉnh hạn mức để còn ~31 phút rồi để chạy (có thể chỉnh hạn mức để nhảy nhanh tới từng mốc) | Cảnh báo **"Còn 30 phút"**, **"Còn 15 phút"**, **"Còn 5 phút!"** đúng lúc | [ ] |
| D7 ⭐ | Để hết giờ | Máy trẻ **khoá**: mở app khác bị đẩy về màn hết giờ; vẫn có nút xin thêm giờ và SOS | [ ] |
| D8 | Còn ~5 phút: bấm Home rồi tắt màn hình ngay, chờ 8 phút, mở máy | **Không** bị khoá oan; còn lại ≈ 5 phút (đã sửa ở PR #390) | [ ] |
| D9 | Ghi còn lại → **khởi động lại** máy trẻ → mở KidFun | Còn lại ≈ số đã ghi (lệch ≤ 2 phút), không về đầy hạn mức | [ ] |
| D10 | Đặt hạn mức hôm nay = **0 phút** | Máy trẻ khoá ngay | [ ] |
| D11 | Đặt hạn mức rất lớn (hoặc không giới hạn nếu có) | Không khoá; nếu không giới hạn thì hiện "Hôm nay con có thể thoải mái sử dụng thiết bị 🎉" | [ ] |

## Phần E — Xin thêm giờ

| # | Làm | Mong đợi | Đạt |
|---|---|---|---|
| E1 ⭐ | Máy trẻ: **Xin thêm giờ** → chọn lý do + 15 phút → Gửi | "Đã gửi! 🎉", trạng thái "Đang chờ phụ huynh..." | [ ] |
| E2 ⭐ | Máy phụ huynh (app đang mở) | Nhận thông báo xin thêm giờ, thấy lý do + số phút | [ ] |
| E3 ⭐ | Phụ huynh **Duyệt** | Máy trẻ: "Phụ huynh đã cho thêm 15 phút!", còn lại +15 phút | [ ] |
| E4 | Yêu cầu mới → phụ huynh **Từ chối** | Máy trẻ: "Phụ huynh đã từ chối yêu cầu.", còn lại không đổi | [ ] |
| E5 | App phụ huynh **tắt hẳn** → trẻ gửi yêu cầu → bấm thông báo đẩy | Mở đúng yêu cầu, duyệt được | [ ] |
| E6 | Máy trẻ **đã hết giờ** (bị khoá) → xin 15 phút → duyệt | Mở khoá, còn ~15 phút tính từ lúc duyệt | [ ] |
| E7 | Chọn "Lý do khác" + gõ nội dung | Phụ huynh thấy đúng nội dung đã gõ | [ ] |
| E8 | Trong cả phần E | Máy phụ huynh không hiện nhầm thông báo của máy trẻ và ngược lại | [ ] |

## Phần F — Chặn ứng dụng, giới hạn từng app, chế độ đi học, lọc web

Làm mỗi mục **hai lần**: (a) KidFun đang mở trên máy trẻ, (b) KidFun chạy nền (bấm Home, đang dùng app khác).

| # | Làm | Mong đợi | (a) | (b) |
|---|---|---|---|---|
| F1 ⭐ | Chặn ứng dụng: chặn 1 app (vd một game) | Mở app đó → bị chặn ngay, không cần khởi động lại app trẻ | [ ] | [ ] |
| F2 ⭐ | Bỏ chặn app ở F1 | Mở lại được | [ ] | [ ] |
| F3 | Giới hạn theo app: đặt 1 app = 5 phút, dùng hết 5 phút | Bị chặn khi hết 5 phút; app khác vẫn dùng được | [ ] | [ ] |
| F4 | Xoá giới hạn ở F3 | App đó dùng lại được | [ ] | [ ] |
| F5 | Chế độ đi học: đặt lịch bao giờ hiện tại (vd bây giờ → +30 phút), cho phép 1–2 app | App không được phép bị chặn (thông báo chế độ đi học); app được phép mở được | [ ] | [ ] |
| F6 | Hết khung giờ học (hoặc tắt lịch) | Mọi app mở lại bình thường | [ ] | [ ] |
| F7 ⭐ | Lọc web: bật 1 danh mục → mở 1 trang thuộc danh mục trên Chrome | Bị chặn, không cần khởi động lại app trẻ | [ ] | [ ] |
| F8 | Lọc web: thêm tên miền tự chọn (vd `example.com`) → mở trên Chrome | Bị chặn | [ ] | [ ] |
| F9 | Xoá tên miền F8, tắt danh mục F7 | Vào lại được | [ ] | [ ] |
| F10 | Lặp F8 trên trình duyệt khác (Samsung Internet / Firefox nếu có) | Bị chặn; ghi trình duyệt nào **không** chặn được | [ ] | [ ] |

## Phần G — Vị trí và vùng an toàn

Máy trẻ cần quyền vị trí **"Luôn cho phép"**.

| # | Làm | Mong đợi | Đạt |
|---|---|---|---|
| G1 ⭐ | Phụ huynh mở bản đồ vị trí của "Bé Test" | Hiện vị trí máy trẻ + thời điểm cập nhật | [ ] |
| G2 ⭐ | Bấm **🎯** (yêu cầu vị trí) khi KidFun đang mở trên máy trẻ | "Đã gửi yêu cầu…", trong ~20 giây chấm vị trí cập nhật | [ ] |
| G3 | Như G2 khi máy trẻ ở màn hình chính / tắt màn hình | Vẫn cập nhật trong ~20 giây; máy trẻ không hiện thông báo | [ ] |
| G4 | Lịch sử vị trí | Có các điểm / đường đi trong ngày | [ ] |
| G5 ⭐ | Tạo vùng an toàn (nút ➕) quanh vị trí hiện tại, đặt tên + bán kính | Vòng tròn hiện trên bản đồ | [ ] |
| G6 | Chạm vào vùng → **Sửa** tên + bán kính → Lưu | Vòng tròn đổi kích thước; chạm lại thấy tên mới | [ ] |
| G7 | Tạo vùng nhỏ (~100 m), mang máy trẻ đi **ra khỏi** vùng rồi quay vào | Phụ huynh nhận thông báo **rời vùng** và **vào vùng**; bấm thông báo mở bản đồ | [ ] |
| G8 | Chạm vùng → **Xoá** → xác nhận | Vùng biến mất | [ ] |
| G9 | Hồ sơ chưa liên kết máy nào → bấm 🎯 | "Chưa có thiết bị nào liên kết với hồ sơ này" | [ ] |

## Phần H — SOS

| # | Làm | Mong đợi | Đạt |
|---|---|---|---|
| H1 ⭐ | Máy trẻ bấm **🆘 GỬI SOS** → xác nhận | Máy trẻ ghi âm 15 giây rồi báo đã gửi | [ ] |
| H2 ⭐ | Máy phụ huynh đang mở app | Pop-up SOS hiện | [ ] |
| H3 ⭐ | Bấm **Xem chi tiết** | Màn SOS có bản đồ vị trí, **phát được ghi âm 15 giây**, nút **Đã nhận được SOS** | [ ] |
| H4 | Bấm **Đã nhận được SOS** → **Đã giải quyết xong** | Trạng thái đổi; thông báo trên thanh trạng thái biến mất | [ ] |
| H5 | Thoát / mở lại app phụ huynh 2–3 lần | Pop-up SOS đã xử lý **không** hiện lại | [ ] |
| H6 | SOS mới khi app phụ huynh **tắt hẳn** → bấm thông báo đẩy | Mở màn SOS có nút xử lý, nghe được ghi âm | [ ] |
| H7 | SOS khi máy trẻ **đang bị khoá vì hết giờ** | Vẫn gửi được | [ ] |
| H8 | Lịch sử SOS | Có các SOS vừa gửi với đúng trạng thái | [ ] |

## Phần I — YouTube

Xem mỗi loại vài phút, **thoát YouTube** rồi mới kiểm tra bên phụ huynh (nhật ký gửi khi rời YouTube).

| # | Làm | Mong đợi | Đạt |
|---|---|---|---|
| I1 ⭐ | Xem 1 **video dài** 3 phút | Nhật ký YouTube: 1 dòng, đúng tiêu đề, đúng kênh, thời lượng ≈ 3 phút | [ ] |
| I2 | Video dài ở **toàn màn hình**, bật phụ đề (CC) | Vẫn 1 dòng, không tách theo câu phụ đề, không có dòng "Suggested video" | [ ] |
| I3 | Lướt 5 **Shorts**, mỗi cái ~10 giây | Mỗi Short 1 dòng, đúng tiêu đề + `@người đăng`, không lấy nhầm @ của Short bên cạnh | [ ] |
| I4 | Để video phát rồi bấm Home (thu nhỏ / chạy nền) 2 phút, nếu tài khoản cho phép | Vẫn ghi đúng tiêu đề | [ ] |
| I5 | Thời điểm xem trong nhật ký | Đúng giờ bắt đầu xem (lệch ≤ 1 phút) | [ ] |
| I6 | YouTube — tổng quan | Có tổng thời gian, số video, kênh xem nhiều | [ ] |
| I7 | Nhật ký: **chặn** 1 video → máy trẻ mở lại video đó | Bị chặn; **bỏ chặn** → xem lại được | [ ] |
| I8 | Cảnh báo AI (YouTube) | Mở được (rỗng cũng được) | [ ] |
| I9 | Khởi động lại máy trẻ → xem video → thoát | Nhật ký vẫn ghi | [ ] |

## Phần J — Báo cáo và lịch sử

| # | Làm | Mong đợi | Đạt |
|---|---|---|---|
| J1 ⭐ | Báo cáo dùng app — **ngày** | Có danh sách app + số phút; tổng gần bằng "Đã dùng" trên máy trẻ (lệch ≤ 10%) | [ ] |
| J2 | Báo cáo dùng app — **tuần** | Biểu đồ 7 ngày, ngày không dùng = 0 | [ ] |
| J3 | Màn Báo cáo (ngày / tuần) | Mở được, số liệu khớp J1–J2 | [ ] |
| J4 | Lịch sử hoạt động | Có các sự kiện vừa làm (chặn app, xin giờ, SOS…) | [ ] |
| J5 | Đổi ngày xem (hôm qua, tuần trước) | Số liệu đổi theo, không lỗi | [ ] |

## Phần K — AI Insights và cảnh báo hành vi (phần chính của đồ án)

| # | Làm | Mong đợi | Đạt |
|---|---|---|---|
| K1 ⭐ | Mở **AI Insights** của "Bé Test" | Mở được, không lỗi mạng | [ ] |
| K2 | Bé chưa có ngày sinh → màn yêu cầu nhập; nhập xong | Tải lại nội dung đầy đủ | [ ] |
| K3 ⭐ | Thẻ **"Dự đoán ngày mai"** | Số phút dự đoán, "/ giới hạn …", "Khả năng dùng hết giờ: N%" có màu (xanh < 50%, vàng, đỏ ≥ 80%); hoặc ghi rõ "Cần thêm N ngày dữ liệu…" | [ ] |
| K4 ⭐ | **Thói quen theo giờ** (heatmap) | Ô đậm ở các giờ bé hay dùng, khớp thực tế | [ ] |
| K5 ⭐ | **Thói quen & gợi ý** | Nhóm thói quen + gợi ý có nguồn; hoặc trạng thái thiếu dữ liệu ghi rõ | [ ] |
| K6 ⭐ | Mở **Cảnh báo hành vi** | Danh sách cảnh báo có lý do; rỗng thì "Chưa có cảnh báo nào…" | [ ] |
| K7 | Mở 1 cảnh báo → **"Đúng là bất thường"** (một cái) và **"Được phép"** (cái khác, nhập lý do) | Gửi được; mở lại vẫn thấy trạng thái đã chọn | [ ] |
| K8 | Bấm thông báo đẩy cảnh báo hành vi (nếu có trong thời gian test) | Mở đúng cảnh báo đó | [ ] |
| K9 | Dùng máy trẻ liên tục lúc khuya (sau 23:00, làm cùng phần M) | Có cảnh báo dùng máy khuya về phụ huynh; ghi giờ để Khanh đối chiếu | [ ] |
| K10 | Tắt mạng máy phụ huynh → mở AI Insights → bật mạng → Thử lại | "Không tải được dữ liệu, vui lòng kiểm tra mạng." + nút Thử lại; bật mạng bấm Thử lại thì tải được | [ ] |

## Phần L — Độ ổn định, mạng, chạy nền

Có lỗi **"connection error"** chưa rõ nguyên nhân trên máy test (log server không thấy lỗi). Phần này nhằm bắt lại nó:
mỗi lần thấy "connection error", "Mất kết nối" hay "Lỗi kết nối mạng", ghi **giờ:phút**, **máy nào**, **màn hình
nào** vào bảng cuối file và copy Logcat 1 phút quanh đó.

| # | Làm | Mong đợi | Đạt |
|---|---|---|---|
| L1 | Tắt Wi-Fi/4G máy trẻ 2 phút khi đang mở KidFun | Hiện "Mất kết nối"; đồng hồ **vẫn đếm** | [ ] |
| L2 | Bật mạng lại | Tự hết "Mất kết nối" trong ≤ 1 phút, không phải mở lại app; phụ huynh thấy đã dùng đúng | [ ] |
| L3 | Chuyển Wi-Fi ↔ 4G khi đang mở KidFun | Không văng, không đòi ghép lại | [ ] |
| L4 | Trình duyệt máy trẻ mở `https://kidfun-backend.vercel.app/api/profiles` | Hiện một dòng JSON báo lỗi đăng nhập (401) = máy vào được server. Không mở được: ghi mạng đang dùng | [ ] |
| L5 | Để máy trẻ chạy nền 1 giờ (dùng app khác bình thường) | Phụ huynh: máy trẻ vẫn trực tuyến, đã dùng tăng đều, không có thông báo lỗi | [ ] |
| L6 | Cài đặt → KidFun → **Buộc dừng** → dùng app khác 5 phút → mở lại KidFun | KidFun chạy lại; giới hạn / chặn app áp dụng lại; ghi khoảng thời gian không bị chặn (nếu có) | [ ] |
| L7 | Khởi động lại máy trẻ, **không** mở KidFun, mở app bị chặn | Vẫn bị chặn (dịch vụ tự chạy khi khởi động) | [ ] |
| L8 | App phụ huynh để nền 30 phút rồi mở lại | Dữ liệu tải lại, không bị đăng xuất | [ ] |

## Phần M — Qua đêm (00:00 và 06:00)

Ngày trong KidFun đổi lúc **06:00 sáng** giờ VN (không phải 00:00).

| # | Làm | Mong đợi | Đạt |
|---|---|---|---|
| M1 | ~23:55 mở KidFun máy trẻ, để chạy qua 00:00 | Đồng hồ đếm tiếp, **không** reset về đầy hạn mức lúc 00:00 | [ ] |
| M2 | ~00:05 tắt màn hình 1 phút rồi mở lại | Không lỗi, không khoá oan | [ ] |
| M3 | Máy trẻ đã **hết giờ** (bị khoá) trước khi ngủ | Sau 00:00 vẫn khoá; **sau 06:00** tự mở, đủ hạn mức ngày mới | [ ] |
| M4 | Giới hạn từng app (F3) hết từ tối hôm trước | Sau 00:00 vẫn chặn; sau 06:00 dùng lại được | [ ] |
| M5 | Tối tắt màn hình khi **còn giờ**, sáng sau 06:00 mở máy | Không bị khoá; đủ hạn mức ngày mới | [ ] |
| M6 | Sáng hôm sau mở AI Insights | Dự đoán / heatmap đã cập nhật theo đêm qua | [ ] |
| M7 | **Khanh kiểm tra**: log tác vụ ban đêm `thesis-nightly` | Chạy xong, không lỗi, có "Bé Test" trong số trẻ được tính | [ ] |

---

## Tổng hợp gửi Khanh

| Phần | Đạt / tổng | Mục ⭐ không đạt |
|---|---|---|
| A Tài khoản | / 10 | |
| B Hồ sơ | / 5 | |
| C Thiết bị | / 9 | |
| D Đồng hồ | / 11 | |
| E Xin thêm giờ | / 8 | |
| F Chặn / lọc (a + b) | / 20 | |
| G Vị trí | / 9 | |
| H SOS | / 8 | |
| I YouTube | / 9 | |
| J Báo cáo | / 5 | |
| K AI | / 10 | |
| L Ổn định | / 8 | |
| M Qua đêm | / 7 | |

## Ghi chép

| Mục | Giá trị |
|---|---|
| Mã commit (cả hai app) | |
| Máy trẻ (mẫu / Android) | |
| Máy phụ huynh (máy thật / emulator, Android) | |
| Ngày test từng buổi | |
| Giờ gỡ / ghép lại thiết bị (C8–C9) | |

### Lỗi gặp

| Mục | Giờ:phút | Máy | Mô tả ngắn | Đã gửi Logcat? |
|---|---|---|---|---|
| | | | | |

### Các lần thấy "connection error" / "Mất kết nối" (phần L)

| Giờ:phút | Máy | Màn hình | Wi-Fi hay 4G | Tự hết sau bao lâu |
|---|---|---|---|---|
| | | | | |
