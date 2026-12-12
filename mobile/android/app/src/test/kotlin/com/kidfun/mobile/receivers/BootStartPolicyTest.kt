package com.kidfun.mobile.receivers

import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * Từ Android 15, app bị buộc dừng (force-stop) khi mở lại cũng nhận BOOT_COMPLETED.
 * BootReceiver trước đây luôn bật KidFunService (dịch vụ giám sát của máy trẻ),
 * kể cả trên máy phụ huynh → máy chậm không kịp startForeground() → app văng
 * (flowtest 18 E5, 12/12).
 */
class BootStartPolicyTest {
    @Test
    fun `máy trẻ đã liên kết thì bật dịch vụ`() {
        assertTrue(BootStartPolicy.isLinkedChild(role = "child", deviceCode = "ABC123"))
    }

    @Test
    fun `máy phụ huynh không bật dịch vụ`() {
        assertFalse(BootStartPolicy.isLinkedChild(role = "parent", deviceCode = null))
        // Máy từng là máy trẻ rồi chuyển sang vai phụ huynh, device_code còn sót
        assertFalse(BootStartPolicy.isLinkedChild(role = "parent", deviceCode = "ABC123"))
    }

    @Test
    fun `máy trẻ chưa liên kết hoặc chưa chọn vai thì không bật`() {
        assertFalse(BootStartPolicy.isLinkedChild(role = "child", deviceCode = null))
        assertFalse(BootStartPolicy.isLinkedChild(role = "child", deviceCode = ""))
        assertFalse(BootStartPolicy.isLinkedChild(role = null, deviceCode = "ABC123"))
    }
}
