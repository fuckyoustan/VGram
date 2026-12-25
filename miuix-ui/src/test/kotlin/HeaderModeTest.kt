import com.telegrammiuix.ui.showHeader
import org.junit.Assert.*
import org.junit.Test

class HeaderModeTest {
    @Test fun onlyMainIdle() {
        assertTrue(showHeader(true, false))
        assertFalse(showHeader(false, false))
        assertFalse(showHeader(true, true))
        assertFalse(showHeader(false, true))
    }
}
