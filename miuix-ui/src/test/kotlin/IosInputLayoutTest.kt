import com.vgram.app.ui.IosInputLayout
import org.junit.Assert.*
import org.junit.Test

class IosInputLayoutTest {
    @Test fun releaseCannotSendAfterStopOrCancel() {
        with(IosInputLayout) {
            assertFalse(canSend(true,false,true))
            assertFalse(canSend(false,true,true))
            assertFalse(canSend(false,false,false))
            assertTrue(canSend(false,false,true))
            assertEquals(1, extraSlots(320,128,48))
            assertEquals(0, extraSlots(240,128,48))
        }
    }
}
