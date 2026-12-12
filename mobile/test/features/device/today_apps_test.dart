import 'package:flutter_test/flutter_test.dart';
import 'package:mobile/features/device/utils/today_apps.dart';

Map<String, dynamic> u(String pkg, String name, int seconds) =>
    {'packageName': pkg, 'appName': name, 'usageSeconds': seconds};

void main() {
  group('buildTodayAppRows', () {
    test('keeps the most used apps, drops KidFun itself and apps under a minute', () {
      final rows = buildTodayAppRows([
        u('com.kidfun.mobile', 'KidFun', 3000),
        u('a.chrome', 'Chrome', 600),
        u('a.game', 'Game', 1800),
        u('a.short', 'Short', 59),
      ], excludePackages: const {'com.kidfun.mobile'});

      expect(rows.map((r) => r.name), ['Game', 'Chrome']);
      expect(rows.map((r) => r.minutes), [30, 10]);
      expect(rows.first.share, 1.0);
      expect(rows.last.share, closeTo(1 / 3, 1e-9));
    });

    test('shows at most four apps', () {
      final rows = buildTodayAppRows([for (var i = 1; i <= 6; i++) u('p$i', 'App $i', i * 120)]);

      expect(rows.length, 4);
      expect(rows.first.name, 'App 6');
    });

    test('returns empty when nothing was used, and falls back to package name', () {
      expect(buildTodayAppRows([]), isEmpty);
      expect(buildTodayAppRows([u('x.y', '', 120)]).single.name, 'x.y');
    });
  });

  test('formatTodayMinutes', () {
    expect(formatTodayMinutes(45), '45 phút');
    expect(formatTodayMinutes(60), '1 giờ');
    expect(formatTodayMinutes(65), '1 giờ 5 phút');
  });
}
