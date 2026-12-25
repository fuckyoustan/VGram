import re
import unittest
from pathlib import Path

ROOT = Path('TMessagesProj/src/main/java/org/telegram/messenger')


class PushIntegration(unittest.TestCase):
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
        self.assertIn('!TextUtils.isEmpty(SharedConfig.pushString)', unregister)
        self.assertIn('PushHealth.INSTANCE.clear(currentAccount)', source)
