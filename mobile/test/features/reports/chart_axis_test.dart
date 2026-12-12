import 'package:flutter_test/flutter_test.dart';
import 'package:mobile/features/reports/utils/chart_axis.dart';

void main() {
  group('minutesAxis', () {
    test('đỉnh trục là bội số của bước, không sinh nhãn lẻ (192m đè 180m)', () {
      final axis = minutesAxis(154); // flowtest 18: maxY cũ = 154 × 1,25 = 192

      expect(axis.maxY % axis.interval, 0);
      expect(axis.maxY, greaterThanOrEqualTo(154));
    });

    test('không quá 4 vạch dù số phút lớn', () {
      for (final m in [5.0, 45.0, 154.0, 400.0, 900.0]) {
        final axis = minutesAxis(m);
        expect(axis.maxY / axis.interval, lessThanOrEqualTo(4), reason: 'max=$m');
        expect(axis.maxY, greaterThan(m), reason: 'max=$m');
      }
    });

    test('không có dữ liệu thì trục 0–60 phút', () {
      final axis = minutesAxis(0);
      expect(axis.maxY, 60);
    });
  });

  group('formatAxisMinutes', () {
    test('dưới 1 giờ ghi phút, từ 1 giờ ghi giờ', () {
      expect(formatAxisMinutes(0), '');
      expect(formatAxisMinutes(30), '30m');
      expect(formatAxisMinutes(60), '1h');
      expect(formatAxisMinutes(90), '1h30');
    });
  });
}
