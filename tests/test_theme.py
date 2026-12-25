import unittest
from pathlib import Path


class ThemeUpload(unittest.TestCase):
    def test_miuix_accent_has_serializable_base(self):
        theme = Path('TMessagesProj/src/main/java/org/telegram/ui/ActionBar/Theme.java').read_text(encoding='utf8')
        mapping = theme.split('TLRPC.BaseTheme getBaseThemeByKey(String key)', 1)[1].split('return null;', 1)[0]
        for mode in ['Day', 'Night']:
            with self.subTest(mode=mode):
                self.assertRegex(mapping, rf'"Miuix {mode}"\.equals\(key\)\) \{{\s+return new TLRPC.TL_baseTheme{mode}\(\);')
