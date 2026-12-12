const { vnDateKey, vnWeekMondayKey } = require('../../src/utils/vnTime');

// Báo cáo khoá periodStart bằng 00:00 UTC của NGÀY THEO GIỜ VN. Lúc 00:00–06:59
// VN server (UTC) vẫn ở ngày hôm trước — "hôm nay" phải theo giờ VN, nếu không
// báo cáo hôm nay bị coi là ngày đã qua và trả bản lưu cũ mãi (flowtest 18).

describe('vnDateKey', () => {
  test('01:30 VN ngày 13/12 (18:30 UTC ngày 12/12) là ngày 13/12', () => {
    expect(vnDateKey(new Date('2026-12-12T18:30:00Z')).toISOString()).toBe('2026-12-13T00:00:00.000Z');
  });

  test('23:59 VN vẫn là ngày đó', () => {
    expect(vnDateKey(new Date('2026-12-13T16:59:00Z')).toISOString()).toBe('2026-12-13T00:00:00.000Z');
  });
});

describe('vnWeekMondayKey', () => {
  test('03:00 VN thứ Hai 14/12 (20:00 UTC Chủ nhật) thuộc tuần bắt đầu 14/12', () => {
    expect(vnWeekMondayKey(new Date('2026-12-13T20:00:00Z')).toISOString()).toBe('2026-12-14T00:00:00.000Z');
  });

  test('Chủ nhật 13/12 VN thuộc tuần bắt đầu thứ Hai 07/12', () => {
    expect(vnWeekMondayKey(new Date('2026-12-13T10:00:00Z')).toISOString()).toBe('2026-12-07T00:00:00.000Z');
  });
});
