"""Integrity tests for the type-based sections (content/typed/*.md -> data/generated/book.js).

The approved card schema is nine fields, in order, with no time field. Text must move
verbatim: a card may not contain words the source entry does not contain, and every
source word must either appear in a card field or be one of the recognised labels that
the field name replaces.
"""
import json
import re
import sys
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "generated" / "book.js"
SOURCE = ROOT / "content" / "source" / "Windows_Black_Book.md"

sys.path.insert(0, str(ROOT / "tools" / "typed"))
import outline  # noqa: E402
from convert_section import FIELDS, LABEL_FIELD, norm_tokens  # noqa: E402


def load_book():
    text = DATA.read_text(encoding="utf-8")
    return json.loads(text[text.index("{"):text.rindex(";")])


def source_entries():
    _, chapters = outline.parse()
    found = {}
    for chapter in chapters:
        for section in chapter["sections"]:
            for entry in (section["entries"] or [section]):
                found[f"{chapter['key']}-{entry['line']}"] = entry
    return found


LABEL_TOKENS = Counter()
for label in LABEL_FIELD:
    LABEL_TOKENS += norm_tokens(label)


class TypedSectionTests(unittest.TestCase):
    def test_every_approved_section_exists(self):
        book = load_book()
        typed = book["typed"]
        self.assertEqual(len(typed["sections"]), 11)
        self.assertEqual([s["id"] for s in typed["sections"]],
                         ["concepts", "settings", "commands", "services", "registry", "shortcuts",
                          "apps", "oss", "web", "scripts", "repair"])

    def test_cards_use_the_approved_nine_field_schema(self):
        book = load_book()
        for section in book["typed"]["sections"]:
            for card in section["cards"]:
                names = [f["name"] for f in card["fields"]]
                self.assertEqual(names, FIELDS, f"{card['id']} field order")
                self.assertNotIn("الوقت", names, f"{card['id']} must not carry a time field")
                self.assertEqual(len(names), 9)

    def test_no_card_invents_text_and_no_source_text_is_dropped(self):
        book = load_book()
        entries = source_entries()
        checked = 0
        for section in book["typed"]["sections"]:
            for card in section["cards"]:
                entry = entries.get(card["id"])
                self.assertIsNotNone(entry, f"card {card['id']} has no matching source entry")
                source = norm_tokens(entry["text"])
                card_tokens = Counter()
                for field in card["fields"]:
                    if field["name"] != "القسم":
                        card_tokens += norm_tokens(field["text"])
                invented = card_tokens - source
                self.assertFalse(invented, f"{card['id']} contains text absent from the source: "
                                           f"{list(invented.elements())[:8]}")
                dropped = source - card_tokens
                # everything not moved into a field must be a recognised label (re-labeled to the field name)
                unexplained = dropped - LABEL_TOKENS
                self.assertFalse(unexplained, f"{card['id']} dropped source text: "
                                              f"{list(unexplained.elements())[:8]}")
                checked += 1
        self.assertGreater(checked, 0)

    def test_empty_fields_are_reported_not_invented(self):
        book = load_book()
        typed = book["typed"]
        counted = sum(card["empty"] for s in typed["sections"] for card in s["cards"])
        self.assertEqual(counted, typed["stats"]["emptyFields"])
        for section in typed["sections"]:
            for card in section["cards"]:
                for field in card["fields"]:
                    if field["empty"]:
                        self.assertEqual(field["text"], "")
                        self.assertEqual(field["html"], "")

    def test_topic_chapters_still_present_beside_typed_sections(self):
        book = load_book()
        self.assertEqual(len(book["chapters"]), 42)
        self.assertEqual(len(book["groups"]), 10)
        self.assertTrue(all(chapter["html"].strip() for chapter in book["chapters"].values()))


if __name__ == "__main__":
    unittest.main()
