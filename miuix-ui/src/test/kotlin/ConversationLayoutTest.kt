import com.vgram.app.ui.ConversationLayout as Layout
import org.junit.Assert.assertEquals
import org.junit.Test

class ConversationLayoutTest {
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
