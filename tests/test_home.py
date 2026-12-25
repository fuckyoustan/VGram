from pathlib import Path
from unittest import TestCase
from xml.etree import ElementTree

ROOT = Path('TMessagesProj/src/main')
UI = ROOT / 'java/org/telegram/ui'


class HomeIntegration(TestCase):
    def test_indonesian_and_default_navigation_labels(self):
        for locale, labels in [('values', ('Navigation style', 'Fixed', 'Floating', 'Pinned', 'Recent')),
                               ('values-in', ('Gaya navigasi', 'Tetap', 'Mengambang', 'Disematkan', 'Terbaru'))]:
            with self.subTest(locale=locale):
                strings = ElementTree.parse(ROOT / 'res' / locale / 'strings.xml')
                for key, label in zip(('Navigation', 'Fixed', 'Floating', 'Pinned', 'Recent'), labels):
                    self.assertEqual(strings.findtext(f"string[@name='Vgram{key}']"), label)

    def test_sections_use_pinned_status_from_adapter(self):
        adapter = (UI / 'Adapters/DialogsAdapter.java').read_text(encoding='utf8')
        self.assertTrue('HomeLayout.section(' in adapter)

    def test_header_follows_scroll(self):
        host = (UI / 'DialogsActivity.java').read_text(encoding='utf8')
        self.assertTrue('HomeLayout.expansion(' in host)
