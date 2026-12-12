const request = require('supertest');
const jwt = require('jsonwebtoken');

// Flowtest 18 C7: phụ huynh gán máy trẻ sang hồ sơ khác.
// - API trả về thiết bị đã cập nhật (app phụ huynh đọc data.device; trước đây
//   chỉ có message nên app báo lỗi "type 'Null'" dù đã gán xong).
// - Heartbeat của phiên đang mở phải theo hồ sơ HIỆN TẠI của thiết bị, không
//   theo hồ sơ lúc mở phiên — trước đây máy trẻ chạy theo hạn mức cũ cho tới khi
//   phiên khởi động lại và thời gian dùng bị ghi cho hồ sơ cũ.

const app = require('../../src/server');
const prisma = require('../../src/utils/prisma');

const STAMP = Date.now();
const MINUTE = 60 * 1000;
let owner;
let oldProfile;
let newProfile;
let device;
let session;

const auth = () => ({
  Authorization: `Bearer ${jwt.sign({ userId: owner.id, email: owner.email }, process.env.JWT_SECRET)}`,
});

const limitsFor = (profileId, minutes) =>
  prisma.timeLimit.createMany({
    data: [0, 1, 2, 3, 4, 5, 6].map((dayOfWeek) => ({ profileId, dayOfWeek, dailyLimitMinutes: minutes })),
  });

const heartbeat = () =>
  request(app).post('/api/child/session/heartbeat').set('X-Device-Code', device.deviceCode).send({ sessionId: session.id });

describe('gán máy trẻ sang hồ sơ khác khi đang có phiên', () => {
  beforeAll(async () => {
    owner = await prisma.user.create({ data: { email: `reassign_${STAMP}@kidfun.test`, fullName: 'Owner' } });
    oldProfile = await prisma.profile.create({ data: { userId: owner.id, profileName: 'Hồ sơ cũ' } });
    newProfile = await prisma.profile.create({ data: { userId: owner.id, profileName: 'Hồ sơ mới' } });
    await limitsFor(oldProfile.id, 30);
    await limitsFor(newProfile.id, 300);
    device = await prisma.device.create({
      data: {
        userId: owner.id, profileId: oldProfile.id, deviceName: 'phone',
        deviceCode: `reassign_${STAMP}`, lastSeen: new Date(),
      },
    });
    const startTime = new Date(Date.now() - 2 * MINUTE);
    session = await prisma.session.create({
      data: { profileId: oldProfile.id, deviceId: device.id, startTime, status: 'ACTIVE' },
    });
    await prisma.usageLog.create({
      data: {
        profileId: oldProfile.id, deviceId: device.id, appName: 'KidFun Monitor',
        startTime, activityType: 'MONITORING',
      },
    });
  });

  afterAll(async () => {
    await prisma.usageLog.deleteMany({ where: { deviceId: device.id } });
    await prisma.session.deleteMany({ where: { deviceId: device.id } });
    await prisma.user.deleteMany({ where: { id: owner.id } }); // cascade
  });

  it('PUT /api/devices/:id trả về thiết bị với hồ sơ mới', async () => {
    const res = await request(app).put(`/api/devices/${device.id}`).set(auth()).send({ profileId: newProfile.id });

    expect(res.status).toBe(200);
    expect(res.body.data.device).toMatchObject({ id: device.id, profileId: newProfile.id });
  });

  it('heartbeat tính còn lại theo hạn mức của hồ sơ mới và chuyển phiên sang hồ sơ mới', async () => {
    const res = await heartbeat();

    expect(res.status).toBe(200);
    expect(res.body.data.remainingMinutes).toBeGreaterThan(250); // hạn mức mới 300, cũ 30
    expect(res.body.data.limitMinutes).toBe(300);
    const updated = await prisma.session.findUnique({ where: { id: session.id } });
    expect(updated.profileId).toBe(newProfile.id);
  });

  it('thời gian trước khi đổi ghi cho hồ sơ cũ, từ lúc đổi ghi cho hồ sơ mới', async () => {
    const logs = await prisma.usageLog.findMany({ where: { deviceId: device.id }, orderBy: { startTime: 'asc' } });

    expect(logs[0]).toMatchObject({ profileId: oldProfile.id });
    expect(logs[0].durationSeconds).toBeGreaterThanOrEqual(110);
    expect(logs[logs.length - 1]).toMatchObject({ profileId: newProfile.id, endTime: null });
  });

  it('kết thúc phiên đóng hết log mở của thiết bị', async () => {
    const res = await request(app)
      .post('/api/child/session/end')
      .set('X-Device-Code', device.deviceCode)
      .send({ sessionId: session.id });

    expect(res.status).toBe(200);
    const open = await prisma.usageLog.count({ where: { deviceId: device.id, endTime: null } });
    expect(open).toBe(0);
  });
});
