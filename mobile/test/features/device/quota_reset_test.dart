import 'package:flutter_test/flutter_test.dart';
import 'package:mobile/features/device/utils/quota_reset.dart';

// Ngày hạn mức bắt đầu 06:00 (khớp server vnQuotaDayRange). Trẻ bị khoá lúc
// 00:00–05:59 được mở khoá lúc 06:00 SÁNG NAY, không phải sáng mai (flowtest 18:
// 03:49 Chủ nhật màn khoá đếm 26:10:05).
void main() {
  test('03:49 → mở khoá 06:00 cùng ngày, nhãn "sáng nay"', () {
    final now = DateTime(2026, 12, 13, 3, 49);
    expect(nextQuotaReset(now), DateTime(2026, 12, 13, 6));
    expect(quotaResetLabel(now), '06:00 sáng nay');
  });

  test('21:00 → mở khoá 06:00 hôm sau, nhãn "sáng ngày mai"', () {
    final now = DateTime(2026, 12, 12, 21);
    expect(nextQuotaReset(now), DateTime(2026, 12, 13, 6));
    expect(quotaResetLabel(now), '06:00 sáng ngày mai');
  });

  test('đúng 06:00 → mốc kế tiếp là 06:00 hôm sau', () {
    final now = DateTime(2026, 12, 13, 6);
    expect(nextQuotaReset(now), DateTime(2026, 12, 14, 6));
  });

  test('23:59 ngày cuối tháng sang 06:00 ngày đầu tháng sau', () {
    expect(nextQuotaReset(DateTime(2026, 12, 31, 23, 59)), DateTime(2027, 1, 1, 6));
  });
}
