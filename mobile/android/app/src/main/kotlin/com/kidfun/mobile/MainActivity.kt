package com.kidfun.mobile

import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.os.Build
import android.provider.Settings
import android.app.admin.DevicePolicyManager
import io.flutter.embedding.android.FlutterActivity
import io.flutter.embedding.engine.FlutterEngine
import io.flutter.plugin.common.MethodChannel
import com.kidfun.mobile.helpers.UsageStatsHelper
import com.kidfun.mobile.usage.HourlyUsageScheduler
import com.kidfun.mobile.services.AppBlockerService
import com.kidfun.mobile.services.KidFunService
import com.kidfun.mobile.services.AppLimitChecker
import com.kidfun.mobile.services.AppLimitInfo
import com.kidfun.mobile.services.SchoolModeChecker
import com.kidfun.mobile.services.YouTubeMediaWatcher
import com.kidfun.mobile.services.YouTubeTracker
import com.kidfun.mobile.receivers.KidFunDeviceAdminReceiver

class MainActivity : FlutterActivity() {
    private val CHANNEL = "com.kidfun.native"
    private lateinit var usageHelper: UsageStatsHelper

    override fun configureFlutterEngine(flutterEngine: FlutterEngine) {
        super.configureFlutterEngine(flutterEngine)
        usageHelper = UsageStatsHelper(this)

        MethodChannel(flutterEngine.dartExecutor.binaryMessenger, CHANNEL)
            .setMethodCallHandler { call, result ->
                when (call.method) {
                    "getAppUsage" -> result.success(usageHelper.getTodayUsage())

                    // Mã thiết bị khi ghép: ANDROID_ID riêng cho từng máy (+ khoá ký app).
                    // KHÔNG dùng Build.ID (device_info_plus `androidInfo.id`): đó là mã bản
                    // firmware, mọi máy cùng dòng + cùng bản cập nhật đều trùng nhau.
                    "getAndroidId" -> result.success(
                        Settings.Secure.getString(contentResolver, Settings.Secure.ANDROID_ID)
                    )

                    // Đồ án chuyên ngành: thu thập thời gian dùng app theo giờ (WorkManager, 30 phút/lần)
                    "scheduleHourlyUsageSync" -> {
                        val baseUrl = call.argument<String>("baseUrl")
                        if (baseUrl.isNullOrEmpty()) {
                            result.error("INVALID_ARGS", "baseUrl is required", null)
                        } else {
                            HourlyUsageScheduler.schedule(this, baseUrl)
                            result.success(null)
                        }
                    }

                    "cancelHourlyUsageSync" -> {
                        HourlyUsageScheduler.cancel(this)
                        result.success(null)
                    }

                    "getInstalledApps" -> result.success(usageHelper.getInstalledApps())

                    "startForegroundService" -> {
                        val serviceIntent = Intent(this, KidFunService::class.java)
                        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
                            startForegroundService(serviceIntent)
                        } else {
                            startService(serviceIntent)
                        }
                        result.success(null)
                    }

                    "scheduleLockAt" -> {
                        val epochMillis = call.argument<Long>("epochMillis") ?: 0L
                        val serviceIntent = Intent(this, KidFunService::class.java).apply {
                            action = KidFunService.ACTION_SET_LOCK_TIME
                            putExtra(KidFunService.EXTRA_LOCK_AT, epochMillis)
                        }
                        startService(serviceIntent)
                        result.success(null)
                    }

                    "cancelScheduledLock" -> {
                        val serviceIntent = Intent(this, KidFunService::class.java).apply {
                            action = KidFunService.ACTION_SET_LOCK_TIME
                            putExtra(KidFunService.EXTRA_LOCK_AT, 0L)
                        }
                        startService(serviceIntent)
                        result.success(null)
                    }

                    "stopForegroundService" -> {
                        stopService(Intent(this, KidFunService::class.java))
                        result.success(null)
                    }

                    "enterLockedState" -> {
                        val serviceIntent = Intent(this, KidFunService::class.java).apply {
                            action = KidFunService.ACTION_ENTER_LOCKED_STATE
                        }
                        startService(serviceIntent)
                        result.success(null)
                    }

                    "exitLockedState" -> {
                        val serviceIntent = Intent(this, KidFunService::class.java).apply {
                            action = KidFunService.ACTION_EXIT_LOCKED_STATE
                        }
                        startService(serviceIntent)
                        result.success(null)
                    }

                    "setBlockedApps" -> {
                        val packages = call.argument<List<String>>("packages") ?: emptyList()
                        AppBlockerService.blockedPackages.clear()
                        AppBlockerService.blockedPackages.addAll(packages)
                        result.success(null)
                    }

                    "checkAndBlockCurrentApp" -> {
                        AppBlockerService.instance?.forceCheckForeground()
                        result.success(null)
                    }

                    "lockScreen" -> {
                        val dpm = getSystemService(Context.DEVICE_POLICY_SERVICE) as DevicePolicyManager
                        val adminComponent = ComponentName(this, KidFunDeviceAdminReceiver::class.java)
                        if (dpm.isAdminActive(adminComponent)) {
                            dpm.lockNow()
                            result.success(true)
                        } else {
                            val intent = Intent(DevicePolicyManager.ACTION_ADD_DEVICE_ADMIN).apply {
                                putExtra(DevicePolicyManager.EXTRA_DEVICE_ADMIN, adminComponent)
                                putExtra(
                                    DevicePolicyManager.EXTRA_ADD_EXPLANATION,
                                    "KidFun cần quyền để khóa màn hình khi hết giờ"
                                )
                            }
                            startActivity(intent)
                            result.success(false)
                        }
                    }

                    "hasUsageStatsPermission" -> result.success(usageHelper.hasPermission())

                    "requestUsageStatsPermission" -> {
                        usageHelper.requestPermission()
                        result.success(null)
                    }

                    "isAccessibilityEnabled" -> {
                        // Dùng Settings.Secure thay vì static flag để tránh race condition
                        // khi process restart trước khi onServiceConnected() kịp fire.
                        val enabledServices = android.provider.Settings.Secure.getString(
                            contentResolver,
                            android.provider.Settings.Secure.ENABLED_ACCESSIBILITY_SERVICES
                        ) ?: ""
                        val target = android.content.ComponentName(
                            this, AppBlockerService::class.java
                        ).flattenToString()
                        val isEnabled = enabledServices.split(":").any {
                            it.trim().equals(target, ignoreCase = true)
                        }
                        result.success(isEnabled)
                    }

                    "requestAccessibilityPermission" -> {
                        val intent = Intent(android.provider.Settings.ACTION_ACCESSIBILITY_SETTINGS)
                        intent.flags = Intent.FLAG_ACTIVITY_NEW_TASK
                        startActivity(intent)
                        result.success(null)
                    }

                    "isMediaAccessEnabled" -> {
                        result.success(YouTubeMediaWatcher.isPermissionGranted(this))
                    }

                    "requestMediaAccessPermission" -> {
                        val intent = Intent(android.provider.Settings.ACTION_NOTIFICATION_LISTENER_SETTINGS)
                        intent.flags = Intent.FLAG_ACTIVITY_NEW_TASK
                        startActivity(intent)
                        result.success(null)
                    }

                    "isInLockedState" -> {
                        val prefs = getSharedPreferences("kidfun_service_prefs", Context.MODE_PRIVATE)
                        result.success(prefs.getBoolean("isInLockedState", false))
                    }

                    "isScreenOn" -> {
                        // Read from KidFunService static field (updated by BroadcastReceiver)
                        result.success(KidFunService.isScreenOn)
                    }

                    "setBlockedDomains" -> {
                        val domains = call.argument<List<String>>("domains") ?: emptyList()
                        AppBlockerService.blockedDomains.clear()
                        AppBlockerService.blockedDomains.addAll(domains.map { it.lowercase() })
                        android.util.Log.d("WebFilter", "🌐 Updated blocked domains: ${domains.size}")
                        result.success(null)
                    }

                    "setAppTimeLimits" -> {
                        val limits = call.argument<List<Map<String, Any>>>("limits") ?: emptyList()
                        AppLimitChecker.limits.clear()
                        AppLimitChecker.warnedApps.clear()
                        AppBlockerService.perAppBlockedSet.clear()
                        for (l in limits) {
                            val pkg = l["packageName"] as String
                            AppLimitChecker.limits[pkg] = AppLimitInfo(
                                packageName = pkg,
                                appName = (l["appName"] as? String) ?: pkg,
                                dailyLimitMinutes = (l["dailyLimitMinutes"] as Number).toInt(),
                                usedSeconds = (l["usedSeconds"] as? Number)?.toInt() ?: 0,
                                remainingSeconds = (l["remainingSeconds"] as? Number)?.toInt() ?: 0,
                            )
                        }
                        android.util.Log.d("AppLimit", "⏰ Updated app limits: ${limits.size}")
                        result.success(null)
                    }

                    "setSchoolMode" -> {
                        val isActive = call.argument<Boolean>("isActive") ?: false
                        val allowedApps = call.argument<List<String>>("allowedApps") ?: emptyList()
                        val startTime = call.argument<String>("startTime")
                        val endTime = call.argument<String>("endTime")

                        // Khung giờ hôm nay + override + giờ server: native tự bật/tắt đúng giờ
                        // (epoch ms; Dart int có thể tới dưới dạng Int hoặc Long).
                        SchoolModeChecker.update(
                            serverActive = isActive,
                            allowedApps = allowedApps,
                            startTime = startTime,
                            endTime = endTime,
                            scheduleDate = call.argument<String>("scheduleDate"),
                            overrideMode = call.argument<String>("overrideMode"),
                            overrideUntilMs = call.argument<Number>("overrideUntilMs")?.toLong() ?: 0L,
                            serverTimeMs = call.argument<Number>("serverTimeMs")?.toLong() ?: 0L,
                        )

                        android.util.Log.d("SchoolMode", "📚 Active=${SchoolModeChecker.isActive}, window=$startTime-$endTime, allowed=${allowedApps.size}, packages=${allowedApps.joinToString()}")
                        // Force-kick any non-allowed app already in foreground
                        if (SchoolModeChecker.isActive) {
                            AppBlockerService.instance?.forceCheckSchoolMode()
                        }
                        result.success(null)
                    }

                    // ── Sprint 9: YouTube Tracking ────────────────────────
                    "getPendingYouTubeLogs" -> {
                        val logs = YouTubeTracker.pendingLogs.toList()
                        result.success(logs)
                    }

                    "clearPendingYouTubeLogs" -> {
                        // Chỉ xoá đúng số log vừa upload — log mới phát sinh trong lúc
                        // request đang bay nằm ở cuối danh sách và phải được giữ lại.
                        val count = call.argument<Int>("count")
                        if (count == null) {
                            YouTubeTracker.pendingLogs.clear()
                        } else {
                            repeat(minOf(count, YouTubeTracker.pendingLogs.size)) {
                                YouTubeTracker.pendingLogs.removeAt(0)
                            }
                        }
                        result.success(null)
                    }

                    "setBlockedVideos" -> {
                        val videos = call.argument<List<Map<String, String?>>>("videos") ?: emptyList()
                        YouTubeTracker.blockedVideos = videos
                        android.util.Log.d("YouTubeTracker", "🚫 Updated blocked videos: ${videos.size}")
                        result.success(null)
                    }

                    else -> result.notImplemented()
                }
            }
    }
}
