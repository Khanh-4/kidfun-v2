const prisma = require('../utils/prisma');
const { haversineDistance } = require('../utils/geoUtils');

// Trạng thái "trong/ngoài vùng" lấy từ điểm vị trí TRƯỚC ĐÓ của cùng máy trong DB,
// không giữ trong bộ nhớ: trên Vercel mỗi instance có bộ nhớ riêng nên Map cũ làm
// mất lần rời đầu tiên và nhân ba lần vào (flowtest 18, 12/12).
const isInsideFence = (fence, lat, lng) =>
  haversineDistance(lat, lng, fence.latitude, fence.longitude) <= fence.radius;

/**
 * Kiểm tra ENTER/EXIT cho tất cả geofences active của profile.
 * Gọi mỗi khi nhận GPS mới từ child, SAU khi đã lưu `currentLog` (LocationLog).
 */
exports.checkGeofenceEvents = async (profileId, lat, lng, _io, currentLog) => {
  const socketService = require('./socketService');
  const io = socketService.io;
  try {
    const geofences = await prisma.geofence.findMany({
      where: { profileId, isActive: true },
    });
    if (geofences.length === 0 || !currentLog) return;

    const previous = await prisma.locationLog.findFirst({
      where: { profileId, deviceId: currentLog.deviceId, id: { lt: currentLog.id } },
      orderBy: { id: 'desc' },
    });
    if (!previous) return;

    for (const fence of geofences) {
      // Điểm trước có từ trước khi tạo vùng → chưa có mốc, không báo
      if (previous.createdAt < fence.createdAt) continue;

      const isInside = isInsideFence(fence, lat, lng);
      const wasInside = isInsideFence(fence, previous.latitude, previous.longitude);
      if (wasInside === isInside) continue;

      // Trạng thái thay đổi → tạo GeofenceEvent
      const eventType = isInside ? 'ENTER' : 'EXIT';

      const event = await prisma.geofenceEvent.create({
        data: {
          geofenceId: fence.id,
          profileId,
          type: eventType,
          latitude: lat,
          longitude: lng,
        },
      });

      // Lấy thông tin profile để emit Socket.IO
      const profile = await prisma.profile.findUnique({
        where: { id: profileId },
      });

      if (io && profile) {
        io.to(`family_${profile.userId}`).emit('geofenceEvent', {
          eventId: event.id,
          type: eventType,
          geofenceName: fence.name,
          profileName: profile.profileName,
          latitude: lat,
          longitude: lng,
          timestamp: event.createdAt,
        });
      }

      // Push notification (Task 7)
      const { sendGeofencePushNotification } = require('./fcmService');
      await sendGeofencePushNotification(profile, fence, eventType);
    }
  } catch (err) {
    console.error('❌ [checkGeofenceEvents] Error:', err.message);
  }
};
