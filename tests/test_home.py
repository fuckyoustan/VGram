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

    def test_restore_anchors_include_the_heading_margin(self):
        host = (UI / 'DialogsActivity.java').read_text(encoding='utf8')
        for start, end in [('Runnable saveScrollPositionRunnable', 'Runnable updateListRunnable'),
                           ('int pos = parentPage.layoutManager.findFirstVisibleItemPosition()', 'top - lastListPadding')]:
            with self.subTest(start=start):
                restore = host.split(start, 1)[1].split(end, 1)[0]
                self.assertIn('rowTop(', restore)
                self.assertNotRegex(restore, r'(?:offset|top) = (?:view|child|holder.itemView)\.getTop\(')

    def home_dp(self, name):
        path = ROOT / 'res/values/vgram_home.xml'
        self.assertTrue(path.exists(), 'Missing VGram home dimensions')
        value = ElementTree.parse(path).findtext(f"dimen[@name='vgram_{name}']")
        self.assertIsNotNone(value, name)
        return float(value.removesuffix('dp'))

    def test_folder_targets_fit_existing_header(self):
        target = self.home_dp('folder_target')
        self.assertGreaterEqual(target, 48)
        self.assertEqual(target + 2 * self.home_dp('folder_padding'), 50)

    def test_navigation_has_space_below_icon_for_double_size_labels(self):
        label_top = self.home_dp('navigation_label_top')
        self.assertGreaterEqual(label_top, 28)
        self.assertGreaterEqual(64 - 2 * self.home_dp('navigation_padding') - label_top, 30)
