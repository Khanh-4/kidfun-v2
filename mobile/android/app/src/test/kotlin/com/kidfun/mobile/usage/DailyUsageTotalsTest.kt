package com.kidfun.mobile.usage

import com.kidfun.mobile.usage.UsageEventLite.Type.PAUSED
import com.kidfun.mobile.usage.UsageEventLite.Type.RESUMED
import org.junit.Assert.assertEquals
import org.junit.Test

// Top apps "hôm nay" phải chỉ tính từ 00:00 hôm nay. Bucket INTERVAL_DAILY sau
// nửa đêm trả về cả ngày hôm trước (flowtest 18: 13/12 KidTime 19m chép từ 12/12).
class DailyUsageTotalsTest {

    // 2026-12-12T17:00:00Z = 00:00 ngày 13/12 giờ VN
    private val midnight = 1_797_094_800_000L
    private val min = 60_000L
    private val yt = "com.google.android.youtube"
    private val zalo = "com.zing.zalo"

    private fun ev(t: Long, pkg: String, type: UsageEventLite.Type) = UsageEventLite(t, pkg, type)

    @Test
    fun `chi cong phan tu nua dem, phien vat qua nua dem bi cat`() {
        val events = listOf(
            ev(midnight - 60 * min, zalo, RESUMED), ev(midnight - 30 * min, zalo, PAUSED), // hôm qua
            ev(midnight - 10 * min, yt, RESUMED), ev(midnight + 5 * min, yt, PAUSED),     // vắt qua
            ev(midnight + 20 * min, zalo, RESUMED), ev(midnight + 23 * min, zalo, PAUSED),
        )

        val totals = HourlyBucketer.totalsByPackage(events, midnight, midnight + 60 * min, emptySet())

        assertEquals(mapOf(yt to 5 * 60, zalo to 3 * 60), totals)
    }

    @Test
    fun `app dang mo duoc tinh toi hien tai, bo qua goi trong danh sach loai tru`() {
        val events = listOf(ev(midnight + 10 * min, yt, RESUMED), ev(midnight + 12 * min, "launcher", RESUMED),
            ev(midnight + 20 * min, yt, RESUMED))

        val totals = HourlyBucketer.totalsByPackage(events, midnight, midnight + 90 * min, setOf("launcher"))

        assertEquals(mapOf(yt to (2 + 70) * 60), totals)
    }
}
