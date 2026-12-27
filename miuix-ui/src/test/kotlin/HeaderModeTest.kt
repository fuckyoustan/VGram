import com.vgram.app.ui.HeaderMode.showCapsule
import org.junit.Assert.*
import org.junit.Test

class HeaderModeTest {
    @Test fun hideCapsuleDuringSearchAndSelectionTransitions() {
        assertTrue(showCapsule(true, 0f, 0f))
        assertFalse(showCapsule(false, 0f, 0f))
        assertFalse(showCapsule(true, .01f, 0f))
        assertFalse(showCapsule(true, 0f, 1f))
    }
}
