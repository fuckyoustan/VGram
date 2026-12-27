import com.vgram.app.ui.MenuGesture
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Test

class MenuGestureTest {
    @Test fun releaseChecksCurrentTarget() {
        with(MenuGesture) {
            assertEquals(7, release(7, 7, setOf(7), false))
            assertNull(release(7, 8, setOf(8), false))
            assertNull(release(7, null, setOf(7), false))
            assertNull(release(7, 7, emptySet(), false))
            assertNull(release(7, 7, setOf(7), true))
            assertNull(release(null, 7, setOf(7), false))
        }
    }
}
