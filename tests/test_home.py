from unittest import TestCase
from pathlib import Path

UI = Path('TMessagesProj/src/main/java/org/telegram/ui')


class HomeIntegration(TestCase):
    def test_tabs_are_interactive_at_visible_endpoint(self):
        tabs = (UI / 'MainTabsActivity.java').read_text(encoding='utf8')
        layout = tabs.split('private void checkUi_tabsPosition()', 1)[1].split('\n    }', 1)[0]
        self.assertIn('tabsView.setClickable(factor >= 1f);', layout)
        self.assertIn('tabsView.setEnabled(factor >= 1f);', layout)

    def test_tab_reselection_keeps_other_tabs_and_badges(self):
        tabs = (UI / 'MainTabsActivity.java').read_text(encoding='utf8')
        for hook in ('HomeLayout.firstFolder(', 'AccDescrUnreadCount', 'HomeLayout.barBottom(', 'IosGlass.'):
            self.assertTrue(hook in tabs, hook)
        self.assertFalse('floatingNavigation' in tabs)

    def test_rows_and_stories_share_geometry(self):
        cell = (UI / 'Cells/DialogCell.java').read_text(encoding='utf8')
        for hook in ('HomeLayout.rowExtra(', 'dp(7)', 'dp(5)', 'dp(61)'):
            self.assertTrue(hook in cell, hook)
        self.assertFalse('drawHomeHeading(' in (UI / 'DialogsActivity.java').read_text(encoding='utf8'))

    def test_single_style(self):
        for path in ('SettingsActivity', 'ContactsActivity', 'ProfileActivity', 'MainTabsActivity', 'DialogsActivity', 'ThemeActivity'):
            code = (UI / (path + '.java')).read_text(encoding='utf8')
            self.assertFalse('MIUIX_UI' in code or 'navigationStyleRow' in code, path)
        self.assertFalse('top.yukonga.miuix' in Path('miuix-ui/build.gradle.kts').read_text())
