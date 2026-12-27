package com.vgram.app.ui

object HeaderMode {
    @JvmStatic fun showCapsule(visible: Boolean, search: Float, selection: Float) =
        visible && search == 0f && selection == 0f
}
