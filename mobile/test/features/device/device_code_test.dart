import 'package:flutter_test/flutter_test.dart';
import 'package:mobile/features/device/data/device_repository.dart';

void main() {
  group('pickAndroidDeviceCode', () {
    const buildId = 'CE2A.260420.051.A2';

    test('uses ANDROID_ID so two phones on the same firmware get different codes', () {
      final a = pickAndroidDeviceCode('1a2b3c4d5e6f7a8b', buildId);
      final b = pickAndroidDeviceCode('ffeeddccbbaa9988', buildId);

      expect(a, 'aid_1a2b3c4d5e6f7a8b');
      expect(b, 'aid_ffeeddccbbaa9988');
      expect(a, isNot(b));
    });

    test('falls back to build id plus a random suffix when ANDROID_ID is missing', () {
      final code = pickAndroidDeviceCode(null, buildId, randomSuffix: () => 'x1');

      expect(code, '${buildId}_x1');
    });

    test('treats empty and the known-broken ANDROID_ID as missing', () {
      expect(pickAndroidDeviceCode('  ', buildId, randomSuffix: () => 'x'), '${buildId}_x');
      expect(pickAndroidDeviceCode('9774d56d682e549c', buildId, randomSuffix: () => 'x'), '${buildId}_x');
    });
  });
}
