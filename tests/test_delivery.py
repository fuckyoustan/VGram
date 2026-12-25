import unittest
from pathlib import Path
from xml.etree import ElementTree

from Tools.send_apk import delivery_chat, destination, transport, verify_response
from Tools.release_guard import check_release


class DeliveryTest(unittest.TestCase):
    def test_candidate_requires_private_destination(self):
        self.assertEqual(delivery_chat('candidate', '123', '456'), 456)
        for invalid in ('', '@channel', '123'):
            with self.assertRaises(ValueError):
                delivery_chat('candidate', '123', invalid)
        self.assertEqual(delivery_chat('test', '123', ''), 123)

    def test_release_must_match_tag_and_be_new(self):
        tag = 'v13.4.6'
        check_release(tag, 'abc', {}, [])
        check_release(tag, 'abc', {'refs/tags/v13.4.6': 'abc'}, [])
        check_release(tag, 'abc', {'refs/tags/v13.4.6': 'def', 'refs/tags/v13.4.6^{}': 'abc'}, [])
        with self.assertRaises(ValueError):
            check_release(tag, 'abc', {'refs/tags/v13.4.6': 'def'}, [])
        with self.assertRaises(ValueError):
            check_release(tag, 'abc', {}, [tag])

    def test_launcher_labels(self):
        res = Path('TMessagesProj/src/main/res')
        for file in res.glob('values*/strings.xml'):
            with self.subTest(file=file):
                strings = ElementTree.parse(file)
                for key, label in [('AppName', 'VGram'), ('AppNameBeta', 'VGram Beta')]:
                    node = strings.find(f"string[@name='{key}']")
                    if file.parent.name == 'values' or node is not None:
                        self.assertEqual(strings.findtext(f"string[@name='{key}']"), label)

    def test_large_apk_stays_whole(self):
        self.assertEqual(transport(50_000_000), 'bot-api')
        self.assertEqual(transport(50_000_001), 'mtproto')
        with self.assertRaises(ValueError):
            transport(0)

    def test_destination(self):
        self.assertEqual(destination(' 123 '), 123)
        self.assertEqual(destination('-1001234567890'), -1001234567890)
        self.assertEqual(destination('@vgram_test'), '@vgram_test')
        for invalid in ('', '0', 'https://t.me/example', '123,456'):
            with self.assertRaises(ValueError):
                destination(invalid)

    def test_document_confirmation(self):
        verify_response({'ok': True, 'result': {'document': {'file_size': 42}}}, 42)
        for response in ({'ok': False}, {'ok': True}, {'ok': True, 'result': {'document': {'file_size': 41}}}):
            with self.assertRaises(RuntimeError):
                verify_response(response, 42)
