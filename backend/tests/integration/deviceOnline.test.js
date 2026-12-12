const request = require('supertest');
const jwt = require('jsonwebtoken');

// Phụ huynh phải thấy máy trẻ ngoại tuyến khi máy đã im lâu (flowtest 18 C6):
// cột isOnline trên Vercel không bao giờ bị set lại false nên không dùng được.

const app = require('../../src/server');
const prisma = require('../../src/utils/prisma');

const STAMP = Date.now();
const MINUTE = 60 * 1000;
let user;
let silent;
let alive;

const auth = () => ({
  Authorization: `Bearer ${jwt.sign({ userId: user.id, email: user.email }, process.env.JWT_SECRET)}`,
});

const createDevice = (tag, lastSeen) =>
  prisma.device.create({
    data: { userId: user.id, deviceName: tag, deviceCode: `online_${tag}_${STAMP}`, isOnline: true, lastSeen },
  });

describe('trạng thái online của thiết bị', () => {
  beforeAll(async () => {
    user = await prisma.user.create({ data: { email: `online_${STAMP}@kidfun.test`, fullName: 'Owner' } });
    silent = await createDevice('silent', new Date(Date.now() - 10 * MINUTE));
    alive = await createDevice('alive', new Date(Date.now() - 30 * 1000));
  });

  afterAll(async () => {
    await prisma.user.deleteMany({ where: { id: user.id } });
  });

  it('danh sách: máy im 10 phút là ngoại tuyến, máy vừa liên lạc là online', async () => {
    const res = await request(app).get('/api/devices').set(auth());

    expect(res.status).toBe(200);
    const byId = Object.fromEntries(res.body.data.map((d) => [d.id, d.isOnline]));
    expect(byId[silent.id]).toBe(false);
    expect(byId[alive.id]).toBe(true);
  });

  it('chi tiết và trạng thái cũng tính theo lastSeen', async () => {
    const detail = await request(app).get(`/api/devices/${silent.id}`).set(auth());
    const status = await request(app).get(`/api/devices/${silent.id}/status`).set(auth());

    expect(detail.body.data.isOnline).toBe(false);
    expect(status.body.data.isOnline).toBe(false);
  });
});
