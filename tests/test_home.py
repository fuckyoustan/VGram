from pathlib import Path
from unittest import TestCase
from xml.etree import ElementTree

ROOT = Path('TMessagesProj/src/main')
UI = ROOT / 'java/org/telegram/ui'


class HomeIntegration(TestCase):
    def test_contacts_header_can_use_free_space_opposite_actions(self):
        contacts = (UI / 'ContactsActivity.java').read_text(encoding='utf8')
        bar = (UI / 'ActionBar/SimpleActionBar.java').read_text(encoding='utf8')
        self.assertTrue('simpleActionBar.setFitTitleBesideMenu(' in contacts)
        self.assertTrue('HomeLayout.titleInset(' in bar)

    def test_contacts_import_uses_visible_action(self):
        host = (UI / 'DialogsActivity.java').read_text(encoding='utf8')
        start = host.split('id == NotificationCenter.forceImportContactsStart)', 1)[1].split('} else if', 1)[0]
        done = host.split('id == NotificationCenter.contactsDidLoad)', 1)[1].split('} else if', 1)[0]
        self.assertIn('setContactsImportProgress(true)', start)
        self.assertIn('setContactsImportProgress(false)', done)
        self.assertTrue('composeItem.addView(composeProgress' in host)

    def test_main_headers_share_the_existing_create_actions(self):
        chats = (UI / 'DialogsActivity.java').read_text(encoding='utf8')
        contacts = (UI / 'ContactsActivity.java').read_text(encoding='utf8')
        self.assertTrue('composeItem.setContentDescription(getString(R.string.NewMessageTitle))' in chats)
        self.assertTrue('composeItem.setOnClickListener' in chats)
        self.assertTrue('setAnimatedVisibility(composeItem,' in chats)
        self.assertTrue('if (!isMiuixHome())' in chats.split('floatingButton3 = new FragmentFloatingButton', 1)[1].split('contentView.addView(floatingButton3', 1)[0])
        self.assertTrue('menu.addItem(add_contact,' in contacts)
        self.assertGreaterEqual(contacts.count('openNewContact()'), 3)

    def test_self_edit_and_settings_groups(self):
        profile = (UI / 'ProfileActivity.java').read_text(encoding='utf8')
        settings = (UI / 'SettingsActivity.java').read_text(encoding='utf8')
        self.assertTrue('if (!useProfileHeaderEdit())' in profile)
        groups = settings.split('SettingCell.Factory.of(1,', 1)[1].split('SettingCell.Factory.of(10,', 1)[0]
        self.assertGreaterEqual(groups.count('UItem.asShadow(null)'), 2)
        for item in (2, 3, 5, 6, 7, 8, 9):
            self.assertEqual(groups.count(f'SettingCell.Factory.of({item},'), 1)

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

    def test_search_actions_have_accessible_targets_and_translations(self):
        self.assertGreaterEqual(self.home_dp('search_target'), 48)
        for locale in ('values', 'values-in'):
            strings = ElementTree.parse(ROOT / 'res' / locale / 'strings.xml')
            actions = [strings.findtext(f"string[@name='Vgram{key}']")
                       for key in ('CloseSearch', 'ClearFilters', 'EndSelection')]
            self.assertTrue(all(actions))
            self.assertEqual(len(set(actions)), 3)

    def test_stories_and_forum_use_measured_state(self):
        host = (UI / 'DialogsActivity.java').read_text(encoding='utf8')
        cell = (UI / 'Cells/DialogCell.java').read_text(encoding='utf8')
        self.assertTrue('HomeLayout.storiesHeaderAlpha(' in host)
        self.assertTrue('HomeLayout.forumPreviewTop(' in cell)

    def test_home_search_keeps_opaque_surface_without_blur(self):
        field = (UI / 'Components/FragmentSearchField.java').read_text(encoding='utf8')
        fade = field.split('void setBlurredBackgroundVisibility(', 1)[1].split('bg.setAlpha', 1)[0]
        self.assertIn('homeStyle', fade)

    def test_forum_transition_draws_group_headings(self):
        host = (UI / 'DialogsActivity.java').read_text(encoding='utf8')
        transition = host.split('float scrollOffset = rightFragmentTransitionIsOpen', 1)[1].split('updateDialogsOnNextDraw = false', 1)[0]
        self.assertEqual(transition.count('drawHomeHeading('), 2)

    def test_unread_badge_exposes_localized_chat_count(self):
        host = (UI / 'MainTabsActivity.java').read_text(encoding='utf8')
        unread = host.split('void checkUnreadCount(', 1)[1].split('public boolean openContactsSelector', 1)[0]
        self.assertIn('AccDescrUnreadCount', unread)
