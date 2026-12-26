package com.vgram.app.ui

object HomeLayout {
    const val PINNED = 1
    const val RECENT = 2
    const val FIRST = 1
    const val LAST = 2
    const val BAR_HEIGHT = 64

    @JvmStatic fun floating(value: Any?) = value == "floating"

    @JvmStatic fun titleInset(width: Int, menu: Int, title: Int, minimum: Int) =
        (width - menu - title).coerceIn(minimum, maxOf(minimum, menu))

    @JvmStatic fun barWidth(available: Int, floating: Boolean, preferred: Int): Int =
        if (floating) minOf(available - 2 * (available * 7 / 100), preferred + preferred * 24 / 320) else available

    @JvmStatic fun barBottom(height: Int, inset: Int, floating: Boolean) =
        height + inset + if (floating) height / 8 else 0

    @JvmStatic fun chatsPosition(news: Boolean) = if (news) 1 else 0
    @JvmStatic fun callsVisible(news: Boolean, calls: Boolean) = !news && calls

    @JvmStatic fun section(previous: Int, current: Int, next: Int): Int {
        if (current == 0) return 0
        val start = if (current != previous) FIRST else 0
        return if (current != next) start or LAST else start
    }

    @JvmStatic fun expansion(offset: Int, range: Int) =
        if (range <= 0) 0f else (1f + offset.toFloat() / range).coerceIn(0f, 1f)

    @JvmStatic fun storiesHeaderAlpha(progress: Float, threshold: Float, collapsed: Float) =
        if (collapsed > 0f || threshold <= 0f) 0f else (1f - progress / threshold).coerceIn(0f, 1f)

    @JvmStatic fun forumPreviewTop(defaultTop: Int, topicTop: Int, topicHeight: Int, gap: Int) =
        maxOf(defaultTop, topicTop + topicHeight + gap)
}
