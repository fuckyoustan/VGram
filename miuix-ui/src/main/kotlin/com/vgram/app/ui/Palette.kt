package com.vgram.app.ui

object Palette {
    @JvmStatic fun counterText(luminance: Double): Int =
        if (luminance >= .179) 0xff000000.toInt() else 0xffffffff.toInt()
}
