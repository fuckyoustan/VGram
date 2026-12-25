package com.vgram.app.ui

fun resolveColor(chat: Int?, global: Int?, fallback: Int): Int = chat ?: global ?: fallback
