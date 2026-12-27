import com.vgram.app.ui.Palette
import org.junit.Assert.assertTrue
import org.junit.Test

class PaletteTest {
    @Test fun counterTextMeetsContrastAcrossThemeLuminances() {
        for (step in 0..10000) {
            val background = step / 10000.0
            val foreground = when (Palette.counterText(background)) {
                0xff000000.toInt() -> 0.0
                0xffffffff.toInt() -> 1.0
                else -> error("Expected opaque black or white")
            }
            val ratio = (maxOf(background, foreground) + .05) / (minOf(background, foreground) + .05)
            assertTrue("Counter on $background: $ratio", ratio >= 4.5)
        }
    }
}
