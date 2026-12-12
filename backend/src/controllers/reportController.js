const prisma = require('../utils/prisma');
const { sendSuccess, sendError } = require('../middleware/responseHandler');
const { generateDailyReport, generateWeeklyReport, SCREEN_TIME_SOURCE } = require('../services/reportService');
const { vnDateKey, vnWeekMondayKey } = require('../utils/vnTime');

const WEEK_MS = 7 * 24 * 60 * 60 * 1000;

// Snapshot cũ tính "Thời gian màn hình" bằng tổng từng app — tính lại theo phiên.
const isOutdated = (report) => report?.data?.screenTimeSource !== SCREEN_TIME_SOURCE;

// GET /api/profiles/:id/reports/daily?date=YYYY-MM-DD
exports.getDailyReport = async (req, res) => {
  try {
    const profileId = parseInt(req.params.id);
    // "Hôm nay" theo giờ VN: lúc 00:00–06:59 VN server (UTC) vẫn ở hôm trước —
    // so theo UTC thì báo cáo hôm nay bị coi là ngày đã qua và trả bản lưu cũ mãi.
    const today = vnDateKey();
    const date = req.query.date ? new Date(req.query.date) : today;
    date.setUTCHours(0, 0, 0, 0);

    let report = await prisma.reportSnapshot.findUnique({
      where: {
        profileId_type_periodStart: { profileId, type: 'DAILY', periodStart: date },
      },
    });

    const isToday = date.getTime() === today.getTime();
    if (!report || isToday || isOutdated(report)) {
      report = await generateDailyReport(profileId, date);
    }

    return sendSuccess(res, { report });
  } catch (err) {
    return sendError(res, err.message, 500);
  }
};

// GET /api/profiles/:id/reports/weekly?weekStart=YYYY-MM-DD
exports.getWeeklyReport = async (req, res) => {
  try {
    const profileId = parseInt(req.params.id);
    const thisMonday = vnWeekMondayKey();
    const monday = req.query.weekStart ? new Date(req.query.weekStart) : thisMonday;
    monday.setUTCHours(0, 0, 0, 0);

    let report = await prisma.reportSnapshot.findUnique({
      where: {
        profileId_type_periodStart: { profileId, type: 'WEEKLY', periodStart: monday },
      },
    });

    const isThisWeek = monday.getTime() + WEEK_MS > thisMonday.getTime();
    if (!report || isThisWeek || isOutdated(report)) {
      report = await generateWeeklyReport(profileId, monday);
    }

    return sendSuccess(res, { report });
  } catch (err) {
    return sendError(res, err.message, 500);
  }
};
