package com.kidfun.mobile.receivers

import android.content.Context

/**
 * Chỉ máy trẻ đã liên kết mới cần KidFunService (khoá máy, đếm giờ) và tự mở app
 * sau khi khởi động. Đọc từ shared_preferences của Flutter (tiền tố "flutter.").
 */
object BootStartPolicy {
    private const val FLUTTER_PREFS = "FlutterSharedPreferences"
    private const val KEY_ROLE = "flutter.user_role"
    private const val KEY_DEVICE_CODE = "flutter.device_code"
    private const val ROLE_CHILD = "child"

    fun isLinkedChild(role: String?, deviceCode: String?): Boolean =
        role == ROLE_CHILD && !deviceCode.isNullOrEmpty()

    fun isLinkedChild(context: Context): Boolean {
        val prefs = context.getSharedPreferences(FLUTTER_PREFS, Context.MODE_PRIVATE)
        return isLinkedChild(
            role = prefs.getString(KEY_ROLE, null),
            deviceCode = prefs.getString(KEY_DEVICE_CODE, null),
        )
    }
}
