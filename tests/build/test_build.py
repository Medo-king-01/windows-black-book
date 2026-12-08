"""Integrity tests for the split source files and the generated reader data.

The single Markdown source is gone. content/source/sections/*.md hold the book text,
one file per typed section and one metadata comment per entry, and the build turns them
into cards, checks them against tools/typed/cards.json, and writes
data/generated/book.js with the typed payload only (no topic chapters).
"""
import json
import re
import sys
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "generated" / "book.js"
SECTIONS = ROOT / "content" / "source" / "sections"
CARDS = ROOT / "tools" / "typed" / "cards.json"
CHAPTER_MAP = ROOT / "tools" / "typed" / "chapter-map.json"
MAX_LINES = 1500

sys.path.insert(0, str(ROOT / "tools" / "builders"))
sys.path.insert(0, str(ROOT / "tools" / "typed"))
from convert_section import norm_tokens  # noqa: E402
from typed_from_files import build as build_cards  # noqa: E402

ENTRY_RE = re.compile(r"^<!-- entry: ([^|]+)\|(\d+)\|(\d+) lines: (\d+)-(\d+) origin: (.*) -->$")


def load_book():
    text = DATA.read_text(encoding="utf-8")
    return json.loads(text[text.index("{"):text.rindex(";")])


def section_files():
    return sorted(SECTIONS.glob("*.md"))


def source_entries():
    return {card["id"]: card for card in build_cards()}


class SplitSourceTests(unittest.TestCase):
    def test_every_section_file_is_small_and_headed(self):
        files = section_files()
        self.assertGreaterEqual(len(files), 12)
        for path in files:
            lines = path.read_text(encoding="utf-8").splitlines()
            self.assertTrue(lines[0].startswith("<!-- typed-section: "), path.name)
            self.assertLessEqual(len(lines), MAX_LINES, f"{path.name} has {len(lines)} lines")

    def test_one_metadata_comment_per_entry_and_none_orphaned(self):
        metas = []
        for path in section_files():
            lines = path.read_text(encoding="utf-8").splitlines()
            for index, line in enumerate(lines):
                if line.startswith("<!-- entry: "):
                    metas.append(line)
                    following = next((l for l in lines[index + 1:] if l.strip()), "")
                    self.assertTrue(following.startswith("#"), f"{path.name}: metadata without a heading")
        self.assertEqual(len(metas), 418)
        self.assertEqual(len(set(metas)), 418)

    def test_entry_metadata_matches_the_card_table(self):
        reviewed = {card["id"]: card for card in json.loads(CARDS.read_text(encoding="utf-8"))}
        entries = source_entries()
        self.assertEqual(set(entries), set(reviewed))
        for card_id, card in reviewed.items():
            mine = entries[card_id]
            self.assertEqual(mine["title"], card["title"], card_id)
            self.assertEqual(mine["origin"], card["origin"], card_id)
            self.assertEqual(mine["fields"], card["fields"], card_id)

    def test_split_text_holds_the_same_tokens_as_the_card_table(self):
        entries = source_entries()
        reviewed = json.loads(CARDS.read_text(encoding="utf-8"))
        split_tokens = Counter()
        for card in entries.values():
            split_tokens += norm_tokens(card["source_text"])
        card_tokens = Counter()
        for card in reviewed:
            card_tokens += norm_tokens(card["source_text"])
        self.assertEqual(split_tokens, card_tokens)
        self.assertGreater(sum(split_tokens.values()), 10000)


class GeneratedBookTests(unittest.TestCase):
    def test_generated_data_exists(self):
        self.assertTrue(DATA.is_file())

    def test_payload_carries_typed_sections_only(self):
        book = load_book()
        self.assertEqual(set(book), {"meta", "decisions", "typed"})
        self.assertEqual(len(book["typed"]["sections"]), 12)

    def test_chapter_routes_all_resolve_to_a_typed_section(self):
        book = load_book()
        chapter_map = book["typed"]["chapterMap"]
        self.assertEqual(len(chapter_map), 42)
        self.assertEqual(chapter_map, json.loads(CHAPTER_MAP.read_text(encoding="utf-8")))
        section_ids = {section["id"] for section in book["typed"]["sections"]}
        for key, section_id in chapter_map.items():
            if key == "outro":
                self.assertEqual(section_id, "", "the closing note maps to the typed index")
                continue
            self.assertIn(section_id, section_ids, key)

    def test_decision_routes_exist(self):
        book = load_book()
        chapter_map = book["typed"]["chapterMap"]
        for decision in book["decisions"]:
            self.assertTrue(decision["to"])
            for target in decision["to"]:
                self.assertIn(target["c"], chapter_map)

    def test_cli_additions_are_present_and_searchable(self):
        book = load_book()
        corpus = "\n".join(
            card["title"] + " " + card.get("simple", "") + " " + " ".join(field["text"] for field in card["fields"])
            for section in book["typed"]["sections"]
            for card in section["cards"]
        ).lower()
        for command in ["Get-NetTCPConnection", "Get-LocalUser", "CHKDSK", "ripgrep", "WMI Event Subscriptions"]:
            self.assertIn(command.lower(), corpus)
        self.assertEqual(book["meta"]["version"], "5.1")
        self.assertEqual(book["meta"]["cliCards"], 109)

    def test_intro_duplicate_summary_table_is_removed(self):
        source = "\n".join(path.read_text(encoding="utf-8") for path in section_files())
        self.assertNotIn("جدول ملخص — الإعدادات المتوازنة الآمنة", source)
        refs = next(section for section in load_book()["typed"]["sections"] if section["id"] == "refs")
        self.assertTrue(refs["cards"])

    def test_home_safety_checklist_is_conditional_not_a_blanket_gate(self):
        checklist = " ".join(load_book()["meta"]["checklist"])
        self.assertIn("نسخة احتياطية", checklist)
        self.assertIn("صلاحيات المسؤول فقط", checklist)
        self.assertNotIn("إنشاء نقطة استعادة نظام", checklist)
        self.assertNotIn("إغلاق جميع البرامج المفتوحة", checklist)
        self.assertNotIn("الحصول على صلاحيات المسؤول", checklist)
        source = "\n".join(path.read_text(encoding="utf-8") for path in section_files())
        self.assertIn("هذه قائمة تحقق وليست شرطاً لكل قراءة أو تشخيص", source)

    def test_build_is_idempotent(self):
        import subprocess
        before = DATA.read_bytes()
        subprocess.run([sys.executable, str(ROOT / "tools" / "build.py")], check=True,
                       cwd=str(ROOT), stdout=subprocess.DEVNULL)
        self.assertEqual(before, DATA.read_bytes())


if __name__ == "__main__":
    unittest.main()
