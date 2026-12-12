// Sự kiện rời/vào vùng an toàn phải đúng dù mỗi request rơi vào một instance
// serverless khác nhau (flowtest 18, 12/12: lần rời đầu tiên mất, một lần vào
// sinh 3 ENTER vì trạng thái trong/ngoài chỉ nằm trong bộ nhớ từng instance).
jest.mock('../../src/services/fcmService', () => ({ sendGeofencePushNotification: jest.fn() }));

const prisma = require('../../src/utils/prisma');

const STAMP = Date.now();
const CENTER = { lat: 10.7767, lng: 106.7031 };
const INSIDE = { lat: 10.7768, lng: 106.7032 }; // ~15 m
const OUTSIDE = { lat: 10.7725, lng: 106.6981 }; // ~700 m

let owner;
let profile;
let device;
let fence;

// Mỗi lần gọi = một instance mới: nạp lại module nên mọi biến trong bộ nhớ trống.
async function postFromFreshInstance(point) {
  const log = await prisma.locationLog.create({
    data: { profileId: profile.id, deviceId: device.id, latitude: point.lat, longitude: point.lng },
  });
  let service;
  jest.isolateModules(() => { service = require('../../src/services/geofenceService'); });
  await service.checkGeofenceEvents(profile.id, point.lat, point.lng, null, log);
}

const eventTypes = async () =>
  (await prisma.geofenceEvent.findMany({ where: { geofenceId: fence.id }, orderBy: { id: 'asc' } }))
    .map((e) => e.type);

describe('checkGeofenceEvents trên nhiều instance', () => {
  beforeAll(async () => {
    owner = await prisma.user.create({ data: { email: `geo_${STAMP}@kidfun.test`, fullName: 'Owner' } });
    profile = await prisma.profile.create({ data: { userId: owner.id, profileName: 'Bé Geo' } });
    device = await prisma.device.create({
      data: { userId: owner.id, profileId: profile.id, deviceName: 'phone', deviceCode: `geo_${STAMP}` },
    });
  });

  beforeEach(async () => {
    await prisma.locationLog.deleteMany({ where: { profileId: profile.id } });
    await prisma.geofence.deleteMany({ where: { profileId: profile.id } });
    fence = await prisma.geofence.create({
      data: { profileId: profile.id, name: 'Vùng test', latitude: CENTER.lat, longitude: CENTER.lng, radius: 100 },
    });
  });

  afterAll(async () => {
    await prisma.user.deleteMany({ where: { id: owner.id } });
  });

  it('ghi đúng một EXIT rồi một ENTER khi ra rồi vào', async () => {
    await postFromFreshInstance(INSIDE);
    await postFromFreshInstance(INSIDE);
    await postFromFreshInstance(OUTSIDE);
    await postFromFreshInstance(OUTSIDE);
    await postFromFreshInstance(INSIDE);
    await postFromFreshInstance(INSIDE);

    expect(await eventTypes()).toEqual(['EXIT', 'ENTER']);
  });

  it('điểm đầu tiên sau khi tạo vùng không sinh sự kiện', async () => {
    await postFromFreshInstance(OUTSIDE);

    expect(await eventTypes()).toEqual([]);
  });
});
