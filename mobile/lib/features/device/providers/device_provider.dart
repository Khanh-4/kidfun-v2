import 'dart:async';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:shared_preferences/shared_preferences.dart';
import '../data/device_repository.dart';
import '../data/device_exceptions.dart';
import '../../../shared/models/device_model.dart';
import '../../../core/network/realtime_service.dart';

final deviceProvider = StateNotifierProvider<DeviceNotifier, DeviceState>((ref) {
  return DeviceNotifier();
});

// States
sealed class DeviceState {}
class DeviceLoading extends DeviceState {}
class DeviceLoaded extends DeviceState {
  final List<DeviceModel> devices;
  DeviceLoaded(this.devices);
}
class DeviceError extends DeviceState {
  final String message;
  DeviceError(this.message);
}

class DeviceNotifier extends StateNotifier<DeviceState> {
  final _repo = DeviceRepository();

  // notify-then-refetch: payload không mang field cụ thể (deviceId/isOnline),
  // nên bất kỳ thay đổi nào trên Device table đều refetch toàn bộ danh sách.
  late final RealtimeCallback _onDeviceChangedRealtime;

  // Máy trẻ mất mạng thì bảng Device KHÔNG đổi gì (không ai ghi isOnline=false),
  // nên Realtime không báo; server tính "online" theo lastSeen ở mỗi lần đọc,
  // vì vậy phải tự đọc lại định kỳ thì máy im lặng mới chuyển "Ngoại tuyến".
  static const _statusRefreshInterval = Duration(seconds: 60);
  Timer? _statusRefreshTimer;

  DeviceNotifier() : super(DeviceLoading()) {
    _setupRealtimeListeners();
    fetchDevices();
    _statusRefreshTimer = Timer.periodic(_statusRefreshInterval, (_) => fetchDevices());
  }

  void _setupRealtimeListeners() {
    print('🔌 [DeviceProvider] Setting up Realtime (Supabase) listeners');

    _onDeviceChangedRealtime = (data) {
      print('📱 [DeviceProvider][Realtime] Device table changed: $data. Refreshing list...');
      fetchDevices();
    };

    RealtimeService.instance.addDeviceLinkedListener(_onDeviceChangedRealtime);
    RealtimeService.instance.addDeviceOnlineListener(_onDeviceChangedRealtime);
    RealtimeService.instance.addDeviceOfflineListener(_onDeviceChangedRealtime);
  }

  Future<void> fetchDevices() async {
    // GET /api/devices là endpoint của parent (router.use(authenticate) —
    // cần JWT phụ huynh). Ở vai trò child app chỉ có device_token nên request
    // này LUÔN trả 401. Đây là nguồn 401 lặp chính: _onDeviceChangedRealtime
    // bên dưới bắn mỗi khi bảng Device đổi (heartbeat online/offline liên
    // tục), cộng với lời gọi trong constructor và trong linkDevice(). Child
    // không dùng danh sách thiết bị của phụ huynh → no-op.
    final prefs = await SharedPreferences.getInstance();
    if (prefs.getString('user_role') == 'child') return;

    // Silent loading if we already have data
    final bool isSilent = state is DeviceLoaded;
    if (!isSilent) state = DeviceLoading();

    try {
      final devices = await _repo.getDevices();
      state = DeviceLoaded(devices);
    } catch (e) {
      if (!isSilent) state = DeviceError(e.toString());
    }
  }

  // --- Wrapper methods for UI ---

  Future<void> createDevice(String name, {int? profileId}) async {
    try {
      await _repo.createDevice(name, profileId: profileId);
      await fetchDevices();
    } catch (e) {
      throw Exception(e.toString());
    }
  }

  Future<void> assignProfile(int deviceId, int profileId) async {
    try {
      await _repo.assignProfile(deviceId, profileId);
      await fetchDevices();
    } catch (e) {
      throw Exception(e.toString());
    }
  }

  /// Dò xem máy trẻ có đang online không (dùng khi server trả 409
  /// DEVICE_OFFLINE). Không đụng tới state danh sách nên không gọi fetchDevices.
  Future<bool> waitForDeviceAlive(int id, DateTime? baseline,
          {Future<void>? cancel}) =>
      _repo.waitForDeviceAlive(id, baseline, cancel: cancel);

  Future<void> deleteDevice(int id, {bool force = false}) async {
    try {
      await _repo.deleteDevice(id, force: force);
      await fetchDevices();
    } on DeviceOfflineException {
      // Giữ nguyên kiểu để UI phân biệt được "máy trẻ offline" với lỗi thường
      // và hiện dialog xác nhận thay vì snackbar báo lỗi đỏ.
      rethrow;
    } catch (e) {
      throw Exception(e.toString());
    }
  }

  Future<void> linkDevice(String pairingCode) async {
    await _repo.linkDevice(pairingCode);
    await fetchDevices();
  }

  Future<({String code, DateTime expiresAt, int deviceId})> generatePairingCode(
      int profileId) {
    return _repo.generatePairingCode(profileId);
  }

  // Gọi khi phụ huynh rời màn hình liên kết mà chưa có thiết bị nào dùng mã.
  // Lỗi ở đây chỉ log: nơi gọi là dispose() của màn hình, không còn UI để báo,
  // và server vẫn dọn được bản nháp hết hạn ở lần tạo mã kế tiếp.
  Future<void> cancelPairing(int deviceId) async {
    try {
      final cancelled = await _repo.cancelPairing(deviceId);
      if (cancelled) await fetchDevices();
    } catch (e) {
      print('❌ [DeviceProvider] cancelPairing thất bại (device $deviceId): $e');
    }
  }

  Future<bool> checkDeviceLinked(int deviceId, int profileId) {
    return _repo.isPairingLinked(deviceId, profileId);
  }

  @override
  void dispose() {
    _statusRefreshTimer?.cancel();
    print('🔌 [DeviceProvider] Removing Realtime listeners');
    RealtimeService.instance.removeDeviceLinkedListener(_onDeviceChangedRealtime);
    RealtimeService.instance.removeDeviceOnlineListener(_onDeviceChangedRealtime);
    RealtimeService.instance.removeDeviceOfflineListener(_onDeviceChangedRealtime);
    super.dispose();
  }
}
