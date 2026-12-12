/// Một dòng trong thẻ "Ứng dụng hôm nay" trên màn chính của trẻ.
class TodayAppRow {
  final String name;
  final int minutes;

  /// Tỉ lệ so với app dùng nhiều nhất hôm nay (0–1), để vẽ thanh tiến độ.
  final double share;

  const TodayAppRow({required this.name, required this.minutes, required this.share});
}

const int kTodayAppsMaxRows = 4;

/// Chọn các app dùng nhiều nhất hôm nay từ kết quả `NativeService.getAppUsage()`
/// (mỗi phần tử có `packageName`, `appName`, `usageSeconds`).
/// Bỏ các gói trong [excludePackages] (chính KidFun, launcher…) và app dưới 1 phút.
List<TodayAppRow> buildTodayAppRows(
  List<Map<String, dynamic>> usage, {
  Set<String> excludePackages = const {},
  int maxRows = kTodayAppsMaxRows,
}) {
  final picked = usage
      .where((u) => !excludePackages.contains(u['packageName']))
      .map((u) => (
            name: (u['appName'] as String?)?.trim().isNotEmpty == true
                ? (u['appName'] as String).trim()
                : (u['packageName'] as String? ?? '?'),
            minutes: ((u['usageSeconds'] as num?) ?? 0).toInt() ~/ 60,
          ))
      .where((a) => a.minutes >= 1)
      .toList()
    ..sort((a, b) => b.minutes.compareTo(a.minutes));

  final top = picked.take(maxRows).toList();
  if (top.isEmpty) return const [];
  final maxMinutes = top.first.minutes;
  return [
    for (final a in top)
      TodayAppRow(name: a.name, minutes: a.minutes, share: a.minutes / maxMinutes),
  ];
}

/// "45 phút" / "1 giờ 5 phút"
String formatTodayMinutes(int minutes) {
  if (minutes < 60) return '$minutes phút';
  final h = minutes ~/ 60;
  final m = minutes % 60;
  return m == 0 ? '$h giờ' : '$h giờ $m phút';
}
