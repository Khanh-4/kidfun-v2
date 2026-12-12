package com.kidfun.mobile.usage

import android.app.usage.UsageEvents
import android.app.usage.UsageStatsManager
import android.content.Context
import android.content.Intent

/** Đọc sự kiện dùng app từ UsageStatsManager thành [UsageEventLite] (dùng chung cho thu thập theo giờ và Top apps). */
object UsageEventReader {
    // Mã sự kiện của UsageEvents.Event (ACTIVITY_RESUMED/PAUSED trùng mã MOVE_TO_FOREGROUND/BACKGROUND cũ)
    private const val EVENT_RESUMED = 1
    private const val EVENT_PAUSED = 2
    private const val EVENT_SCREEN_NON_INTERACTIVE = 16
    private const val EVENT_DEVICE_SHUTDOWN = 26

    fun read(ctx: Context, fromMs: Long, toMs: Long): List<UsageEventLite> {
        val usm = ctx.getSystemService(Context.USAGE_STATS_SERVICE) as UsageStatsManager
        val events = usm.queryEvents(fromMs, toMs) ?: return emptyList()
        val result = mutableListOf<UsageEventLite>()
        val event = UsageEvents.Event()
        while (events.hasNextEvent()) {
            events.getNextEvent(event)
            val type = when (event.eventType) {
                EVENT_RESUMED -> UsageEventLite.Type.RESUMED
                EVENT_PAUSED -> UsageEventLite.Type.PAUSED
                EVENT_SCREEN_NON_INTERACTIVE -> UsageEventLite.Type.SCREEN_OFF
                EVENT_DEVICE_SHUTDOWN -> UsageEventLite.Type.SHUTDOWN
                else -> null
            } ?: continue
            result += UsageEventLite(event.timeStamp, event.packageName ?: "", type)
        }
        return result
    }

    fun launcherPackages(ctx: Context): Set<String> {
        val intent = Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_HOME)
        return ctx.packageManager.queryIntentActivities(intent, 0)
            .mapNotNull { it.activityInfo?.packageName }
            .toSet()
    }
}
