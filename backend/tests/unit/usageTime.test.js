const { sumUsageSeconds } = require('../../src/utils/usageTime');

const t = (iso) => new Date(iso);

describe('sumUsageSeconds — thời gian dùng máy theo phiên (UsageLog)', () => {
  const rangeEnd = t('2026-12-12T17:00:00Z');

  test('cộng các phiên đã đóng', () => {
    const logs = [
      { deviceId: 1, startTime: t('2026-12-12T02:00:00Z'), durationSeconds: 600 },
      { deviceId: 1, startTime: t('2026-12-12T03:00:00Z'), durationSeconds: 300 },
    ];
    expect(sumUsageSeconds(logs, new Map(), rangeEnd)).toBe(900);
  });

  test('phiên còn mở đếm tới mốc kết thúc của máy đó', () => {
    const logs = [{ deviceId: 2, startTime: t('2026-12-12T10:00:00Z'), durationSeconds: null }];
    const ends = new Map([[2, t('2026-12-12T10:05:00Z')]]);
    expect(sumUsageSeconds(logs, ends, rangeEnd)).toBe(300);
  });

  test('phiên còn mở không vượt quá cuối khoảng thời gian', () => {
    const logs = [{ deviceId: 3, startTime: t('2026-12-12T16:50:00Z'), durationSeconds: null }];
    const ends = new Map([[3, t('2026-12-12T18:00:00Z')]]);
    expect(sumUsageSeconds(logs, ends, rangeEnd)).toBe(600);
  });

  test('không có mốc riêng thì dùng cuối khoảng', () => {
    const logs = [{ deviceId: 4, startTime: t('2026-12-12T16:59:00Z'), durationSeconds: null }];
    expect(sumUsageSeconds(logs, new Map(), rangeEnd)).toBe(60);
  });
});
