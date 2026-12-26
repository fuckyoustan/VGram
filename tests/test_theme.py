from pathlib import Path
from unittest import TestCase


class Themes(TestCase):
    def test_migrates_before_selection(self):
        code = Path('TMessagesProj/src/main/java/org/telegram/ui/ActionBar/Theme.java').read_text(encoding='utf8')
        self.assertIn('migrateLegacyThemes(preferences, themeConfig);', code[:code.index('String theme = preferences.getString("theme", null);')][-2500:])
        self.assertNotIn('registerMiuix(', code)
        self.assertIn('ThemeMigration.migrate(', code)
        self.assertIn('new OverrideWallpaperInfo(', code)
        for key in ('Day', 'Night'):
            mapping = code.split('TLRPC.BaseTheme getBaseThemeByKey(String key)', 1)[1].split('return null;', 1)[0]
            self.assertIn(f'new TLRPC.TL_baseTheme{key}()', mapping)
