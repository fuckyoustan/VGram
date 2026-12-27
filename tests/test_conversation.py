import re
from pathlib import Path
from unittest import TestCase

ROOT = Path('TMessagesProj/src/main')
UI = ROOT / 'java/org/telegram/ui'


class ConversationIntegration(TestCase):
    def test_streaming_owns_send_target(self):
        entry = (UI / 'Components/ChatActivityEnterView.java').read_text(encoding='utf8')
        click = entry.split('sendButton.setOnClickListener', 1)[1].split('sendMessage();', 1)[0]
        self.assertTrue('isStreamingActionActive()' in click)
        self.assertTrue('isStreamingActionActive()' in entry.split('private boolean onSendLongClick(', 1)[1][:300])
        state = entry.split('public void setBlockedByStreaming(', 1)[1].split('public ValueAnimator', 1)[0]
        for guard in ('sendButton.setEnabled(!hasStreaming)', 'sendButton.setImportantForAccessibility(',
                      'sendButton.cancelLongPress()', 'sendButtonBlockedByTypingView.setClickable(stopAllowed)'):
            self.assertTrue(guard in state, guard)
        self.assertTrue('IosInputLayout.canSend(' in entry)

    def test_attachment_and_scheduled_controls_share_spacing(self):
        entry = (UI / 'Components/ChatActivityEnterView.java').read_text(encoding='utf8')
        self.assertTrue('IosInputLayout.extraSlots(' in entry)
        self.assertTrue('isIosButtonPlacement()' in entry)
        for button in ('scheduledButton', 'botButton', 'giftButton'):
            line = next(line for line in entry.splitlines() if f'.addView({button},' in line)
            self.assertIn('inputButtonSize()', line)
        self.assertNotIn('dp(-DEFAULT_HEIGHT)', entry)

    def test_wrapped_header_remeasures_text_and_icons(self):
        text = (UI / 'ActionBar/SimpleTextView.java').read_text(encoding='utf8')
        relayout = text.split('private boolean recreateLayoutMaybe()', 1)[1].split('createLayout(', 1)[0]
        self.assertTrue('requestLayout()' in relayout)
        wrap = text.split('if (widthWrapContent) {', 1)[1].split('setMeasuredDimension', 1)[0]
        self.assertTrue('getSideDrawablesSize()' in wrap)

    def test_search_container_does_not_consume_the_header(self):
        header = (UI / 'Components/ChatAvatarContainer.java').read_text(encoding='utf8')
        measure = header.split('protected void onMeasure(', 1)[1].split('avatarImageView.measure', 1)[0]
        self.assertIn('getVisibleItemsMeasuredWidth()', measure)
        self.assertNotIn('menu.getMeasuredWidth()', measure)

    def test_header_has_separate_avatar_and_timer(self):
        header = (UI / 'Components/ChatAvatarContainer.java').read_text(encoding='utf8')
        self.assertTrue('iosConversation ? dp(48) : dp(avatarSizeInDp)' in header)
        self.assertTrue('iosConversation ? dp(48) : dp(34)' in header)
        self.assertTrue('ConversationLayout.headerControlsWidth(' in header)
        self.assertTrue('iosConversation ? 1f : factor * 0.85f' in header)

    def test_large_text_changes_action_bar_height(self):
        header = (UI / 'Components/ChatAvatarContainer.java').read_text(encoding='utf8')
        bar = (UI / 'ActionBar/ActionBar.java').read_text(encoding='utf8')
        self.assertTrue('TypedValue.COMPLEX_UNIT_SP' in header)
        self.assertTrue('ConversationLayout.headerHeight(' in header)
        self.assertTrue('conversationHeader.getConversationHeight(' in bar)
        self.assertTrue('titleTextView.getTextHeight()' in header.split('protected void onLayout(', 1)[1].split('final int avatarLeft', 1)[0])

    def test_radius_uses_media_bounds(self):
        cell = (UI / 'Cells/ChatMessageCell.java').read_text(encoding='utf8')
        radius = cell.split('if (canChangeRadius) {', 1)[1].split('int nearRad', 1)[0]
        self.assertIn('photoImage.getImageHeight()', radius)
        self.assertIn('photoImage.getImageWidth()', radius)

    def test_conversation_uses_native_header_and_menu(self):
        chat = (UI / 'ChatActivity.java').read_text(encoding='utf8')
        avatar = (UI / 'Components/ChatAvatarContainer.java').read_text(encoding='utf8')
        self.assertTrue('avatarContainer.setIosConversation(' in chat)
        self.assertTrue('UnreadBackBadge' in chat)
        self.assertTrue('IosGlass.' in avatar)
        self.assertTrue('ConversationLayout.titleLeft(' in avatar)
        for action in ('search', 'call', 'video_call'):
            self.assertTrue(f'headerItem.lazilyAddSubItem({action},' in chat, action)
        for line in re.sub(r'/\*.*?\*/', '', chat, flags=re.S).splitlines():
            if line.strip().startswith(('showSearchAsIcon = ', 'showAudioCallAsIcon = ')):
                self.assertTrue('false;' in line or '!isIosConversation()' in line, line)

    def test_messages_keep_native_media_and_adapt_shape(self):
        cell = (UI / 'Cells/ChatMessageCell.java').read_text(encoding='utf8')
        self.assertTrue('ConversationLayout.radius(' in cell)
        for token in ('SharedConfig.bubbleRadius', 'seekBarWaveform', 'reactionsLayoutInBubble', 'photoImage'):
            self.assertTrue(token in cell, token)
        self.assertFalse('new ComposeView(' in cell)

    def test_message_colors_follow_current_theme(self):
        cell = (UI / 'Cells/ChatMessageCell.java').read_text(encoding='utf8')
        self.assertFalse('MIUIX_UI' in cell)
        for token in ('chat_outTimeSelectedText', 'chat_outAudioDurationSelectedText', 'chat_outReplyMediaMessageText'):
            self.assertTrue(token in cell, token)

    def test_composer_uses_existing_record_and_send_actions(self):
        entry = (UI / 'Components/ChatActivityEnterView.java').read_text(encoding='utf8')
        self.assertTrue('IosSlowModePill' in entry)
        self.assertTrue('IosInputGlass' in entry)
        self.assertTrue('recordCircle = new RecordCircle(' in entry)
        self.assertTrue('sendMessage();' in entry.split('sendButton.setOnClickListener', 1)[1][:500])
        self.assertTrue('delegate.onMessageSend(' in entry)

    def test_overflow_actions_are_hidden_and_restored_before_dispatch(self):
        entry = (UI / 'Components/ChatActivityEnterView.java').read_text(encoding='utf8')
        self.assertIn('private void showInputOverflow()', entry)
        self.assertIn('private void measureIosField(', entry)
        overflow = entry.split('private void showInputOverflow()', 1)[1].split('private void restoreOverflowViews()', 1)[0]
        layout = entry.split('private void measureIosField(', 1)[1].split('private int inputButtonSize()', 1)[0]
        self.assertIn('restoreOverflowViews()', overflow)
        self.assertIn('action.performClick()', overflow)
        self.assertIn('hideOverflow(', layout)
        self.assertIn('overflowCompact', layout)

    def test_streaming_stop_keeps_its_own_touch_target(self):
        entry = (UI / 'Components/ChatActivityEnterView.java').read_text(encoding='utf8')
        dispatch = entry.split('sendButtonContainer = new FrameLayout', 1)[1].split('public boolean dispatchHoverEvent', 1)[0]
        self.assertIn('SteamingSendButtonState.STOP', dispatch)
        self.assertIn('sendButtonBlockedByTypingView.dispatchTouchEvent', dispatch)
        self.assertIn('sendButton.cancelLongPress()', entry.split('public void setBlockedByStreaming(', 1)[1][:600])
