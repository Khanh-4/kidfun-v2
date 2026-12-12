package com.kidfun.mobile.receivers

import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.os.Build
import com.kidfun.mobile.MainActivity
import com.kidfun.mobile.services.KidFunService

class BootReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        if (intent.action == Intent.ACTION_BOOT_COMPLETED ||
            intent.action == "android.intent.action.QUICKBOOT_POWERON"
        ) {
            // Android 15+ cũng gửi BOOT_COMPLETED khi app vừa bị buộc dừng được mở lại.
            // Máy phụ huynh không có dịch vụ giám sát: bật nó ở đây làm app văng khi
            // máy chậm không kịp startForeground() (flowtest 18 E5).
            if (!BootStartPolicy.isLinkedChild(context)) return

            // 1. Start foreground service (restores lock state from SharedPreferences)
            val serviceIntent = Intent(context, KidFunService::class.java)
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
                context.startForegroundService(serviceIntent)
            } else {
                context.startService(serviceIntent)
            }

            // 2. Launch Flutter app so child dashboard can reinitialize
            //    (Socket.IO, countdown, session, usage sync, etc.)
            val appIntent = Intent(context, MainActivity::class.java).apply {
                flags = Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_SINGLE_TOP
            }
            context.startActivity(appIntent)
        }
    }
}
