import re
from pathlib import Path
from unittest import TestCase

ROOT = Path('TMessagesProj/src/main')
UI = ROOT / 'java/org/telegram/ui'


class ConversationIntegration(TestCase):
    def test_conversation_uses_native_header_and_menu(self):
        chat = (UI / 'ChatActivity.java').read_text(encoding='utf8')
        avatar = (UI / 'Components/ChatAvatarContainer.java').read_text(encoding='utf8')
        self.assertTrue('avatarContainer.setMiuixConversation(' in chat)
        self.assertTrue('ConversationLayout.titleLeft(' in avatar)
        for action in ('search', 'call', 'video_call'):
            self.assertTrue(f'headerItem.lazilyAddSubItem({action},' in chat, action)
        for line in re.sub(r'/\*.*?\*/', '', chat, flags=re.S).splitlines():
            if line.strip().startswith(('showSearchAsIcon = ', 'showAudioCallAsIcon = ')):
                self.assertTrue('false;' in line or '!isMiuixConversation()' in line, line)

    def test_messages_keep_native_media_and_adapt_shape(self):
        cell = (UI / 'Cells/ChatMessageCell.java').read_text(encoding='utf8')
        self.assertTrue('ConversationLayout.radius(' in cell)
        for token in ('SharedConfig.bubbleRadius', 'seekBarWaveform', 'reactionsLayoutInBubble', 'photoImage'):
            self.assertTrue(token in cell, token)
        self.assertFalse('new ComposeView(' in cell)

    def test_both_themes_supply_conversation_colors(self):
        for mode in ('day', 'night'):
            palette = (ROOT / f'assets/miuix{mode}.attheme').read_text().splitlines()
            keys = {line.split('=')[0] for line in palette}
            for direction in ('in', 'out'):
                for part in ('ReplyNameText', 'ReplyLine', 'ReplyMessageText', 'AudioDurationText', 'VoiceSeekbarFill'):
                    self.assertIn(f'chat_{direction}{part}', keys, mode + ' ' + part)

    def test_composer_uses_existing_record_and_send_actions(self):
        entry = (UI / 'Components/ChatActivityEnterView.java').read_text(encoding='utf8')
        self.assertTrue('ConversationLayout.composerMode(' in entry)
        self.assertTrue('recordCircle = new RecordCircle(' in entry)
        self.assertTrue('sendMessage();' in entry.split('sendButton.setOnClickListener', 1)[1][:500])
        self.assertTrue('delegate.onMessageSend(' in entry)
