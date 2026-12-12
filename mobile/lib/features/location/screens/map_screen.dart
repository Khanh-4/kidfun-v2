import 'dart:async';
import 'dart:math' as math;
import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';
import 'package:mapbox_maps_flutter/mapbox_maps_flutter.dart' as mapbox;
import '../../../core/network/realtime_service.dart';
import '../../../core/network/dio_client.dart';
import '../data/location_repository.dart';

class MapScreen extends StatefulWidget {
  final int profileId;
  final String profileName;
  
  const MapScreen({super.key, required this.profileId, required this.profileName});

  @override
  State<MapScreen> createState() => _MapScreenState();
}

class _MapScreenState extends State<MapScreen> {
  mapbox.MapboxMap? _mapboxMap;
  mapbox.CircleAnnotationManager? _circleManager;
  mapbox.PolygonAnnotationManager? _polygonManager;
  mapbox.CircleAnnotation? _childMarker;
  double? _lastLat;
  double? _lastLng;
  final _locationRepo = LocationRepository(DioClient.instance);

  List<dynamic> _geofences = [];
  bool _isAddingMode = false;
  double _newRadius = 500.0;
  mapbox.CircleAnnotation? _tempCenterMarker;
  mapbox.PolygonAnnotation? _tempGeofencePolygon;
  double? _tempLat;
  double? _tempLng;
  
  final _nameController = TextEditingController();
  bool _isRequestingLocation = false;
  // Tải lại dự phòng sau khi yêu cầu vị trí, phòng khi tín hiệu Realtime
  // LocationLog INSERT bị lỡ (máy trẻ cần vài giây để bắt GPS rồi gửi lên).
  final List<Timer> _locationRefreshTimers = [];
  static const _locationRefreshDelays = [Duration(seconds: 8), Duration(seconds: 20)];

  @override
  void initState() {
    super.initState();
    _listenLocationUpdates();
    _fetchCurrentLocation();
    _fetchGeofences();
  }

  Future<void> _fetchGeofences() async {
    try {
      final data = await _locationRepo.getGeofences(widget.profileId);
      setState(() => _geofences = data);
      _drawGeofences();
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(const SnackBar(
          content: Text("Lỗi tải vùng an toàn, vui lòng thử lại."),
          backgroundColor: Colors.red,
        ));
      }
    }
  }

  Future<void> _fetchCurrentLocation() async {
    try {
      final location = await _locationRepo.getCurrentLocation(widget.profileId);
      if (location != null && location['latitude'] != null) {
        _updateChildMarker(location['latitude'] as double, location['longitude'] as double);
      }
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(const SnackBar(
          content: Text("Lỗi tải vị trí hiện tại, vui lòng thử lại."),
          backgroundColor: Colors.red,
        ));
      }
    }
  }

  // Thay event Socket.IO 'requestLocation' (không chạy trên Vercel): server đẩy
  // FCM data-only tới máy trẻ, máy trẻ gửi GPS lên → Realtime báo về đây.
  Future<void> _requestLocationNow() async {
    setState(() => _isRequestingLocation = true);
    try {
      await _locationRepo.requestLocation(widget.profileId);
      if (!mounted) return;
      ScaffoldMessenger.of(context).showSnackBar(const SnackBar(
        content: Text("Đã gửi yêu cầu, đang chờ máy của bé gửi vị trí..."),
        duration: Duration(seconds: 3),
      ));
      for (final t in _locationRefreshTimers) {
        t.cancel();
      }
      _locationRefreshTimers
        ..clear()
        ..addAll(_locationRefreshDelays.map((d) => Timer(d, () {
              if (mounted) _fetchCurrentLocation();
            })));
    } catch (e) {
      if (!mounted) return;
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(
        content: Text(e.toString().replaceFirst('Exception: ', '')),
        backgroundColor: Colors.red,
      ));
    } finally {
      if (mounted) setState(() => _isRequestingLocation = false);
    }
  }

  void _listenLocationUpdates() {
    // Realtime cutover: LocationLog INSERT signal (notify-then-refetch, không
    // mang profileId/lat/lng trong payload) — luôn refetch vị trí mới nhất
    // qua REST, đã tự lọc theo widget.profileId ở phía server.
    RealtimeService.instance.addLocationUpdatedListener(_onRealtimeLocationUpdated);
    // geofenceEvent dialog is now handled globally in TimeExtensionListener (TC-09-10).
  }

  void _onRealtimeLocationUpdated(Map<String, dynamic> data) {
    _fetchCurrentLocation();
  }

  Future<void> _updateChildMarker(double lat, double lng) async {
    _lastLat = lat;
    _lastLng = lng;
    
    if (_mapboxMap == null || _circleManager == null) return;

    final point = mapbox.Point(coordinates: mapbox.Position(lng, lat));
    
    if (_childMarker == null) {
      try {
        _childMarker = await _circleManager!.create(
          mapbox.CircleAnnotationOptions(
            geometry: point,
            circleRadius: 8.0,
            circleColor: Colors.blue.value,
            circleStrokeWidth: 2.0,
            circleStrokeColor: Colors.white.value,
          ),
        );
      } catch (e) {
        print('Error creating marker: $e');
      }
    } else {
      _childMarker!.geometry = point;
      await _circleManager!.update(_childMarker!);
    }

    // Center map
    _mapboxMap!.setCamera(mapbox.CameraOptions(
      center: point,
      zoom: 15.0,
    ));
  }

  List<mapbox.Position> _createCirclePolygon(double lat, double lng, double radiusInMeters) {
    const int points = 64;
    final List<mapbox.Position> coordinates = [];
    const earthRadius = 6378137.0;

    final latRad = lat * math.pi / 180.0;
    final lngRad = lng * math.pi / 180.0;
    final d = radiusInMeters / earthRadius;

    for (int i = 0; i <= points; i++) {
        final bearing = i * 2 * math.pi / points;
        final pointLatRad = math.asin(
            math.sin(latRad) * math.cos(d) + math.cos(latRad) * math.sin(d) * math.cos(bearing));
        final pointLngRad = lngRad +
            math.atan2(math.sin(bearing) * math.sin(d) * math.cos(latRad),
                math.cos(d) - math.sin(latRad) * math.sin(pointLatRad));
        
        coordinates.add(mapbox.Position(pointLngRad * 180.0 / math.pi, pointLatRad * 180.0 / math.pi));
    }
    return coordinates;
  }

  // Các lần vẽ nối đuôi nhau: deleteAll/create chạy song song làm sót hoặc mất vòng.
  Future<void> _drawQueue = Future.value();

  Future<void> _drawGeofences() {
    _drawQueue = _drawQueue.then((_) => _redrawGeofences()).catchError((e) {
      print('Lỗi vẽ vùng an toàn: $e');
    });
    return _drawQueue;
  }

  Future<void> _redrawGeofences() async {
    if (_polygonManager == null) return;
    await _polygonManager!.deleteAll();
    _tempGeofencePolygon = null;

    for (final gf in _geofences) {
      final lat = gf['latitude'] as double;
      final lng = gf['longitude'] as double;
      final rad = gf['radius'] is int ? (gf['radius'] as int).toDouble() : gf['radius'] as double;

      final coords = _createCirclePolygon(lat, lng, rad);
      await _polygonManager!.create(mapbox.PolygonAnnotationOptions(
        geometry: mapbox.Polygon(coordinates: [coords]),
        fillColor: Colors.blue.withOpacity(0.3).value,
        fillOutlineColor: Colors.blue.value,
      ));
    }

    if (_isAddingMode && _tempLat != null && _tempLng != null) {
      await _drawTempGeofence();
    }
    await _nudgeCamera();
  }

  // Mapbox đổi annotation nhưng không vẽ lại khung hình cho tới khi camera di
  // chuyển — vùng vừa thêm không hiện, vùng vừa xoá vẫn còn (flowtest 18 G5/G8).
  // triggerRepaint() không đủ (đo trên emulator 12/12); nhích zoom một chút
  // (không thấy bằng mắt) thì vẽ lại chắc chắn.
  static const _repaintZoomNudge = 0.0001;
  static const _repaintDelay = Duration(milliseconds: 400);
  bool _nudgeUp = true;

  Future<void> _nudgeCamera() async {
    // Mapbox áp dữ liệu nguồn ở luồng nền: nhích ngay thì khung hình vẽ lại trước
    // khi dữ liệu mới tới. Chờ một nhịp ngắn rồi mới nhích.
    await Future.delayed(_repaintDelay);
    final map = _mapboxMap;
    if (map == null || !mounted) return;
    final camera = await map.getCameraState();
    _nudgeUp = !_nudgeUp; // đổi chiều mỗi lần để zoom không trôi dần
    await map.setCamera(mapbox.CameraOptions(
      zoom: camera.zoom + (_nudgeUp ? _repaintZoomNudge : -_repaintZoomNudge),
    ));
  }

  Future<void> _drawTempGeofence() async {
    if (_polygonManager == null || _circleManager == null || _tempLat == null || _tempLng == null) return;

    if (_tempCenterMarker != null) {
      try { await _circleManager!.delete(_tempCenterMarker!); } catch (_) {}
      _tempCenterMarker = null;
    }
    if (_tempGeofencePolygon != null) {
      try { await _polygonManager!.delete(_tempGeofencePolygon!); } catch (_) {}
      _tempGeofencePolygon = null;
    }

    final point = mapbox.Point(coordinates: mapbox.Position(_tempLng!, _tempLat!));
    _tempCenterMarker = await _circleManager!.create(mapbox.CircleAnnotationOptions(
      geometry: point,
      circleRadius: 6.0,
      circleColor: Colors.red.value,
      circleStrokeWidth: 2.0,
      circleStrokeColor: Colors.white.value,
    ));

    final coords = _createCirclePolygon(_tempLat!, _tempLng!, _newRadius);
    _tempGeofencePolygon = await _polygonManager!.create(mapbox.PolygonAnnotationOptions(
      geometry: mapbox.Polygon(coordinates: [coords]),
      fillColor: Colors.green.withOpacity(0.4).value,
      fillOutlineColor: Colors.green.value,
    ));
  }

  void _onMapTap(mapbox.MapContentGestureContext context) async {
    final pos = context.point.coordinates;
    if (!_isAddingMode) {
      final gf = _findGeofenceAt(pos.lat.toDouble(), pos.lng.toDouble());
      if (gf != null) _showGeofenceOptionsDialog(gf);
      return;
    }
    setState(() {
      _tempLat = pos.lat.toDouble();
      _tempLng = pos.lng.toDouble();
    });
    await _drawTempGeofence();
  }

  void _showSaveGeofenceDialog() {
    if (_tempLat == null || _tempLng == null) return;

    showDialog(
      context: context,
      builder: (ctx) {
        String? nameError;
        return StatefulBuilder(
          builder: (context, setStateDialog) => AlertDialog(
            title: Text("Lưu Vùng an toàn",
                style: GoogleFonts.nunito(fontWeight: FontWeight.bold)),
            content: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                TextField(
                  controller: _nameController,
                  decoration: InputDecoration(
                    labelText: 'Tên vùng (VD: Trường học, Nhà)',
                    border: const OutlineInputBorder(),
                    errorText: nameError,
                  ),
                ),
              ],
            ),
            actionsPadding: const EdgeInsets.fromLTRB(16, 0, 16, 16),
            actions: [
              Row(
                children: [
                  Expanded(
                    child: OutlinedButton(
                      style: OutlinedButton.styleFrom(
                        minimumSize: const Size(double.infinity, 50),
                        shape: RoundedRectangleBorder(
                            borderRadius: BorderRadius.circular(12)),
                      ),
                      onPressed: () => Navigator.pop(ctx),
                      child: const Text("Hủy"),
                    ),
                  ),
                  const SizedBox(width: 12),
                  Expanded(
                    child: ElevatedButton(
                      style: ElevatedButton.styleFrom(
                        minimumSize: const Size(double.infinity, 50),
                        shape: RoundedRectangleBorder(
                            borderRadius: BorderRadius.circular(12)),
                      ),
                      onPressed: () async {
                        if (_nameController.text.trim().isEmpty) {
                          setStateDialog(() => nameError = "Bắt buộc thêm tên vùng an toàn");
                          return;
                        }
                        Navigator.pop(ctx);

                        try {
                          await _locationRepo.createGeofence(
                            profileId: widget.profileId,
                            name: _nameController.text.trim(),
                            latitude: _tempLat!,
                            longitude: _tempLng!,
                            radius: _newRadius,
                          );
                          _nameController.clear();

                          if (_tempCenterMarker != null) {
                            await _circleManager!.delete(_tempCenterMarker!);
                            _tempCenterMarker = null;
                          }
                          if (_tempGeofencePolygon != null) {
                            await _polygonManager!.delete(_tempGeofencePolygon!);
                            _tempGeofencePolygon = null;
                          }

                          setState(() {
                            _isAddingMode = false;
                            _tempLat = null;
                            _tempLng = null;
                          });

                          _fetchGeofences();
                        } catch (e) {
                          print("Lỗi lưu vùng an toàn: $e");
                          if (mounted) {
                            ScaffoldMessenger.of(context).showSnackBar(
                              const SnackBar(
                                content: Text("Lưu vùng an toàn thất bại. Vui lòng thử lại."),
                                backgroundColor: Colors.red,
                              ),
                            );
                          }
                        }
                      },
                      child: const Text("Lưu"),
                    ),
                  ),
                ],
              ),
            ],
          ),
        );
      },
    );
  }

  // Tự tính vùng nào chứa điểm chạm thay vì dựa vào polygon click listener của
  // Mapbox — listener đó không bắn trên máy test (báo cáo test Task 3, Lỗi B).
  // Vùng chồng nhau thì chọn vùng nhỏ nhất (thường là vùng phụ huynh nhắm tới).
  Map<String, dynamic>? _findGeofenceAt(double lat, double lng) {
    Map<String, dynamic>? hit;
    double? hitRadius;
    for (final gf in _geofences) {
      final gLat = (gf['latitude'] as num).toDouble();
      final gLng = (gf['longitude'] as num).toDouble();
      final radius = (gf['radius'] as num).toDouble();
      if (_distanceMeters(lat, lng, gLat, gLng) > radius) continue;
      if (hitRadius == null || radius < hitRadius) {
        hit = Map<String, dynamic>.from(gf as Map);
        hitRadius = radius;
      }
    }
    return hit;
  }

  double _distanceMeters(double lat1, double lng1, double lat2, double lng2) {
    const earthRadius = 6371000.0;
    final dLat = (lat2 - lat1) * math.pi / 180.0;
    final dLng = (lng2 - lng1) * math.pi / 180.0;
    final a = math.sin(dLat / 2) * math.sin(dLat / 2) +
        math.cos(lat1 * math.pi / 180.0) *
            math.cos(lat2 * math.pi / 180.0) *
            math.sin(dLng / 2) *
            math.sin(dLng / 2);
    return earthRadius * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a));
  }

  void _showGeofenceOptionsDialog(Map<String, dynamic> gf) {
    showDialog(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(gf['name']?.toString() ?? 'Vùng an toàn',
            style: GoogleFonts.nunito(fontWeight: FontWeight.bold)),
        content: Text('Bán kính: ${(gf['radius'] as num).toInt()} mét\n'
            'Bạn muốn sửa hay xoá vùng an toàn này?'),
        actionsPadding: const EdgeInsets.fromLTRB(16, 0, 16, 16),
        actions: [
          Row(
            children: [
              Expanded(
                child: OutlinedButton.icon(
                  style: OutlinedButton.styleFrom(
                    foregroundColor: Colors.red,
                    minimumSize: const Size(double.infinity, 50),
                    shape: RoundedRectangleBorder(
                        borderRadius: BorderRadius.circular(12)),
                  ),
                  onPressed: () {
                    Navigator.pop(ctx);
                    _showDeleteGeofenceDialog(gf);
                  },
                  icon: const Icon(Icons.delete_outline),
                  label: const Text("Xoá"),
                ),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: ElevatedButton.icon(
                  style: ElevatedButton.styleFrom(
                    minimumSize: const Size(double.infinity, 50),
                    shape: RoundedRectangleBorder(
                        borderRadius: BorderRadius.circular(12)),
                  ),
                  onPressed: () {
                    Navigator.pop(ctx);
                    _showEditGeofenceDialog(gf);
                  },
                  icon: const Icon(Icons.edit_outlined),
                  label: const Text("Sửa"),
                ),
              ),
            ],
          ),
        ],
      ),
    );
  }

  void _showEditGeofenceDialog(Map<String, dynamic> gf) {
    final geofenceId = gf['id'] as int;
    final nameController = TextEditingController(text: gf['name']?.toString() ?? '');
    // Cùng khoảng với slider lúc tạo vùng (100–2000m).
    double radius = (gf['radius'] as num).toDouble().clamp(100.0, 2000.0);
    String? nameError;

    showDialog(
      context: context,
      builder: (ctx) => StatefulBuilder(
        builder: (context, setStateDialog) => AlertDialog(
          title: Text("Sửa Vùng an toàn",
              style: GoogleFonts.nunito(fontWeight: FontWeight.bold)),
          content: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              TextField(
                controller: nameController,
                decoration: InputDecoration(
                  labelText: 'Tên vùng',
                  border: const OutlineInputBorder(),
                  errorText: nameError,
                ),
              ),
              const SizedBox(height: 16),
              Text("Bán kính: ${radius.toInt()} mét",
                  style: GoogleFonts.nunito(fontWeight: FontWeight.bold)),
              Slider(
                value: radius,
                min: 100, max: 2000, divisions: 19,
                onChanged: (v) => setStateDialog(() => radius = v),
              ),
            ],
          ),
          actionsPadding: const EdgeInsets.fromLTRB(16, 0, 16, 16),
          actions: [
            Row(
              children: [
                Expanded(
                  child: OutlinedButton(
                    style: OutlinedButton.styleFrom(
                      minimumSize: const Size(double.infinity, 50),
                      shape: RoundedRectangleBorder(
                          borderRadius: BorderRadius.circular(12)),
                    ),
                    onPressed: () => Navigator.pop(ctx),
                    child: const Text("Hủy"),
                  ),
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: ElevatedButton(
                    style: ElevatedButton.styleFrom(
                      minimumSize: const Size(double.infinity, 50),
                      shape: RoundedRectangleBorder(
                          borderRadius: BorderRadius.circular(12)),
                    ),
                    onPressed: () async {
                      final name = nameController.text.trim();
                      if (name.isEmpty) {
                        setStateDialog(() => nameError = "Bắt buộc thêm tên vùng an toàn");
                        return;
                      }
                      Navigator.pop(ctx);
                      try {
                        await _locationRepo.updateGeofence(
                          geofenceId: geofenceId,
                          name: name,
                          radius: radius,
                        );
                        _fetchGeofences();
                      } catch (e) {
                        print('Lỗi sửa vùng an toàn: $e');
                        _showGeofenceError("Sửa vùng an toàn thất bại. Vui lòng thử lại.");
                      }
                    },
                    child: const Text("Lưu"),
                  ),
                ),
              ],
            ),
          ],
        ),
      ),
    ).whenComplete(nameController.dispose);
  }

  void _showGeofenceError(String message) {
    if (!mounted) return;
    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(content: Text(message), backgroundColor: Colors.red),
    );
  }

  void _showDeleteGeofenceDialog(Map<String, dynamic> gf) {
    final geofenceId = gf['id'] as int;

    showDialog(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text("Xóa Vùng an toàn?",
            style: GoogleFonts.nunito(fontWeight: FontWeight.bold)),
        content: Text('Bạn có chắc muốn xóa vùng "${gf['name']}" không?'),
        actionsPadding: const EdgeInsets.fromLTRB(16, 0, 16, 16),
        actions: [
          Row(
            children: [
              Expanded(
                child: OutlinedButton(
                  style: OutlinedButton.styleFrom(
                    minimumSize: const Size(double.infinity, 50),
                    shape: RoundedRectangleBorder(
                        borderRadius: BorderRadius.circular(12)),
                  ),
                  onPressed: () => Navigator.pop(ctx),
                  child: const Text("Hủy"),
                ),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: ElevatedButton(
                  style: ElevatedButton.styleFrom(
                    backgroundColor: Colors.red,
                    minimumSize: const Size(double.infinity, 50),
                    shape: RoundedRectangleBorder(
                        borderRadius: BorderRadius.circular(12)),
                  ),
                  onPressed: () async {
                    Navigator.pop(ctx);
                    try {
                      await _locationRepo.deleteGeofence(widget.profileId, geofenceId);
                      _fetchGeofences();
                    } catch (e) {
                      print('Lỗi xóa vùng an toàn: $e');
                      _showGeofenceError("Xoá vùng an toàn thất bại. Vui lòng thử lại.");
                    }
                  },
                  child: const Text("Xóa", style: TextStyle(color: Colors.white)),
                ),
              ),
            ],
          ),
        ],
      ),
    );
  }

  @override
  void dispose() {
    RealtimeService.instance.removeLocationUpdatedListener(_onRealtimeLocationUpdated);
    for (final t in _locationRefreshTimers) {
      t.cancel();
    }
    _nameController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text('Vị trí ${widget.profileName}'),
        actions: [
           IconButton(
             icon: Icon(_isAddingMode ? Icons.close : Icons.add_location_alt),
             onPressed: () {
               setState(() => _isAddingMode = !_isAddingMode);
               if (!_isAddingMode) {
                 if (_tempCenterMarker != null) {
                   _circleManager?.delete(_tempCenterMarker!);
                   _tempCenterMarker = null;
                 }
                 if (_tempGeofencePolygon != null) {
                   _polygonManager?.delete(_tempGeofencePolygon!);
                   _tempGeofencePolygon = null;
                 }
                 setState(() {
                   _tempLat = null;
                   _tempLng = null;
                 });
               } else {
                 ScaffoldMessenger.of(context).showSnackBar(const SnackBar(
                   content: Text("Chạm lên bản đồ để chọn tâm vùng an toàn"),
                   duration: Duration(seconds: 2),
                 ));
               }
             },
             tooltip: 'Thêm Vùng an toàn',
           )
        ],
      ),
      body: Stack(
        children: [
          mapbox.MapWidget(
            key: const ValueKey("mapWidget"),
            textureView: true,
            styleUri: mapbox.MapboxStyles.MAPBOX_STREETS,
            cameraOptions: mapbox.CameraOptions(
              center: mapbox.Point(coordinates: mapbox.Position(106.660172, 10.762622)),
              zoom: 12.0,
            ),
            onTapListener: _onMapTap,
            onMapCreated: (mapbox.MapboxMap mapboxMap) async {
              _mapboxMap = mapboxMap;
              _circleManager = await mapboxMap.annotations.createCircleAnnotationManager();
              _polygonManager = await mapboxMap.annotations.createPolygonAnnotationManager();
              
              if (_lastLat != null && _lastLng != null) {
                 _updateChildMarker(_lastLat!, _lastLng!);
              }
              _drawGeofences();
            },
          ),

          if (_isAddingMode && _tempLat != null)
            Positioned(
              bottom: 20, left: 20, right: 20,
              child: Card(
                elevation: 8,
                child: Padding(
                  padding: const EdgeInsets.all(16.0),
                  child: Column(
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      Text("Bán kính: ${_newRadius.toInt()} mét",
                          style: GoogleFonts.nunito(fontWeight: FontWeight.bold)),
                      Slider(
                        value: _newRadius,
                        min: 100, max: 2000, divisions: 19,
                        onChanged: (v) {
                          setState(() => _newRadius = v);
                          _drawTempGeofence();
                        },
                      ),
                      SizedBox(
                        width: double.infinity,
                        child: ElevatedButton(
                          onPressed: _showSaveGeofenceDialog,
                          child: const Text('Tiếp tục'),
                        ),
                      ),
                    ],
                  ),
                ),
              ),
            ),
            
           if (!_isAddingMode)
             Positioned(
               bottom: 20, right: 20,
               child: FloatingActionButton(
                 tooltip: 'Yêu cầu cập nhật vị trí ngay',
                 onPressed: _isRequestingLocation ? null : _requestLocationNow,
                 child: _isRequestingLocation
                     ? const SizedBox(
                         width: 22,
                         height: 22,
                         child: CircularProgressIndicator(strokeWidth: 2.5))
                     : const Icon(Icons.my_location),
               ),
             ),
        ],
      ),
    );
  }
}
