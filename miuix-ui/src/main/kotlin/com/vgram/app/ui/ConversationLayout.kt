package com.vgram.app.ui

object ConversationLayout {
    const val IDLE = 0
    const val RECORDING = 1
    const val PREVIEW = 2
    const val SEND = 3

    @JvmStatic
    fun headerControlsWidth(target: Int, avatar: Boolean, timer: Boolean): Int =
        (if (avatar) target else 0) + (if (timer) target else 0)

    @JvmStatic
    fun headerHeight(minimum: Int, title: Int, subtitle: Int, padding: Int): Int =
        maxOf(minimum, title + subtitle + padding)

    @JvmStatic
    fun titleLeft(width: Int, left: Int, right: Int, title: Int): Int {
        val start = left.coerceAtLeast(0)
        val centered = (width - title) / 2
        val availableEnd = width - right - title
        return maxOf(start, minOf(centered, availableEnd))
    }

    @JvmStatic
    fun radius(preferred: Int, height: Int): Int = preferred.coerceAtLeast(0).coerceAtMost(height.coerceAtLeast(0) / 2)

    @JvmStatic
    fun composerMode(recording: Boolean, preview: Boolean, send: Boolean): Int = when {
        recording -> RECORDING
        preview -> PREVIEW
        send -> SEND
        else -> IDLE
    }
}
