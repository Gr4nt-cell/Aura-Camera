package com.gr4nt.auracamera

enum class Mode(val label: String) { PRO("Pro"), NIGHT("Night"), PORTRAIT("Portrait"), PHOTO("Photo"), VIDEO("Video");
    val isVideo get() = this == VIDEO
}

enum class Flash { OFF, AUTO, ON }
enum class Aspect(val label: String, val ratio: Float) { R4_3("4:3", 3f / 4f), R16_9("16:9", 9f / 16f), R1_1("1:1", 1f) }
enum class Hdr { AUTO, ON, OFF }
enum class VideoRes(val label: String) { UHD("4K"), FHD("1080p") }
enum class WhiteBalance(val label: String, val mode: Int) {
    AUTO("AWB", android.hardware.camera2.CaptureRequest.CONTROL_AWB_MODE_AUTO),
    DAYLIGHT("Sun", android.hardware.camera2.CaptureRequest.CONTROL_AWB_MODE_DAYLIGHT),
    CLOUDY("Cloud", android.hardware.camera2.CaptureRequest.CONTROL_AWB_MODE_CLOUDY_DAYLIGHT),
    FLUORESCENT("Tube", android.hardware.camera2.CaptureRequest.CONTROL_AWB_MODE_FLUORESCENT),
    INCANDESCENT("Bulb", android.hardware.camera2.CaptureRequest.CONTROL_AWB_MODE_INCANDESCENT),
}

/** Manual (Pro) values; null means automatic. */
data class Manual(
    val iso: Int? = null,
    val shutterNs: Long? = null,
    val wb: WhiteBalance = WhiteBalance.AUTO,
    val focus: Float? = null, // 0 = infinity … 1 = closest
)

data class Settings(
    val videoRes: VideoRes = VideoRes.UHD,
    val fps: Int = 30,
    val stabilization: Boolean = true,
    val grid: Boolean = true,
    val level: Boolean = true,
    val aspect: Aspect = Aspect.R4_3,
    val hdr: Hdr = Hdr.AUTO,
    val timer: Int = 0,
    val flash: Flash = Flash.OFF,
    val aperture: Float = 2.8f,
    val phonePortrait: Boolean = true,
    val mirrorSelfie: Boolean = true,
)

/** Zoom buttons a phone camera shows, derived from the zoom range CameraX reports. */
object ZoomStops {
    fun of(min: Float, max: Float): List<Float> {
        val stops = mutableListOf<Float>()
        if (min < 0.95f) stops += (Math.round(min * 10) / 10f).coerceAtLeast(min)
        stops += 1f
        if (max >= 2f) stops += 2f
        if (max >= 4.9f) stops += 5f
        if (max >= 9.9f) stops += 10f
        return stops
    }
    fun label(z: Float): String = when {
        z >= 10f -> "${z.toInt()}"
        z < 1f -> String.format("%.1f", z)
        Math.abs(z - Math.round(z)) < 0.05f -> "${Math.round(z)}"
        else -> String.format("%.1f", z)
    }
}

object Shutter {
    val speeds = listOf(1_000_000_000L / 8000, 1_000_000_000L / 4000, 1_000_000_000L / 2000, 1_000_000_000L / 1000, 1_000_000_000L / 500,
        1_000_000_000L / 250, 1_000_000_000L / 125, 1_000_000_000L / 60, 1_000_000_000L / 30, 1_000_000_000L / 15, 1_000_000_000L / 8,
        1_000_000_000L / 4, 1_000_000_000L / 2, 1_000_000_000L, 2_000_000_000L, 4_000_000_000L)
    fun label(ns: Long): String = if (ns >= 1_000_000_000L) "${ns / 1_000_000_000L}s" else "1/${Math.round(1e9 / ns)}"
    val isos = listOf(50, 100, 200, 400, 800, 1600, 3200, 6400)
}
