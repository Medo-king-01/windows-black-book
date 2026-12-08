import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class Assets(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "script" and attrs.get("src"):
            self.paths.append(attrs["src"])
        elif tag == "link" and attrs.get("href") and attrs.get("rel") == "stylesheet":
            self.paths.append(attrs["href"])


class SiteStructureTests(unittest.TestCase):
    def test_local_entry_assets_exist(self):
        parser = Assets()
        parser.feed((ROOT / "index.html").read_text(encoding="utf-8"))
        for url in parser.paths:
            self.assertFalse(url.startswith(("http:", "https:")), url)
            self.assertTrue((ROOT / url).is_file(), f"missing asset: {url}")

    def test_module_imports_resolve(self):
        for module in (ROOT / "src").rglob("*.js"):
            source = module.read_text(encoding="utf-8")
            for relative in re.findall(r"from\s+['\"](\.[^'\"]+)['\"]", source):
                self.assertTrue((module.parent / relative).resolve().is_file(), f"{module}: {relative}")

    def test_css_imports_resolve(self):
        main = (ROOT / "styles" / "main.css").read_text(encoding="utf-8")
        for relative in re.findall(r'@import url\(["\'](.*?)["\']\)', main):
            self.assertTrue((ROOT / "styles" / relative).is_file(), relative)


if __name__ == "__main__":
    unittest.main()
