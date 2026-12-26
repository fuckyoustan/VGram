import com.vgram.app.ui.HomeLayout
import org.junit.Assert.*
import org.junit.Test

class HomeLayoutTest {
    @Test fun narrowHeaderUsesFreeSpaceWithoutOverlappingActions() {
        assertEquals(18, HomeLayout.titleInset(320, 140, 180, 18))
        assertEquals(90, HomeLayout.titleInset(320, 140, 90, 18))
        assertEquals(140, HomeLayout.titleInset(600, 140, 90, 18))
        assertEquals(64, HomeLayout.titleInset(320, 140, 180, 64))
    }

    @Test fun fixedUnlessExplicitlyFloating() {
        for (value in listOf(null, 42, "fixed", "other")) assertFalse(HomeLayout.floating(value))
        assertTrue(HomeLayout.floating("floating"))
    }

    @Test fun navigationFitsAvailableSpace() {
        assertEquals(320, HomeLayout.barWidth(320, false, 320))
        assertEquals(276, HomeLayout.barWidth(320, true, 320))
        assertEquals(336, HomeLayout.barWidth(390, true, 320))
        assertEquals(552, HomeLayout.barWidth(640, true, 640))
        assertEquals(0, HomeLayout.barWidth(0, true, 320))
        assertEquals(344, HomeLayout.barWidth(600, true, 320))
        assertEquals(600, HomeLayout.barWidth(600, false, 320))
        for (inset in listOf(0, 24)) {
            assertEquals(64 + inset, HomeLayout.barBottom(64, inset, false))
            assertEquals(72 + inset, HomeLayout.barBottom(64, inset, true))
        }
    }

    @Test fun dynamicDestinations() {
        assertEquals(0, HomeLayout.chatsPosition(false))
        assertEquals(1, HomeLayout.chatsPosition(true))
        assertTrue(HomeLayout.callsVisible(false, true))
        assertFalse(HomeLayout.callsVisible(true, true))
        assertFalse(HomeLayout.callsVisible(false, false))
    }

    @Test fun boundariesFollowAdjacentDialogKinds() {
        with(HomeLayout) {
            assertEquals(0, section(0, 0, 0))
            assertEquals(0, section(PINNED, 0, RECENT))
            for (kind in listOf(PINNED, RECENT)) {
                assertEquals(FIRST or LAST, section(0, kind, 0))
                assertEquals(FIRST, section(0, kind, kind))
                assertEquals(0, section(kind, kind, kind))
                assertEquals(LAST, section(kind, kind, 0))
            }
            assertEquals(LAST, section(PINNED, PINNED, RECENT))
            assertEquals(FIRST, section(PINNED, RECENT, RECENT))
            assertEquals(FIRST or LAST, section(0, PINNED, RECENT))
            assertEquals(FIRST, section(0, RECENT, RECENT))
        }
    }

    @Test fun collapseTracksScrollEvenWithStories() {
        assertEquals(1f, HomeLayout.expansion(0, 48))
        assertEquals(1f, HomeLayout.expansion(20, 48))
        assertEquals(.5f, HomeLayout.expansion(-24, 48))
        assertEquals(0f, HomeLayout.expansion(-48, 48))
        assertEquals(0f, HomeLayout.expansion(-130, 48))
        assertEquals(0f, HomeLayout.expansion(0, 0))
    }

    @Test fun storiesAndChatNeverShareTheTitleDuringReversal() {
        assertEquals(1f, HomeLayout.storiesHeaderAlpha(0f, .3f, 0f))
        assertEquals(.5f, HomeLayout.storiesHeaderAlpha(.15f, .3f, 0f))
        assertEquals(0f, HomeLayout.storiesHeaderAlpha(.3f, .3f, 0f))
        assertEquals(0f, HomeLayout.storiesHeaderAlpha(.4f, .3f, .2f))
        assertEquals(0f, HomeLayout.storiesHeaderAlpha(.15f, .3f, .01f))
        assertEquals(0f, HomeLayout.storiesHeaderAlpha(.4f, .3f, 0f))
    }

    @Test fun forumPreviewClearsMeasuredTopicWithAndWithoutTags() {
        assertEquals(62, HomeLayout.forumPreviewTop(62, 39, 17, 4))
        assertEquals(98, HomeLayout.forumPreviewTop(84, 61, 33, 4))
        assertEquals(88, HomeLayout.forumPreviewTop(74, 51, 33, 4))
        assertEquals(93, HomeLayout.forumPreviewTop(80, 56, 33, 4))
    }
}
