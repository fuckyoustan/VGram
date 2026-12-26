import com.vgram.app.ui.ConversationLayout as Layout
import org.junit.Assert.assertEquals
import org.junit.Test

class ConversationLayoutTest {
    @Test fun secretHeaderAfterSearch() {
        assertEquals(96, Layout.headerControlsWidth(48,true,true))
        assertEquals(80, Layout.headerHeight(56,40,32,8))
        assertEquals(64, Layout.titleLeft(320,64,144,112))
    }
    @Test fun timerAndAvatarLeaveRoomForChangingNamesAt320dp() {
        val width = 320 - 2 * 52
        assertEquals(0, Layout.headerControlsWidth(48, false, false))
        assertEquals(48, Layout.headerControlsWidth(48, false, true))
        assertEquals(48, Layout.headerControlsWidth(48, true, false))
        val controls = Layout.headerControlsWidth(48, true, true)
        assertEquals(96, controls)
        for (menu in listOf(0, 46)) {
            val end = 8 + menu + controls
            for (name in listOf(36, 300, 24)) {
                val measured = minOf(name, width - end - 8)
                val x = Layout.titleLeft(width, 8, end, measured)
                assertEquals(true, x >= 8 && x + measured <= width - end)
            }
        }
    }

    @Test fun headerGrowsWithBothTextLines() {
        assertEquals(56, Layout.headerHeight(56, 21, 16, 8))
        assertEquals(82, Layout.headerHeight(56, 42, 32, 8))
        assertEquals(82, Layout.headerHeight(48, 42, 32, 8))
    }

    @Test fun titleFitsBetweenPhysicalControls() {
        assertEquals(120, Layout.titleLeft(320, 48, 96, 80))
        assertEquals(48, Layout.titleLeft(320, 48, 96, 360))
        assertEquals(96, Layout.titleLeft(320, 96, 48, 360))
        assertEquals(64, Layout.titleLeft(320, 48, 96, 160))
        assertEquals(96, Layout.titleLeft(320, 96, 48, 160))
        assertEquals(260, Layout.titleLeft(600, 48, 96, 80))
    }

    @Test fun radiusHonorsPreferenceAndCurrentHeight() {
        assertEquals(8, Layout.radius(16, 16))
        assertEquals(0, Layout.radius(0, 48))
        assertEquals(16, Layout.radius(16, 48))
    }

    @Test fun recordingAndPreviewTakePriorityOverSend() {
        assertEquals(Layout.RECORDING, Layout.composerMode(true, false, true))
        assertEquals(Layout.PREVIEW, Layout.composerMode(false, true, true))
        assertEquals(Layout.SEND, Layout.composerMode(false, false, true))
        assertEquals(Layout.IDLE, Layout.composerMode(false, false, false))
    }
}
