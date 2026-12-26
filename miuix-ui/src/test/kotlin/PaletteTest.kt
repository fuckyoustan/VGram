import com.vgram.app.ui.resolveColor
import java.io.File
import kotlin.math.pow
import org.junit.Assert.*
import org.junit.Test

class PaletteTest {
    @Test fun precedence() {
        assertEquals(1, resolveColor(1, 2, 3))
        assertEquals(2, resolveColor(null, 2, 3))
        assertEquals(3, resolveColor(null, null, 3))
    }

    private fun luminance(hex: String): Double {
        val rgb = hex.removePrefix("#").toInt(16)
        fun linear(shift: Int): Double {
            val c = (rgb shr shift and 255) / 255.0
            return if (c <= .04045) c / 12.92 else ((c + .055) / 1.055).pow(2.4)
        }
        return .2126 * linear(16) + .7152 * linear(8) + .0722 * linear(0)
    }

    @Test fun contrast() {
        for (mode in listOf("day", "night")) {
            val palette = File("../TMessagesProj/src/main/assets/miuix$mode.attheme")
                .readLines().associate { it.substringBefore('=') to it.substringAfter('=') }
            val colors = palette.mapValues { luminance(it.value) }.toMutableMap()
            fun check(background: String, vararg keys: String) {
                for (key in keys) {
                    val a = colors.getValue(background)
                    val b = colors.getValue(key)
                    val ratio = (maxOf(a,b) + .05) / (minOf(a,b) + .05)
                    assertTrue("$mode $key on $background: $ratio", ratio >= 4.5)
                }
            }
            check("actionBarDefault", "actionBarDefaultTitle", "actionBarDefaultSubtitle", "actionBarDefaultIcon")
            check("windowBackgroundGray", "windowBackgroundWhiteBlackText", "actionBarTabActiveText", "actionBarTabUnactiveText")
            check("windowBackgroundWhite", "windowBackgroundWhiteBlackText", "windowBackgroundWhiteBlueText")
            check("windowBackgroundWhite", "chats_name", "chats_message", "chats_date", "actionBarTabActiveText", "actionBarTabUnactiveText")
            check("chats_unreadCounter", "chats_unreadCounterText")
            check("chat_messagePanelBackground", "chat_messagePanelText", "chat_messagePanelHint")
            check("chat_serviceBackground", "chat_serviceText")
            check("chat_messagePanelBackground", "chat_messagePanelVoiceDuration")
            for (dir in listOf("in", "out")) {
                for (surface in listOf("Bubble", "BubbleSelected")) {
                    check("chat_$dir$surface", "chat_${dir}AudioSeekbarFill", "chat_${dir}PreviewInstantText")
                }
                check("chat_${dir}Bubble", "chat_${dir}ReplyMediaMessageText")
                check("chat_${dir}BubbleSelected", "chat_${dir}TimeSelectedText",
                    "chat_${dir}AudioDurationSelectedText", "chat_${dir}ReplyMediaMessageSelectedText")
                check("chat_${dir}Bubble", "chat_${dir}ReplyNameText", "chat_${dir}ReplyMessageText",
                    "chat_${dir}AudioDurationText", "chat_${dir}VoiceSeekbarFill")
                val reaction = "chat_${dir}ReactionButtonBackground"
                check(reaction, "chat_${dir}ReactionButtonTextSelected", "chat_${dir}ReactionButtonText")
                val bubble = palette.getValue("chat_${dir}Bubble").drop(1).chunked(2)
                val tint = palette.getValue(reaction).drop(1).chunked(2)
                val alpha = (255 * 0.156f).toInt()
                colors["reactionOverBubble"] = luminance(bubble.zip(tint).joinToString("") { (base, overlay) ->
                    ((base.toInt(16) * (255 - alpha) + overlay.toInt(16) * alpha) / 255).toString(16).padStart(2, '0')
                })
                check("reactionOverBubble", "chat_${dir}ReactionButtonText")
                check("chat_${dir}Bubble", "chat_messageText" + dir.replaceFirstChar { it.uppercaseChar() }, "chat_${dir}TimeText")
            }
        }
    }
}
