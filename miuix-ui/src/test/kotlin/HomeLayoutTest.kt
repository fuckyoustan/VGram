import com.vgram.app.ui.HomeLayout
import org.junit.Assert.*
import org.junit.Test

class HomeLayoutTest {
    @Test fun rowsAndReselection() {
        with(HomeLayout) {
            assertEquals(14, rowExtra(true))
            assertEquals(0, rowExtra(false))
            assertEquals(60, BAR_HEIGHT)
            assertEquals(92, barBottom(60,24,8))
            assertFalse(firstFolder(false,true))
            assertFalse(firstFolder(true,false))
            assertTrue(firstFolder(true,true))
        }
    }

    @Test fun dynamicDestinations() {
        assertEquals(0, HomeLayout.chatsPosition(false))
        assertEquals(1, HomeLayout.chatsPosition(true))
        assertTrue(HomeLayout.callsVisible(false, true))
        assertFalse(HomeLayout.callsVisible(true, true))
        assertFalse(HomeLayout.callsVisible(false, false))
    }
}
