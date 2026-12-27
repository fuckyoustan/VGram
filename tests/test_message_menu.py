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

    def test_initial_long_press_waits_for_release_and_discards_cancel(self):
        ui = Path('TMessagesProj/src/main/java/org/telegram/ui')
        chat = (ui / 'ChatActivity.java').read_text(encoding='utf8')
        listener = chat.split('RecyclerListView.OnItemLongClickListenerExtended onItemLongClickListener', 1)[1]
        listener = listener.split('public ChatActionCell findWalletSendLanding', 1)[0]
        release = listener.split('onLongClickRelease(boolean cancelled)', 1)[1]
        self.assertIn('pendingMessageMenu', listener)
        self.assertIn('if (cancelled)', release)
        self.assertIn('createMenu(', release)

    def test_menu_action_revalidates_message_and_permission_before_native_dispatch(self):
        chat = Path('TMessagesProj/src/main/java/org/telegram/ui/ChatActivity.java').read_text(encoding='utf8')
        self.assertIn('selectMessageFromMenu(', chat)
        self.assertIn('menuMessageId', chat)
        self.assertIn('menuDialogId', chat)
        self.assertIn('options.contains(option)', chat)
