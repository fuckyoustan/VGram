from unittest import TestCase
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path('TMessagesProj/src/main')
UI = ROOT / 'java/org/telegram/ui'


class Glass(TestCase):
    def test_live_controls(self):
        self.assertTrue('GlassSettingsActivity' in (UI / 'ThemeActivity.java').read_text(encoding='utf8'))
        settings = (UI / 'GlassSettingsActivity.java').read_text(encoding='utf8')
        for name in ('IosGlass.reset()', 'IosGlass.update(', 'invalidate()'):
            self.assertTrue(name in settings, name)
        for locale in ('values', 'values-in'):
            strings = ElementTree.parse(ROOT / 'res' / locale / 'strings.xml')
            for key in ('Angle', 'Intensity', 'Tint', 'Blur', 'Transparency', 'Glare', 'MenuBlur', 'Reset'):
                self.assertTrue(strings.findtext(f"string[@name='VgramGlass{key}']"), key)

    def test_shader_refraction(self):
        effect = (UI / 'Components/blur3/LiquidGlassEffect.java').read_text(encoding='utf8')
        self.assertTrue('Math.toRadians(' in effect and 'IosGlass.' in effect)
        for suffix in ('', '_arrow'):
            shader = (ROOT / f'res/raw/liquid_glass{suffix}_shader.agsl').read_text()
            self.assertTrue('angle' in shader.lower())
