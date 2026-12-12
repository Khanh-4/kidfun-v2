// Nhãn tiếng Việt cho màn Lịch sử hoạt động (flowtest 18 J4).
// Dựng từ dữ liệu gốc nên áp dụng được cả cho các dòng đã lưu trước đây.

const EXTENSION_STATUS_LABELS = {
  PENDING: 'Đang chờ duyệt',
  APPROVED: 'Đã đồng ý',
  REJECTED: 'Đã từ chối',
};

// Khớp nhãn ở màn YouTube của app phụ huynh
const AI_CATEGORY_LABELS = {
  SAFE: 'An toàn',
  BULLY: 'Bắt nạt',
  SEXUAL: 'Tình dục',
  DRUG: 'Ma túy',
  VIOLENCE: 'Bạo lực',
  SELF_HARM: 'Tự hại',
  DISTURBING: 'Đáng sợ',
};

const SOFT_WARNING = /^SOFT_(\d+)$/;
const REMAINING_IN_MESSAGE = /Còn\s+(\d+)\s+phút/i;
const WARNING_PREFIX = /^\s*Cảnh báo:\s*/i;

const extensionStatusLabel = (status) => EXTENSION_STATUS_LABELS[status] || status;

const aiCategoryLabel = (category) => AI_CATEGORY_LABELS[category] || category;

// Số phút lấy từ message (lúc app ghi) trước, vì mốc có thể lệch số phút thật
// khi nhiều mốc cùng vượt một lúc.
const warningTitle = ({ warningType, message }) => {
  if (warningType === 'TIME_UP') return 'Hết giờ dùng máy';

  const soft = SOFT_WARNING.exec(warningType || '');
  if (soft) {
    const fromMessage = REMAINING_IN_MESSAGE.exec(message || '');
    const minutes = fromMessage ? fromMessage[1] : soft[1];
    return `Sắp hết giờ: còn ${minutes} phút`;
  }

  return (message || warningType || '').replace(WARNING_PREFIX, '');
};

module.exports = { extensionStatusLabel, aiCategoryLabel, warningTitle };
