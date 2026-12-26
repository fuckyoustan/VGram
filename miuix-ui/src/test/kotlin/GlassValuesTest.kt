import com.vgram.app.ui.GlassValues
import org.junit.Assert.*
import org.junit.Test

class GlassValuesTest {
    @Test fun defaultsAndLimits() {
        assertEquals(GlassValues(0,75,100,100,0,1,100,true), GlassValues())
        assertEquals(GlassValues(360,150,100,200,75,2,150,false),
            GlassValues(400,200,180,300,90,5,180,false).normalized())
        assertEquals(GlassValues(0,0,0,10,0,0,20,true),
            GlassValues(-1,-1,-1,0,-1,-1,0,true).normalized())
        assertEquals(105, GlassValues(menuBlur=104).normalized().menuBlur)
        assertEquals(100, GlassValues(menuBlur=20).normalized().blur)
    }
}
