package com.vgram.app.ui

data class GlassValues(
    val angle: Int = 0, val intensity: Int = 75, val tint: Int = 100,
    val blur: Int = 100, val tabTransparency: Int = 0, val glare: Int = 1,
    val menuBlur: Int = 100, val menuBlurEnabled: Boolean = true
) {
    fun normalized() = copy(
        angle = angle.coerceIn(0, 360), intensity = intensity.coerceIn(0, 150),
        tint = tint.coerceIn(0, 100), blur = blur.coerceIn(10, 200),
        tabTransparency = tabTransparency.coerceIn(0, 75), glare = glare.coerceIn(0, 2),
        menuBlur = (menuBlur.coerceIn(20, 150) + 2) / 5 * 5
    )
}
