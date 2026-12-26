import com.vgram.app.ui.*
import org.junit.Assert.*
import org.junit.Test

class ThemeMigrationTest {
    @Test fun migrationResumesAfterCopyFailure() {
        assertEquals("Day", ThemeMigration.base("Miuix Day"))
        assertEquals("Night", ThemeMigration.base("Miuix Night"))
        assertEquals("Custom", ThemeMigration.base("Custom"))
        assertEquals(102, ThemeMigration.nextId(setOf(100,101),100))
        val copies = mutableMapOf(100 to "existing")
        var selection = "Miuix Day"
        var writable = false
        val store = object : MigrationStore {
            override fun reserveId(source: String, target: String) = 101
            override fun copyVariant(source: String, target: String, id: Int): Boolean {
                if (writable) copies[id] = source
                return writable
            }
            override fun commitIfUnchanged(source: String, target: String, id: Int): Boolean {
                if (selection == source) selection = target
                return true
            }
        }
        assertFalse(ThemeMigration.migrate(selection, "Day", store))
        assertEquals("Miuix Day", selection)
        writable = true
        assertTrue(ThemeMigration.migrate(selection, "Day", store))
        assertEquals("Day", selection)
        selection = "Custom"
        assertTrue(ThemeMigration.migrate("Miuix Day", "Day", store))
        assertEquals("Custom", selection)
        assertEquals(mapOf(100 to "existing",101 to "Miuix Day"), copies)
    }
}
