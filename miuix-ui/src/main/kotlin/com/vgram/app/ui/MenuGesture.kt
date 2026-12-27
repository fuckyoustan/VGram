package com.vgram.app.ui

object MenuGesture {
    @JvmStatic
    fun release(armed: Int?, hit: Int?, allowed: Set<Int>, cancelled: Boolean): Int? =
        armed?.takeIf { !cancelled && it == hit && it in allowed }
}
