const {
  extensionStatusLabel,
  aiCategoryLabel,
  warningTitle,
} = require('../../src/utils/activityLabels');

describe('activityLabels', () => {
  test('trạng thái xin thêm giờ ghi tiếng Việt', () => {
    expect(extensionStatusLabel('PENDING')).toBe('Đang chờ duyệt');
    expect(extensionStatusLabel('APPROVED')).toBe('Đã đồng ý');
    expect(extensionStatusLabel('REJECTED')).toBe('Đã từ chối');
    expect(extensionStatusLabel('ODD')).toBe('ODD');
  });

  test('loại cảnh báo AI ghi tiếng Việt', () => {
    expect(aiCategoryLabel('VIOLENCE')).toBe('Bạo lực');
    expect(aiCategoryLabel('SELF_HARM')).toBe('Tự hại');
    expect(aiCategoryLabel('NEW_ONE')).toBe('NEW_ONE');
  });

  test('cảnh báo sắp hết giờ lấy số phút thật trong message, không lặp "Cảnh báo:"', () => {
    // Dòng cũ: mốc 30 phút nhưng ghi lúc còn 15 phút (flowtest 18 J4)
    const title = warningTitle({ warningType: 'SOFT_30', message: 'Cảnh báo: SOFT_30 - Còn 15 phút' });
    expect(title).toBe('Sắp hết giờ: còn 15 phút');
  });

  test('không có số phút trong message thì lấy theo mốc', () => {
    expect(warningTitle({ warningType: 'SOFT_5', message: '' })).toBe('Sắp hết giờ: còn 5 phút');
  });

  test('hết giờ', () => {
    expect(warningTitle({ warningType: 'TIME_UP', message: 'Cảnh báo: TIME_UP - Còn 0 phút' })).toBe('Hết giờ dùng máy');
  });

  test('loại lạ thì giữ message, bỏ tiền tố "Cảnh báo:" trùng', () => {
    expect(warningTitle({ warningType: 'OTHER', message: 'Cảnh báo: abc' })).toBe('abc');
  });
});
