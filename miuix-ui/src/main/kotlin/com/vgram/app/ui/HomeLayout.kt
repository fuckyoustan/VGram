package com.vgram.app.ui

object HomeLayout {
    const val BAR_HEIGHT = 60
    @JvmStatic fun rowExtra(regular: Boolean) = if (regular) 14 else 0
    @JvmStatic fun firstFolder(activeChat: Boolean, tappedChat: Boolean) = activeChat && tappedChat
    @JvmStatic fun barBottom(height: Int, inset: Int, margin: Int) = height + inset + margin
    @JvmStatic fun chatsPosition(news: Boolean) = if (news) 1 else 0
    @JvmStatic fun callsVisible(news: Boolean, calls: Boolean) = !news && calls
}
