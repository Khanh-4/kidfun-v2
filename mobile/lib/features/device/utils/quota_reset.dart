/// Giờ bắt đầu ngày hạn mức — khớp server (`vnQuotaDayRange`, QUOTA_DAY_START_HOUR).
const int quotaDayStartHour = 6;

/// Mốc 06:00 kế tiếp sau [now]: trước 06:00 là sáng nay, từ 06:00 trở đi là sáng mai.
DateTime nextQuotaReset(DateTime now) {
  final today = DateTime(now.year, now.month, now.day, quotaDayStartHour);
  return now.isBefore(today)
      ? today
      : DateTime(now.year, now.month, now.day + 1, quotaDayStartHour);
}

/// Nhãn dưới đồng hồ màn khoá.
String quotaResetLabel(DateTime now) {
  final reset = nextQuotaReset(now);
  final isToday = reset.day == now.day && reset.month == now.month && reset.year == now.year;
  return '06:00 sáng ${isToday ? 'nay' : 'ngày mai'}';
}
