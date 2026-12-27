package com.vgram.app.ui

object IosInputLayout {
    @JvmStatic fun canSend(streaming: Boolean, cancelled: Boolean, enabled: Boolean) =
        enabled && !streaming && !cancelled

    @JvmStatic fun extraSlots(width: Int, fieldMinimum: Int, target: Int): Int =
        ((width - fieldMinimum) / target - 3).coerceAtLeast(0)
}
