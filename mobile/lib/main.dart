import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:firebase_core/firebase_core.dart';
import 'package:firebase_messaging/firebase_messaging.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'core/services/policy_service.dart';
import 'package:go_router/go_router.dart';
import 'dart:convert';
import 'package:mapbox_maps_flutter/mapbox_maps_flutter.dart';
import 'package:flutter_dotenv/flutter_dotenv.dart';
import 'core/network/realtime_service.dart';
import 'core/storage/secure_storage.dart';
import 'core/services/app_lifecycle_service.dart';
import 'core/services/native_service.dart';
import 'core/services/location_request_handler.dart';
import 'core/services/policy_push_bridge.dart';
import 'core/services/notification_service.dart';
import 'app.dart';

@pragma('vm:entry-point')
Future<void> _syncPolicyFromPush() async {
  try {
    final prefs = await SharedPreferences.getInstance();
    final deviceCode = prefs.getString('device_code');
    if (deviceCode == null) return; // máy phụ huynh — bỏ qua
    await PolicyService.instance.syncAll(deviceCode);
    print('[FCM] 🌐 Policy synced after policy_update');
  } catch (e) {
    print('[FCM] ❌ policy_update sync failed: $e');
  }
}

/// Áp push chặn app / lọc web — CHỈ chạy trong isolate chính (nơi có kênh
/// native `com.kidfun.native`). Dùng chung cho push lúc app đang mở và push
/// isolate nền chuyển sang qua [PolicyPushBridge].
Future<void> _applyPolicyPush(Map<String, dynamic> data, {required String via}) async {
  final type = data['type'];

  if (type == 'policy_update') {
    await _syncPolicyFromPush();
    return;
  }

  // Phụ huynh vừa duyệt/từ chối xin thêm giờ → màn hình trẻ refetch kết quả,
  // hiện pop-up và gỡ khoá nếu được duyệt (xem _checkExtensionResponse).
  if (type == 'extension_response') {
    print('[FCM] ⏳ extension_response ($via): ${data['status']} req #${data['requestId']}');
    RealtimeService.instance.emitTimeExtensionResponseSignal();
    return;
  }

  if (type == 'blocked_apps_update') {
    final packageNamesJson = data['packageNames'];
    if (packageNamesJson == null) return;
    try {
      final List<dynamic> packages = jsonDecode(packageNamesJson);
      final packageNames = packages.cast<String>();
      await NativeService.setBlockedApps(packageNames);
      await NativeService.checkAndBlockCurrentApp();
      print('[FCM] 🚫 Updated blocked apps ($via): ${packageNames.length} packages');
    } catch (e) {
      print('[FCM] ❌ Failed to update blocked apps ($via): $e');
    }
  }
}

// BẮT BUỘC đứng ngay trên hàm này: isolate nền của FCM tìm hàm qua callback
// handle — thiếu annotation thì mọi push khi app chạy nền đều văng
// "No top-level getter '_firebaseMessagingBackgroundHandler' declared"
// (lỗi test 05/11: danh sách app/web bị chặn không bao giờ tới máy trẻ).
@pragma('vm:entry-point')
Future<void> _firebaseMessagingBackgroundHandler(RemoteMessage message) async {
  await Firebase.initializeApp();
  print('[FCM] Received background message: ${message.messageId}');

  final type = message.data['type'];

  // Phụ huynh bấm "Yêu cầu cập nhật vị trí ngay" khi app máy trẻ đang chạy nền/đã tắt.
  if (type == 'location_request') {
    await respondToLocationRequest();
    return;
  }

  // Chặn app / lọc web cần gọi native, mà kênh native chỉ có trên engine của
  // MainActivity → chuyển sang isolate chính (lỗi test 10/11: gọi thẳng ở đây
  // văng MissingPluginException).
  if (PolicyPushBridge.nativeTypes.contains(type)) {
    final data = message.data.map((k, v) => MapEntry(k, '$v'));
    final delivered = await PolicyPushBridge.forwardToMainIsolate(data);
    print(delivered
        ? '[FCM] ↪️ $type forwarded to main isolate'
        : '[FCM] ⚠️ $type: main isolate not running — will apply on next app open / 5-min sync');
    return;
  }

  // TC-21 / TC-09/10 NOTE: SOS_ALERT and GEOFENCE_EVENT notifications are intentionally
  // NOT handled here. The FCM backend sends messages with a `notification` field, so
  // Android/iOS auto-displays exactly 1 notification when the app is in background.
  // Adding a local notification here would create a duplicate (2 notifications for 1 event).
  // Foreground cases are handled in the FirebaseMessaging.onMessage listener in main().
}

void safelyNavigate(String location, Object? extra) {
  void tryPush(int attempts) {
    final ctx = navigatorKey.currentContext;
    if (ctx != null) {
      try {
        final currentPath = GoRouter.of(ctx).routerDelegate.currentConfiguration.uri.path;
        // Do not push yet if we are still on the splash loader
        if (currentPath == '/splash') {
          print('[FCM] ⏳ Still on splash, waiting...');
        } else {
          ctx.push(location, extra: extra);
          return;
        }
      } catch (e) {
        print('[FCM] ⚠️ Navigation failed, retrying... $e');
      }
    }
    
    if (attempts > 0) {
      Future.delayed(const Duration(milliseconds: 300), () => tryPush(attempts - 1));
    } else {
      print('[FCM] ❌ Cannot navigate, context not available or timeout after retries');
    }
  }
  tryPush(25); // Try for up to 7.5 seconds
}

/// Đồ án chuyên ngành (T7.4): đường dẫn tới màn cảnh báo hành vi, đánh dấu cảnh báo vừa nhận.
String behaviorAlertsLocation(int profileId, {int? alertId, String? profileName}) {
  final query = <String, String>{
    if (alertId != null) 'alertId': '$alertId',
    if (profileName != null && profileName.isNotEmpty) 'name': profileName,
  };
  return Uri(path: '/profiles/$profileId/behavior-alerts', queryParameters: query.isEmpty ? null : query).toString();
}

/// Tên trẻ lấy từ tiêu đề "Cảnh báo sử dụng của <tên>" (fcmService.sendBehaviorAlertPush).
String? _childNameFromTitle(String? title) {
  const marker = 'của ';
  final i = title?.lastIndexOf(marker) ?? -1;
  return i < 0 ? null : title!.substring(i + marker.length).trim();
}

/// Bấm thông báo FCM `BEHAVIOR_ALERT` (app chạy nền / đã tắt) → mở danh sách cảnh báo của trẻ đó.
void navigateToBehaviorAlertFromFCM(RemoteMessage message) {
  if (message.data['type'] != 'BEHAVIOR_ALERT') return;
  final profileId = int.tryParse(message.data['profileId'] ?? '');
  if (profileId == null) return;
  safelyNavigate(
    behaviorAlertsLocation(profileId,
        alertId: int.tryParse(message.data['alertId'] ?? ''),
        profileName: _childNameFromTitle(message.notification?.title)),
    null,
  );
}

/// TC-13 B5 + TC-21 B4: Navigate to /sos-alert screen from an FCM RemoteMessage.
/// Used by onMessageOpenedApp (background) and getInitialMessage (killed) handlers.
void navigateToSOSFromFCM(RemoteMessage message) {
  final type = message.data['type'];
  if (type != 'SOS_ALERT') return;

  final lat = double.tryParse(message.data['latitude'] ?? '') ?? 0.0;
  final lng = double.tryParse(message.data['longitude'] ?? '') ?? 0.0;
  // TC-14: Use timestamp from FCM payload if present, otherwise approximate with now()
  final sosTime = message.data['timestamp'] ?? message.sentTime?.toIso8601String() ?? DateTime.now().toIso8601String();

  print('[FCM] 🆘 Navigating to SOS alert screen. lat=$lat, lng=$lng, time=$sosTime');

  safelyNavigate('/sos-alert', {
    'profileName': message.data['profileName'] ?? 'Bé',
    'latitude': lat,
    'longitude': lng,
    'audioUrl': message.data['audioUrl'],
    'phone': null,
    'sosTime': sosTime, // TC-14: show timestamp on SOS alert screen
    // Không có sosId thì SOSAlertScreen ẩn nút Đã nhận/Đã xử lý.
    'sosId': int.tryParse(message.data['sosId'] ?? ''),
    'status': 'ACTIVE',
  });
}

/// Parent mở app từ thông báo "xin thêm giờ" (app đang chạy nền hoặc đã bị
/// kill). Khác SOS, luồng này không cần điều hướng: chỉ cần báo cho
/// TimeExtensionListener refetch để pop-up duyệt/từ chối hiện lên.
void signalTimeExtensionFromFCM(RemoteMessage message) {
  if (message.data['type'] != 'time_extension') return;
  print('[FCM] ⏳ Time extension notification opened — refetching pending requests');
  RealtimeService.instance.emitTimeExtensionRequestSignal();
}

void main() async {
  WidgetsFlutterBinding.ensureInitialized();
  
  // Load environment variables for Mapbox token
  await dotenv.load(fileName: ".env");
  
  // Mapbox access token
  MapboxOptions.setAccessToken(dotenv.env['MAPBOX_PUBLIC_TOKEN'] ?? '');
  
  // Initialize Lifecycle observer
  AppLifecycleService.instance.init();

   //=== Firebase Setup ===
   //Uncomment khi đã có google-services.json trong mobile/android/app/
  
   await Firebase.initializeApp();
   FirebaseMessaging.onBackgroundMessage(_firebaseMessagingBackgroundHandler);
   // Nhận push chặn app / lọc web mà isolate nền chuyển sang (xem PolicyPushBridge).
   PolicyPushBridge.registerMainIsolate((data) => _applyPolicyPush(data, via: 'background'));
   await FirebaseMessaging.instance.requestPermission(
     alert: true,
     badge: true,
     sound: true,
   );
   final fcmToken = await FirebaseMessaging.instance.getToken();
   if (fcmToken != null) {
     // Lưu tạm vào storage — sẽ được gửi lên server sau khi auth thành công
     await SecureStorage.saveFcmToken(fcmToken);
     print('[FCM] Device token: $fcmToken');
   }

   // Tự động cập nhật khi Firebase xoay vòng token (tránh stale tokens trên server)
   FirebaseMessaging.instance.onTokenRefresh.listen((newToken) async {
     await SecureStorage.saveFcmToken(newToken);
     print('[FCM] Token refreshed, saved to storage: $newToken');
   });

   // === Init local notifications (foreground + data-only background) ===
   // Passed onNotificationTap directly to init() to handle cold-start taps
   await NotificationService.instance.init(
     onNotificationTap: (payload) {
       if (payload == null) return;
       
       // Payload dạng 'SOS_ALERT:<sosId>' (bản cũ chỉ có 'SOS_ALERT').
       if (payload.startsWith('SOS_ALERT')) {
         final sosId = int.tryParse(payload.split(':').last);
         // Navigate to SOS alert with minimal data — full data loaded via REST
         safelyNavigate('/sos-alert', {
           'profileName': 'Bé',
           'latitude': 0.0,
           'longitude': 0.0,
           'audioUrl': null,
           'phone': null,
           'sosTime': DateTime.now().toIso8601String(),
           'sosId': sosId,
           'status': 'ACTIVE',
         });
       }

       // Payload dạng 'BEHAVIOR_ALERT:<profileId>:<alertId>' (thông báo cục bộ lúc app đang mở).
       if (payload.startsWith('BEHAVIOR_ALERT:')) {
         final parts = payload.split(':');
         final profileId = parts.length > 1 ? int.tryParse(parts[1]) : null;
         if (profileId != null) {
           safelyNavigate(
             behaviorAlertsLocation(profileId, alertId: parts.length > 2 ? int.tryParse(parts[2]) : null),
             null,
           );
         }
       }

       if (payload == 'TIME_EXTENSION') {
          safelyNavigate('/home', null);
          // Bấm vào thông báo → refetch ngay để pop-up hiện lên sau khi về
          // /home, không phải chờ kênh Realtime hay lần resume kế tiếp.
          RealtimeService.instance.emitTimeExtensionRequestSignal();
       }
     }
   );

   // === Handle foreground notifications ===
   FirebaseMessaging.onMessage.listen((RemoteMessage message) {
     print('[FCM] Received foreground message: ${message.notification?.title}');
     
     final type = message.data['type'];

     if (type == 'location_request') {
       respondToLocationRequest();
     }

     if (PolicyPushBridge.nativeTypes.contains(type)) {
       _applyPolicyPush(message.data, via: 'foreground');
     }

     // TC-21: SOS foreground — Android suppresses FCM notification when app is open,
     // so we must manually show a local notification to alert the parent.
     if (type == 'SOS_ALERT') {
       final profileName = message.data['profileName'] ?? message.notification?.title ?? 'Bé';
       NotificationService.instance.showSOSNotification(
         profileName: profileName,
         payload: 'SOS_ALERT:${message.data['sosId'] ?? ''}',
       );
       // Bật pop-up ngay, không chờ kênh Realtime (hay rớt).
       RealtimeService.instance.emitSosAlertSignal();
     }

     // Đồ án chuyên ngành (T7.4): cảnh báo hành vi lúc app đang mở — tự hiện thông báo cục bộ.
     if (type == 'BEHAVIOR_ALERT') {
       final alertId = int.tryParse(message.data['alertId'] ?? '') ?? 0;
       NotificationService.instance.showBehaviorAlertNotification(
         alertId: alertId,
         title: message.notification?.title ?? 'Cảnh báo sử dụng',
         body: message.notification?.body ?? 'Bé vừa dùng máy khác thường. Nhấn để xem lý do.',
         payload: 'BEHAVIOR_ALERT:${message.data['profileId'] ?? ''}:$alertId',
       );
     }

     // TC-09/10: Geofence foreground notification
     if (type == 'GEOFENCE_EVENT') {
       final profileName = message.data['profileName'] ?? 'Bé';
       final geofenceName = message.data['geofenceName'] ?? 'Khu vực';
       final isEnter = message.data['eventType'] == 'ENTER';
       NotificationService.instance.showGeofenceNotification(
         profileName: profileName,
         geofenceName: geofenceName,
         isEnter: isEnter,
         payload: 'GEOFENCE_EVENT',
       );
     }

      // Time Extension foreground
      if (type == 'time_extension') {
        final title = message.notification?.title ?? 'Xin thêm thời gian';
        final body = message.notification?.body ?? 'Trẻ vừa gửi yêu cầu xin thêm thời gian sử dụng';
        NotificationService.instance.showTimeExtensionNotification(
          title: title,
          body: body,
          payload: 'TIME_EXTENSION',
        );
        // Ngoài notification, bắn signal để TimeExtensionListener refetch
        // /api/extension-requests/pending và hiện pop-up NGAY khi Parent đang
        // mở app. Trước đây chỉ kênh Supabase Realtime làm việc này, nên khi
        // kênh đó không đẩy được event (RLS chặn / mất kết nối) Parent chỉ thấy
        // thông báo đẩy mà không bao giờ thấy pop-up.
        RealtimeService.instance.emitTimeExtensionRequestSignal();
      }
   });

   // === TC-13 B5 + TC-21 B4: Handle notification tap when app is in background ===
   FirebaseMessaging.onMessageOpenedApp.listen((RemoteMessage message) {
     print('[FCM] 🔔 Opened from background notification: ${message.data}');
     navigateToSOSFromFCM(message);
     navigateToBehaviorAlertFromFCM(message);
     signalTimeExtensionFromFCM(message);
   });

   // === Handle notification tap when app was killed (cold start) ===
   final initialMessage = await FirebaseMessaging.instance.getInitialMessage();
   if (initialMessage != null) {
     print('[FCM] 🔔 Cold start via notification: ${initialMessage.data}');
     navigateToSOSFromFCM(initialMessage);
     navigateToBehaviorAlertFromFCM(initialMessage);
     // Cố ý KHÔNG gọi signalTimeExtensionFromFCM ở đây: đoạn này chạy TRƯỚC
     // runApp() nên chưa có listener nào đăng ký, signal sẽ rơi vào hư không.
     // Trường hợp cold-start đã được TimeExtensionListener.initState() lo bằng
     // lời gọi _checkPendingRequests() ngay khi widget được dựng.
   }

  runApp(
    const ProviderScope(
      child: MyApp(),
    ),
  );
}
