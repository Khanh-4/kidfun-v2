package com.kidfun.mobile.helpers

import android.app.usage.UsageStatsManager
import android.content.Context
import android.content.Intent
import android.provider.Settings
import com.kidfun.mobile.usage.HourlyBucketer
import com.kidfun.mobile.usage.UsageEventReader
import java.util.Calendar

class UsageStatsHelper(private val context: Context) {

    fun hasPermission(): Boolean {
        val usm = context.getSystemService(Context.USAGE_STATS_SERVICE) as UsageStatsManager
        val cal = Calendar.getInstance()
        cal.add(Calendar.DAY_OF_YEAR, -1)
        val stats = usm.queryUsageStats(
            UsageStatsManager.INTERVAL_DAILY,
            cal.timeInMillis,
            System.currentTimeMillis()
        )
        return stats != null && stats.isNotEmpty()
    }

    fun requestPermission() {
        val intent = Intent(Settings.ACTION_USAGE_ACCESS_SETTINGS)
        intent.flags = Intent.FLAG_ACTIVITY_NEW_TASK
        context.startActivity(intent)
    }

    fun getInstalledApps(): List<Map<String, Any>> {
        val pm = context.packageManager
        return pm.getInstalledApplications(0)
            .filter { (it.flags and android.content.pm.ApplicationInfo.FLAG_SYSTEM) == 0 }
            .mapNotNull { info ->
                try {
                    val appName = pm.getApplicationLabel(info).toString()
                    mapOf(
                        "packageName" to info.packageName,
                        "appName" to appName,
                        "usageSeconds" to 0
                    )
                } catch (e: Exception) {
                    null
                }
            }
    }

    /**
     * Thời gian dùng từng app từ 00:00 hôm nay (giờ máy) tới bây giờ, theo sự kiện mở/đóng app.
     * Không dùng queryUsageStats(INTERVAL_DAILY): sau nửa đêm bucket ngày hôm trước còn trùng
     * khoảng truy vấn nên Top apps chép nguyên số của ngày cũ (flowtest 18, 13/12).
     */
    fun getTodayUsage(): List<Map<String, Any>> {
        val cal = Calendar.getInstance()
        cal.set(Calendar.HOUR_OF_DAY, 0)
        cal.set(Calendar.MINUTE, 0)
        cal.set(Calendar.SECOND, 0)
        cal.set(Calendar.MILLISECOND, 0)
        val startOfDay = cal.timeInMillis
        val now = System.currentTimeMillis()

        // Đọc lùi thêm để biết app nào đang mở lúc nửa đêm; phần trước 00:00 bị cắt bỏ.
        val events = UsageEventReader.read(context, startOfDay - LOOKBACK_MS, now)
        val totals = HourlyBucketer.totalsByPackage(
            events, startOfDay, now, UsageEventReader.launcherPackages(context)
        )

        val pm = context.packageManager
        return totals
            .filter { it.value > MIN_USAGE_SECONDS }
            .entries
            .sortedByDescending { it.value }
            .map { (packageName, seconds) ->
                val appName = try {
                    pm.getApplicationLabel(pm.getApplicationInfo(packageName, 0)).toString()
                } catch (e: Exception) {
                    packageName
                }
                mapOf(
                    "packageName" to packageName,
                    "appName" to appName,
                    "usageSeconds" to seconds
                )
            }
    }

    companion object {
        private const val LOOKBACK_MS = 3 * 60 * 60 * 1000L
        private const val MIN_USAGE_SECONDS = 60 // > 1 phút, như trước
    }
}
