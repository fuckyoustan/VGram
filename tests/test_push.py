import re
import unittest
from pathlib import Path

ROOT = Path('TMessagesProj/src/main/java/org/telegram/messenger')


class PushIntegration(unittest.TestCase):
    def test_notification_privacy(self):
        source = (ROOT / 'NotificationsController.java').read_text(encoding='utf8')
        calls = re.findall(r'FileLog\.\w+\((.*)\);', source)
        for call in calls:
            self.assertNotRegex(call, r'(?i)\b(dialog_?id|did|mid|openedDialogId|selfUserId|encryptedChat\w*|messageObject|channelId|topicId)\b')

    def test_duplicate_fcm_preserves_popup_for_sync_only(self):
        source = (ROOT / 'NotificationsController.java').read_text(encoding='utf8')
        branch = source.split('if (oldMessageObject.isFcmMessage()) {', 1)[1].split('if (isFcm && (edited', 1)[0]
        self.assertRegex(branch, r'if \(!isFcm\) \{\s+popup = addToPopupMessages\(')
        self.assertIn('fcmRandomMessagesDict.put(randomId, messageObject)', branch)

    def test_confirmed_token_retained_until_success(self):
        listener = (ROOT / 'PushListenerController.java').read_text(encoding='utf8')
        self.assertNotIn('userConfig.registeredForPush = false', listener)
        controller = (ROOT / 'MessagesController.java').read_text(encoding='utf8')
        self.assertIn('registerForPush(SharedConfig.pushType, SharedConfig.pushString, true)', controller)
        self.assertIn('if (registered) {', controller.split('boolean registered = response instanceof TLRPC.TL_boolTrue;', 1)[1][:400])

    def test_invalid_oauth_does_not_block_next_push(self):
        controller = (ROOT / 'PushListenerController.java').read_text(encoding='utf8')
        oauth = controller.split('case "OAUTH_REQUEST":', 1)[1].split('NotificationsController.getInstance', 1)[0]
        self.assertEqual(oauth.count('return;'), 3)
        self.assertEqual(oauth.count('countDownLatch.countDown();'), 3)

    def test_single_delivery_path(self):
        service = (ROOT / 'GcmPushListenerService.java').read_text(encoding='utf8')
        self.assertEqual(service.count('processRemoteMessage('), 1)
        self.assertEqual(service.count('isFirebaseActive()'), 2)
        self.assertNotIn('FileLog.', service)

    def test_no_payload_in_logs(self):
        controller = (ROOT / 'PushListenerController.java').read_text(encoding='utf8')
        for call in re.findall(r'FileLog\.\w+\((.*)\);', controller):
            self.assertNotRegex(call, r'pushAuthKey|PushString|jsonString|dialog_id|dialogId|loc_key|\btoken\b|^e$')
        logger = (ROOT / 'FileLog.java').read_text(encoding='utf8')
        for request in ['registerDevice', 'unregisterDevice']:
            self.assertIn('request instanceof TL_account.' + request, logger)

    def test_logout(self):
        source = (ROOT / 'MessagesController.java').read_text(encoding='utf8')
        unregister = source.split('void unregistedPush()', 1)[1].split('void performLogout', 1)[0]
        self.assertIn('req.token = confirmed.token', unregister)
        self.assertIn('req.token_type = confirmed.provider', unregister)
        self.assertIn('PushHealth.INSTANCE.clear(currentAccount)', source)
