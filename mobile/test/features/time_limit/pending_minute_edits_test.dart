import 'package:flutter_test/flutter_test.dart';
import 'package:mobile/features/time_limit/screens/time_limit_screen.dart';
import 'package:mobile/shared/models/time_limit_model.dart';

void main() {
  final limits = [
    TimeLimitModel(dayOfWeek: 0, limitMinutes: 120),
    TimeLimitModel(dayOfWeek: 6, limitMinutes: 180),
    TimeLimitModel(dayOfWeek: 3, limitMinutes: 60, isActive: false),
  ];

  test('picks up a number typed without pressing the keyboard tick', () {
    final edits = pendingMinuteEdits(limits, {0: '120', 6: '60', 3: '60'});

    expect(edits, {6: 60});
  });

  test('clamps to 0–720 and ignores blank or non-numeric text', () {
    final edits = pendingMinuteEdits(limits, {0: '999', 6: 'abc'});

    expect(edits, {0: 720});
    expect(pendingMinuteEdits(limits, {0: ' ', 6: ''}), isEmpty);
  });

  test('ignores days that are switched off', () {
    expect(pendingMinuteEdits(limits, {3: '30'}), isEmpty);
  });
}
