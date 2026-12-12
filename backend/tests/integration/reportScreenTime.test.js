// Ô "Thời gian màn hình" của báo cáo phải khớp đồng hồ "Đã dùng" của máy trẻ
// (flowtest 18 J1): tính theo phiên dùng máy (UsageLog) theo ngày giờ VN, không
// theo tổng thời gian từng app.

const prisma = require('../../src/utils/prisma');
const { generateDailyReport } = require('../../src/services/reportService');

const STAMP = Date.now();
let user;
let profile;
let device;

describe('báo cáo ngày — thời gian màn hình', () => {
  beforeAll(async () => {
    user = await prisma.user.create({ data: { email: `report_${STAMP}@kidfun.test`, fullName: 'Owner' } });
    profile = await prisma.profile.create({ data: { userId: user.id, profileName: 'Bé' } });
    device = await prisma.device.create({
      data: { userId: user.id, profileId: profile.id, deviceName: 'máy', deviceCode: `report_${STAMP}` },
    });
    const session = (iso, minutes) => ({
      profileId: profile.id, deviceId: device.id, appName: 'screen', activityType: 'SCREEN',
      startTime: new Date(iso), durationSeconds: minutes * 60,
    });
    await prisma.usageLog.createMany({
      data: [
        session('2026-11-02T18:00:00Z', 20), // 01:00 VN ngày 03/11 → tính
        session('2026-11-03T08:00:00Z', 30), // 15:00 VN ngày 03/11 → tính
        session('2026-11-03T17:30:00Z', 45), // 00:30 VN ngày 04/11 → không tính
      ],
    });
    // Tổng từng app cao hơn thời gian màn hình (KidFun được tính cả lúc máy ngủ)
    await prisma.appUsageLog.create({
      data: {
        profileId: profile.id, deviceId: device.id, packageName: 'com.kidfun.mobile', appName: 'KidFun',
        usageSeconds: 90 * 60, date: new Date('2026-11-03T00:00:00Z'),
      },
    });
  });

  afterAll(async () => {
    await prisma.usageLog.deleteMany({ where: { profileId: profile.id } });
    await prisma.user.deleteMany({ where: { id: user.id } });
  });

  it('cộng phiên dùng máy trong ngày VN, Top apps vẫn theo từng app', async () => {
    const report = await generateDailyReport(profile.id, new Date('2026-11-03'));

    expect(report.data.totalScreenMinutes).toBe(50);
    expect(report.data.screenTimeSource).toBe('sessions');
    expect(report.data.appUsageSeconds).toBe(90 * 60);
    expect(report.data.topApps[0]).toMatchObject({ packageName: 'com.kidfun.mobile', seconds: 90 * 60 });
  });
});
