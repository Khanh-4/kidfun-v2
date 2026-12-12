import 'package:dio/dio.dart';
import '../../../core/network/dio_client.dart';

class ChildRepository {
  final _dio = DioClient.instance;

  Future<TodayLimitModel> getTodayLimit(String deviceCode) async {
    final response = await _dio.get('/api/child/today-limit', queryParameters: {
      'deviceCode': deviceCode,
    });
    final data = response.data['data'];
    print('📊 [DEBUG] getTodayLimit raw data: $data');
    return TodayLimitModel.fromJson(data);
  }

  /// Đăng ký FCM token của máy trẻ gắn với deviceId trên server. Không có
  /// bước này, lệnh FCM theo deviceId (yêu cầu vị trí, cập nhật app bị chặn)
  /// không tới được máy trẻ và phụ huynh nhận 409 NO_FCM_TOKEN.
  Future<void> registerFcmToken(String deviceCode, String token) async {
    await _dio.post(
      '/api/child/fcm-token',
      data: {'token': token},
      options: Options(headers: {'X-Device-Code': deviceCode}),
    );
  }

  Future<int> startSession(String deviceCode) async {
    final response = await _dio.post(
      '/api/child/session/start',
      data: {},
      options: Options(headers: {'X-Device-Code': deviceCode}),
    );
    return response.data['data']['session']['id'] as int;
  }

  Future<HeartbeatResult> heartbeat({
    required int sessionId,
    required String deviceCode,
  }) async {
    final response = await _dio.post(
      '/api/child/session/heartbeat',
      data: {'sessionId': sessionId},
      options: Options(headers: {'X-Device-Code': deviceCode}),
    );
    return HeartbeatResult.fromJson(response.data['data']);
  }

  Future<void> endSession(int sessionId, String deviceCode) async {
    await _dio.post(
      '/api/child/session/end',
      data: {'sessionId': sessionId},
      options: Options(headers: {'X-Device-Code': deviceCode}),
    );
  }

  Future<void> logWarning({
    required String deviceCode,
    required String type,
    int remainingMinutes = 0,
  }) async {
    // ChildController uses header X-Device-Code and body warningType, message, remainingMinutes
    await _dio.post('/api/child/warnings',
      data: {
        'warningType': type,
        'remainingMinutes': remainingMinutes,
        'message': 'Cảnh báo: $type - Còn $remainingMinutes phút'
      },
      options: Options(headers: {'X-Device-Code': deviceCode}),
    );
  }

  /// POST /api/child/app-usage — gửi batch app usage data lên server
  Future<void> syncAppUsage(String deviceCode, List<Map<String, dynamic>> usageData) async {
    await _dio.post(
      '/api/child/app-usage',
      data: {'deviceCode': deviceCode, 'usageData': usageData},
    );
  }

  /// GET /api/child/blocked-apps — lấy danh sách app bị chặn cho child
  Future<List<BlockedAppModel>> getBlockedApps(String deviceCode) async {
    final response = await _dio.get(
      '/api/child/blocked-apps',
      queryParameters: {'deviceCode': deviceCode},
    );
    final List<dynamic> list = response.data['data']['blockedApps'] as List<dynamic>;
    return list.map((e) => BlockedAppModel.fromJson(e as Map<String, dynamic>)).toList();
  }

  /// POST /api/child/session/pause — Tạm dừng tracking khi màn hình tắt
  Future<int> pauseSession(String deviceCode) async {
    final response = await _dio.post(
      '/api/child/session/pause',
      data: {},
      options: Options(headers: {'X-Device-Code': deviceCode}),
    );
    return response.data['data']['remainingSeconds'] as int? ?? 0;
  }

  /// POST /api/child/session/resume — Tiếp tục tracking khi màn hình bật
  Future<int> resumeSession(String deviceCode) async {
    final response = await _dio.post(
      '/api/child/session/resume',
      data: {},
      options: Options(headers: {'X-Device-Code': deviceCode}),
    );
    return response.data['data']['remainingSeconds'] as int? ?? 0;
  }

  /// POST /api/child/extension-request — Child xin thêm giờ (REST, thay cho
  /// socket.emit('requestTimeExtension') cũ — Socket.IO không hoạt động ổn định
  /// trên backend serverless Vercel nên request không bao giờ tới nơi).
  Future<void> createExtensionRequest({
    required String deviceCode,
    required int requestMinutes,
    required String reason,
  }) async {
    await _dio.post(
      '/api/child/extension-request',
      data: {'requestMinutes': requestMinutes, 'reason': reason},
      options: Options(headers: {'X-Device-Code': deviceCode}),
    );
  }

  /// GET /api/child/extension-requests/latest-response — refetch sau khi nhận
  /// Realtime signal (TimeExtensionRequest UPDATE), thay cho field đọc trực
  /// tiếp từ socket payload cũ (notify-then-refetch, xem RealtimeService).
  Future<ExtensionResponseModel?> getLatestExtensionResponse(String deviceCode) async {
    final response = await _dio.get(
      '/api/child/extension-requests/latest-response',
      options: Options(headers: {'X-Device-Code': deviceCode}),
    );
    final data = response.data['data']['request'];
    if (data == null) return null;
    return ExtensionResponseModel.fromJson(data as Map<String, dynamic>);
  }

  /// POST /api/child/sos — Gởi tín hiệu SOS
  /// [audioPath] là nullable — nếu null (ví dụ khi không có quyền micro), gửi SOS mà không kèm file âm thanh
  Future<void> sendSOS({
    required String deviceCode,
    required double lat,
    required double lng,
    String? audioPath,
  }) async {
    final Map<String, dynamic> fields = {
      'latitude': lat,
      'longitude': lng,
    };
    if (audioPath != null) {
      fields['audio'] = await MultipartFile.fromFile(audioPath, filename: 'sos_audio.m4a');
    }
    final formData = FormData.fromMap(fields);

    await _dio.post(
      '/api/child/sos',
      data: formData,
      options: Options(headers: {'X-Device-Code': deviceCode}),
    );
  }
}


class BlockedAppModel {
  final String packageName;
  final String? appName;

  BlockedAppModel({required this.packageName, this.appName});

  factory BlockedAppModel.fromJson(Map<String, dynamic> json) {
    return BlockedAppModel(
      packageName: json['packageName'] as String,
      appName: json['appName'] as String?,
    );
  }
}

class TodayLimitModel {
  final int limitMinutes;
  final int remainingMinutes;
  final int remainingSeconds;
  final bool isLimitEnabled;

  TodayLimitModel({required this.limitMinutes, required this.remainingMinutes, required this.remainingSeconds, this.isLimitEnabled = true});

  factory TodayLimitModel.fromJson(Map<String, dynamic> json) {
    bool enabled = true;
    if (json.containsKey('isLimitEnabled') && json['isLimitEnabled'] != null) {
      enabled = json['isLimitEnabled'] as bool;
    } else if (json['baseLimit'] == 0 || json['baseLimit'] == null) {
      enabled = false;
    }

    return TodayLimitModel(
      limitMinutes: json['limitMinutes'] as int? ?? 0,
      remainingMinutes: json['remainingMinutes'] as int? ?? 0,
      remainingSeconds: json['remainingSeconds'] as int? ?? (json['remainingMinutes'] as int? ?? 0) * 60,
      isLimitEnabled: enabled,
    );
  }
}

class ExtensionResponseModel {
  final int id;
  final String status; // APPROVED | REJECTED
  final int responseMinutes;

  ExtensionResponseModel({required this.id, required this.status, required this.responseMinutes});

  factory ExtensionResponseModel.fromJson(Map<String, dynamic> json) {
    return ExtensionResponseModel(
      id: json['id'] as int,
      status: json['status'] as String,
      responseMinutes: json['responseMinutes'] as int? ?? 0,
    );
  }
}

class HeartbeatResult {
  final int remainingMinutes;
  final int remainingSeconds;
  final bool isBlocked;

  /// Tổng hạn mức hôm nay theo hồ sơ hiện tại của thiết bị (null với server cũ).
  final int? limitMinutes;

  HeartbeatResult({
    required this.remainingMinutes,
    required this.remainingSeconds,
    required this.isBlocked,
    this.limitMinutes,
  });

  factory HeartbeatResult.fromJson(Map<String, dynamic> json) {
    return HeartbeatResult(
      remainingMinutes: json['remainingMinutes'] as int? ?? 0,
      remainingSeconds: json['remainingSeconds'] as int? ?? (json['remainingMinutes'] as int? ?? 0) * 60,
      isBlocked: json['isBlocked'] as bool? ?? false,
      limitMinutes: json['limitMinutes'] as int?,
    );
  }
}
