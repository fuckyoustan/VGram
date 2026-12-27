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
        finish = chat.split('private void finishPendingMessageMenu(boolean cancelled)', 1)[1].split('private void queuePendingMessageMenu(', 1)[0]
        self.assertIn('pendingMessageMenu', listener)
        self.assertIn('finishPendingMessageMenu(cancelled)', release)
        self.assertIn('if (cancelled)', finish)
        self.assertIn('createMenu(view, true,', finish)
        self.assertNotIn('startMultiselect(', finish)
        self.assertIn('options.add(OPTION_SELECT_MESSAGE)', chat)

    def test_menu_action_revalidates_message_and_permission_before_native_dispatch(self):
        chat = Path('TMessagesProj/src/main/java/org/telegram/ui/ChatActivity.java').read_text(encoding='utf8')
        self.assertIn('selectMessageFromMenu(', chat)
        self.assertIn('menuMessageId', chat)
        self.assertIn('menuDialogId', chat)
        self.assertIn('options.contains(option)', chat)
        validator = chat.split('private boolean selectMessageFromMenu(', 1)[1].split('private void processSelectedOption(', 1)[0]
        self.assertIn('fillMessageMenu(selectedObject', validator)
        self.assertIn('currentOptions.contains(option)', validator)
        self.assertGreaterEqual(chat.count('selectMessageFromMenu(menuMessageId, menuDialogId, OPTION_TRANSLATE, options)'), 2)

    def test_secondary_pointer_does_not_cancel_primary_message_press(self):
        recycler = Path('TMessagesProj/src/main/java/org/telegram/ui/Components/RecyclerListView.java').read_text(encoding='utf8')
        touch = recycler.split('public boolean onInterceptTouchEvent(RecyclerView view, MotionEvent event)', 1)[1]
        touch = touch.split('public void onTouchEvent(RecyclerView view, MotionEvent event)', 1)[0]
        for token in ('longPressPointerId', 'getActionIndex()', 'getPointerId(', 'ACTION_POINTER_UP'):
            self.assertIn(token, touch, token)
        self.assertIn('onLongClickRelease(false)', touch)
        self.assertIn('onLongClickRelease(true)', touch)

    def test_message_cell_dispatches_long_press_menu_on_release(self):
        cell = Path('TMessagesProj/src/main/java/org/telegram/ui/Cells/ChatMessageCell.java').read_text(encoding='utf8')
        chat = Path('TMessagesProj/src/main/java/org/telegram/ui/ChatActivity.java').read_text(encoding='utf8')
        self.assertIn('didLongPressRelease(ChatMessageCell cell, boolean cancelled)', cell)
        self.assertIn('boolean cancelled = touchAction == MotionEvent.ACTION_CANCEL', cell)
        self.assertIn('menuLongPressPending && !dispatchingLongPressCancel', cell)
        self.assertIn('delegate.didLongPressRelease(this, cancelled)', cell)
        delegate = chat.split('public void didLongPress(ChatMessageCell cell, float x, float y)', 1)[1].split('public boolean canPerformActions()', 1)[0]
        self.assertIn('didLongPressRelease(ChatMessageCell cell, boolean cancelled)', delegate)
        self.assertIn('queuePendingMessageMenu(cell, position, x, y)', delegate)
        self.assertIn('finishPendingMessageMenu(cancelled)', delegate)

    def test_message_cell_release_tracks_the_primary_pointer(self):
        cell = Path('TMessagesProj/src/main/java/org/telegram/ui/Cells/ChatMessageCell.java').read_text(encoding='utf8')
        touch = cell.split('public boolean onTouchEvent(MotionEvent event)', 1)[1].split('protected boolean onLongPress()', 1)[0]
        for token in ('menuLongPressPointerId', 'ACTION_POINTER_UP', 'getActionIndex()', 'getPointerId('):
            self.assertIn(token, touch, token)
