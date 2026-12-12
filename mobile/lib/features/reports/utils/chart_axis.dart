/// Trục dọc (phút) của biểu đồ thời gian màn hình.
///
/// fl_chart luôn vẽ nhãn ở đỉnh trục; nếu đỉnh không phải bội số của bước thì
/// nhãn đỉnh đè nhãn ngay dưới ("192m" đè "180m", flowtest 18 J). Vì vậy đỉnh
/// được làm tròn lên bội số của một bước "đẹp", và chọn bước để có ≤ 4 vạch.
class MinutesAxis {
  final double maxY;
  final double interval;
  const MinutesAxis(this.maxY, this.interval);
}

const _niceStepsMinutes = [15, 30, 60, 120, 180, 240, 360, 480, 720];
const _maxTicks = 4;
const _headroom = 1.1; // chừa khoảng trống trên cột cao nhất
const _emptyAxisMinutes = 60.0;

MinutesAxis minutesAxis(double maxMinutes) {
  final target = maxMinutes > 0 ? maxMinutes * _headroom : _emptyAxisMinutes;
  final step = _niceStepsMinutes
      .firstWhere((s) => s * _maxTicks >= target, orElse: () => _niceStepsMinutes.last)
      .toDouble();
  var maxY = (target / step).ceil() * step;
  if (maxY <= maxMinutes) maxY += step;
  return MinutesAxis(maxY, step);
}

/// Nhãn trục: "30m", "1h", "1h30".
String formatAxisMinutes(double minutes) {
  final m = minutes.round();
  if (m <= 0) return '';
  if (m < 60) return '${m}m';
  final rest = m % 60;
  return rest == 0 ? '${m ~/ 60}h' : '${m ~/ 60}h$rest';
}
