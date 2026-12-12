/// Package của chính app KidFun — không cho phụ huynh chặn hay đặt giới hạn
/// cho nó (chặn KidFun là tự tắt công cụ giám sát).
const kidfunPackage = 'com.kidfun.mobile';

/// Danh sách app để phụ huynh chọn: mỗi package một dòng.
///
/// `/all-apps` trả mỗi app MỘT DÒNG CHO TỪNG MÁY (để màn Chặn app nhóm theo
/// máy), nên hồ sơ có nhiều máy thấy KidFun, Play services... lặp lại
/// (flowtest 18 #D). Gộp theo packageName, cộng thời gian dùng, giữ thứ tự
/// dùng nhiều trước, bỏ KidFun.
List<Map<String, dynamic>> mergeAppsByPackage(Iterable<Map<String, dynamic>> apps) {
  final merged = <String, Map<String, dynamic>>{};
  for (final app in apps) {
    final pkg = app['packageName'] as String?;
    if (pkg == null || pkg == kidfunPackage) continue;
    final seconds = (app['usageSeconds'] as num?)?.toInt() ?? 0;
    final existing = merged[pkg];
    merged[pkg] = existing == null
        ? {...app, 'usageSeconds': seconds}
        : {...existing, 'usageSeconds': (existing['usageSeconds'] as int) + seconds};
  }
  return merged.values.toList()
    ..sort((a, b) => (b['usageSeconds'] as int).compareTo(a['usageSeconds'] as int));
}
