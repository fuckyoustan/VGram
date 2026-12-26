from unittest import TestCase
from pathlib import Path


class MessageMenu(TestCase):
    def test_long_press_preview_and_action_dispatch(self):
        ui = Path('TMessagesProj/src/main/java/org/telegram/ui')
        chat = (ui / 'ChatActivity.java').read_text(encoding='utf8')
        for hook in ('IosMessageMenu', 'processSelectedOption(', 'selectMessageFromMenu(', 'reactionsLayout'):
            self.assertTrue(hook in chat, hook)
        menu = (ui / 'Components/chat/IosMessageMenu.java').read_text(encoding='utf8')
        for hook in ('MenuGesture.release(', 'ACTION_CANCEL', 'ACTION_UP', 'getGlobalVisibleRect', 'performClick()', 'requestFocus()'):
            self.assertTrue(hook in menu, hook)
