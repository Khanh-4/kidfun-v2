const prisma = require('./prisma');

// Thời gian dùng máy tính theo phiên (UsageLog: màn hình bật → tắt). Đồng hồ
// "Đã dùng" của máy trẻ và ô "Thời gian màn hình" của báo cáo cùng dùng nguồn này
// để hai con số khớp nhau (flowtest 18 J1). Tổng thời gian từng app (AppUsageLog)
// không dùng được: Android tính cả lúc màn khoá KidFun còn hiện khi máy ngủ.

// Heartbeat 60s; im lặng quá 3 phút coi như máy đã tắt/app chết.
const STALE_DEVICE_MS = 3 * 60 * 1000;

// Mốc kết thúc cho log còn mở, theo từng máy: máy im lặng quá STALE_DEVICE_MS
// thì cắt ở lastSeen của nó, còn lại đếm tới `now`.
const openLogEnds = async (usageLogs, now) => {
  const deviceIds = [...new Set(usageLogs.filter((l) => l.durationSeconds === null).map((l) => l.deviceId))];
  if (deviceIds.length === 0) return new Map();
  const devices = await prisma.device.findMany({
    where: { id: { in: deviceIds } },
    select: { id: true, lastSeen: true },
  });
  return new Map(devices.map((d) => {
    const lastSeen = d.lastSeen ? new Date(d.lastSeen) : null;
    return [d.id, lastSeen && now - lastSeen > STALE_DEVICE_MS ? lastSeen : now];
  }));
};

// Log còn mở đếm tới mốc của máy tạo log (không có thì `fallbackEnd`), không quá `rangeEnd`.
const sumUsageSeconds = (usageLogs, openLogEndByDevice, rangeEnd, fallbackEnd = rangeEnd) =>
  usageLogs.reduce((sum, log) => {
    if (log.durationSeconds !== null) return sum + log.durationSeconds;
    const openLogEnd = openLogEndByDevice.get(log.deviceId) ?? fallbackEnd;
    const effectiveEnd = openLogEnd < rangeEnd ? openLogEnd : rangeEnd;
    return sum + Math.max(0, Math.floor((effectiveEnd - new Date(log.startTime)) / 1000));
  }, 0);

// Tổng giây dùng máy của hồ sơ trong [start, end), phiên tính theo giờ bắt đầu.
const profileUsageSeconds = async (profileId, start, end, now = new Date()) => {
  const usageLogs = await prisma.usageLog.findMany({
    where: { profileId, startTime: { gte: start, lt: end } },
  });
  const ends = await openLogEnds(usageLogs, now);
  return sumUsageSeconds(usageLogs, ends, end < now ? end : now, now);
};

module.exports = { STALE_DEVICE_MS, openLogEnds, sumUsageSeconds, profileUsageSeconds };
