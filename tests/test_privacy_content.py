"""Regression checks for privacy reading pages and their source text."""
from pathlib import Path
import unittest

from tools.validate import validate_privacy


class PrivacyContentTests(unittest.TestCase):
    path = Path('docs/example/zh-CN/privacy-policy.md')
    source = '# 隐私政策\n\n## 数据\n\n当前游戏状态：本地保存。'

    def test_game_state_is_not_publication_status(self):
        validate_privacy(self.path, self.source, [])

    def test_publication_fields(self):
        for field in ('状态：待发布草案', '版本：1.0.0', '更新日期：2026-12-21', '生效日期：待确认'):
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate_privacy(self.path, self.source + '\n' + field, [])

    def test_language_and_checklist_links(self):
        for link in ('../en/privacy-policy.html', '../publication-notes.html',
                     'https://example.org/en/page', 'https://example.org/?lang=ru'):
            with self.subTest(link=link), self.assertRaises(ValueError):
                validate_privacy(self.path, self.source, [link])

    def test_html_navigation(self):
        for extra in ('<nav></nav>', '<link hreflang="en">', '<aside>Draft</aside>'):
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                validate_privacy(self.path.with_suffix('.html'), extra + '<h1>Policy</h1><h2>Data</h2>', [])
