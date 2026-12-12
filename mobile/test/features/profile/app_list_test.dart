import 'package:flutter_test/flutter_test.dart';
import 'package:mobile/features/profile/utils/app_list.dart';

void main() {
  group('mergeAppsByPackage', () {
    test('gộp app cùng package từ nhiều máy, cộng thời gian dùng', () {
      final merged = mergeAppsByPackage([
        {'packageName': 'com.google.android.gms', 'appName': 'Play services', 'usageSeconds': 60, 'deviceId': 1},
        {'packageName': 'com.example.game', 'appName': 'Game', 'usageSeconds': 30, 'deviceId': 1},
        {'packageName': 'com.google.android.gms', 'appName': 'Play services', 'usageSeconds': 40, 'deviceId': 2},
      ]);

      expect(merged.map((a) => a['packageName']), ['com.google.android.gms', 'com.example.game']);
      expect(merged.first['usageSeconds'], 100);
    });

    test('bỏ chính KidFun khỏi danh sách', () {
      final merged = mergeAppsByPackage([
        {'packageName': kidfunPackage, 'appName': 'KidFun', 'usageSeconds': 900},
        {'packageName': 'com.example.game', 'appName': 'Game', 'usageSeconds': 30},
      ]);

      expect(merged.map((a) => a['packageName']), ['com.example.game']);
    });
  });
}
