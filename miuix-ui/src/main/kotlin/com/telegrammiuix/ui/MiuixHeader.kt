package com.telegrammiuix.ui

import android.content.Context
import android.view.View
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.ComposeView
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.style.TextOverflow
import top.yukonga.miuix.kmp.basic.Text
import top.yukonga.miuix.kmp.theme.MiuixTheme

object MiuixHeader {
    private class State(title: String, color: Int) {
        val label = mutableStateOf(title)
        val foreground = mutableIntStateOf(color)
    }

    @JvmStatic fun create(context: Context, title: String, color: Int): View = ComposeView(context).apply {
        val state = State(title, color)
        tag = state
        setContent {
            MiuixTheme {
                Text(
                    text = state.label.value,
                    modifier = Modifier.semantics { heading() },
                    color = Color(state.foreground.intValue),
                    style = MiuixTheme.textStyles.title3,
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis
                )
            }
        }
    }

    @JvmStatic fun update(view: View, title: String, color: Int) {
        val state = view.tag as State
        state.label.value = title
        state.foreground.intValue = color
    }
}
