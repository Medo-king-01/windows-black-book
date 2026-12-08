"""Integrity tests for the type-based sections (content/typed/*.md -> data/generated/book.js).

Contract under test:
  * twelve sections in manifest order, the reference section last;
  * every card starts with "ببساطة" (a plain-language explanation written for this
    edition, not source text) and then carries the nine approved fields in order;
  * the nine fields still hold the book's own words: after subtracting the recorded
    fills, a card contains exactly the source entry's tokens (minus re-labelled labels);
  * every fill is either quoted from the source, taken from a fetched official page, or
    a visible marker ("لا ينطبق — ..." / "غير مذكور في المصدر") - never invented text;
  * the closing note is a page, not a card.
"""
import json
import re
import sys
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "generated" / "book.js"
TYPED = ROOT / "tools" / "typed"
MARKER_PREFIX = "لا ينطبق"
MARKER_SILENT = "غير مذكور في المصدر"
# one reference entry was split into two cards: the router path and the timing table.
SPLIT_PARENT = {"p24-762b": "p24-762"}

sys.path.insert(0, str(TYPED))
import outline  # noqa: E402
from convert_section import LABEL_FIELD, norm_tokens  # noqa: E402
from fill import LEGEND  # noqa: E402

NINE = ["القسم", "نسخة ويندوز", "مستوى الخطر", "المتطلبات", "الخطوات",
        "الأمر أو المسار", "النتيجة المتوقعة", "التراجع", "المصدر"]
FIELDS = ["ببساطة"] + NINE
SECTION_IDS = ["concepts", "settings", "commands", "services", "registry", "shortcuts",
               "apps", "oss", "web", "scripts", "repair", "refs"]


def load_book():
    text = DATA.read_text(encoding="utf-8")
    return json.loads(text[text.index("{"):text.rindex(";")])


def load_fill_audit():
    return {row["id"]: row for row in json.loads((TYPED / "fill-audit.json").read_text(encoding="utf-8"))}


def source_entries():
    _, chapters = outline.parse()
    found = {}
    for chapter in chapters:
        if not chapter["sections"]:
            found[f"{chapter['key']}-{chapter['line']}"] = chapter
            continue
        for section in chapter["sections"]:
            for entry in (section["entries"] or [section]):
                found[f"{chapter['key']}-{entry['line']}"] = entry
    return found


def flat(text):
    return re.sub(r"\s+", " ", text or "").strip()


LABEL_TOKENS = Counter()
for label in LABEL_FIELD:
    LABEL_TOKENS += norm_tokens(label)


class TypedSectionTests(unittest.TestCase):
    def setUp(self):
        self.book = load_book()
        self.typed = self.book["typed"]
        self.audit = load_fill_audit()

    def cards(self):
        for section in self.typed["sections"]:
            for card in section["cards"]:
                yield section, card

    def test_twelve_sections_in_manifest_order(self):
        self.assertEqual([s["id"] for s in self.typed["sections"]], SECTION_IDS)
        self.assertEqual(len(self.typed["sections"]), 12)
        self.assertTrue(all(s["converted"] for s in self.typed["sections"]),
                        "every section must carry cards")

    def test_every_section_has_a_plain_language_line(self):
        for section in self.typed["sections"]:
            self.assertTrue(section["simple"].strip(), f"{section['id']} has no ببساطة line")
            self.assertNotEqual(section["simple"], section["desc"], f"{section['id']} still shows the technical desc")

    def test_every_card_starts_with_babasata_then_the_nine_fields(self):
        total = 0
        for _section, card in self.cards():
            names = [f["name"] for f in card["fields"]]
            self.assertEqual(names, FIELDS, f"{card['id']} field order")
            self.assertNotIn("الوقت", names)
            self.assertEqual(len(names), 10)
            self.assertTrue(card["simple"].strip(), f"{card['id']} has no ببساطة text")
            lines = [line for line in card["simple"].split("\n") if line.strip()]
            self.assertEqual(len(lines), 2, f"{card['id']} ببساطة must be two lines")
            total += 1
        self.assertEqual(total, self.typed["stats"]["cards"])
        self.assertEqual(self.typed["stats"]["simple"], total)

    def test_babasata_is_not_passed_off_as_source_text(self):
        """The explanation lives outside the nine fields, so the verbatim proof still holds."""
        for _section, card in self.cards():
            nine = [f["text"] for f in card["fields"] if f["name"] != "ببساطة"]
            self.assertNotIn(card["simple"], "\n".join(nine), f"{card['id']} duplicated ببساطة into a source field")

    def test_source_text_is_unchanged_after_the_fills(self):
        entries = source_entries()
        all_cards = {card["id"]: card for _s, card in self.cards()}
        checked = 0
        for _section, card in self.cards():
            if card["id"] in SPLIT_PARENT:
                continue  # checked together with its parent entry
            entry = entries.get(card["id"])
            self.assertIsNotNone(entry, f"card {card['id']} has no matching source entry")
            source = norm_tokens(entry["text"])
            card_tokens = Counter()
            ids = [card["id"]] + [cid for cid, parent in SPLIT_PARENT.items() if parent == card["id"]]
            for cid in ids:
                for field in all_cards[cid]["fields"]:
                    if field["name"] in ("القسم", "ببساطة"):
                        continue
                    card_tokens += norm_tokens(field["text"])
                for fill in self.audit[cid]["fills"].values():
                    card_tokens -= norm_tokens(fill["value"])
            invented = +card_tokens - source
            self.assertFalse(invented, f"{card['id']} has text that is neither source nor a recorded fill: "
                                       f"{list(invented.elements())[:8]}")
            dropped = source - card_tokens
            unexplained = dropped - LABEL_TOKENS
            self.assertFalse(unexplained, f"{card['id']} dropped source text: {list(unexplained.elements())[:8]}")
            checked += 1
        self.assertGreater(checked, 400)

    def test_fills_are_quoted_or_marked_never_invented(self):
        entries = source_entries()
        verified = json.loads((TYPED / "verified.json").read_text(encoding="utf-8"))
        allowed_doc = set()
        for rec in verified.values():
            allowed_doc.add(rec["source"])
            if rec.get("windows"):
                allowed_doc.add(rec["windows"])
        for _section, card in self.cards():
            entry = entries.get(card["id"]) or entries.get(card["id"][:-1])
            source_flat = flat(entry["text"]) if entry else ""
            for field, fill in self.audit[card["id"]]["fills"].items():
                value = fill["value"]
                bucket = fill["bucket"]
                self.assertIn(bucket, ("text", "doc", "type", "na", "unk"), f"{card['id']}.{field}")
                if bucket == "text":
                    # a quote must appear in the entry, or be the book's own legend line for a
                    # marker the entry carries, or that line plus the source's own wording
                    parts = [p.strip() for p in flat(value).split("، ") if p.strip()]
                    quoted = flat(value)[:40] in source_flat or all(p[:30] in source_flat for p in parts)
                    legend = flat(value) in LEGEND.values()
                    prefixed = flat(value).split(" — ")[0] in source_flat
                    self.assertTrue(quoted or legend or prefixed,
                                    f"{card['id']}.{field} quotes text that is not in the source: {value[:50]}")
                elif bucket == "doc":
                    self.assertIn(value, allowed_doc, f"{card['id']}.{field} uses an unverified reference")
                elif bucket in ("na", "unk"):
                    self.assertTrue(value.startswith(MARKER_PREFIX) or value == MARKER_SILENT,
                                    f"{card['id']}.{field} marker is not a marker: {value[:40]}")

    def test_markers_are_visible_and_counted_as_empty(self):
        counted = 0
        for _section, card in self.cards():
            for field in card["fields"]:
                if field["marker"]:
                    self.assertTrue(field["text"].startswith(MARKER_PREFIX) or field["text"] == MARKER_SILENT)
                    self.assertTrue(field["empty"], "a marker is not content")
                    counted += 1
                elif field["empty"]:
                    self.assertEqual(field["text"], "")
                    self.assertEqual(field["html"], "")
        self.assertEqual(counted, self.typed["stats"]["markers"])

    def test_reference_section_holds_maps_maintenance_and_sources(self):
        refs = next(s for s in self.typed["sections"] if s["id"] == "refs")
        titles = [c["title"] for c in refs["cards"]]
        self.assertEqual(len(refs["cards"]), 10)
        routers = [c for c in refs["cards"] if c["kind"] == "router"]
        self.assertEqual(len(routers), 6, "the six decision paths are router cards")
        self.assertTrue(any("جدول الصيانة" in t for t in titles))
        self.assertTrue(any("جدول التقدير الزمني" in t for t in titles))
        self.assertTrue(any("وثائق Microsoft" in t for t in titles))
        self.assertTrue(any("مصادر إضافية" in t for t in titles))
        for card in refs["cards"]:
            self.assertTrue(card["simple"].strip(), f"{card['id']} router/ref card needs ببساطة")

    def test_closing_note_is_a_page_not_a_card(self):
        pages = self.typed["pages"]
        self.assertEqual([p["id"] for p in pages], ["end"])
        self.assertIn("خاتمة", pages[0]["title"])
        self.assertTrue(pages[0]["html"].strip())
        for _section, card in self.cards():
            self.assertNotIn(card["id"], ("outro-0",))
            self.assertNotEqual(card["title"].strip(), "خاتمة الكتاب")

    def test_navigation_surfaces_typed_sections_only(self):
        """Sidebar and home show the typed sections; topic chapters keep working by direct URL."""
        nav = (ROOT / "src" / "features" / "navigation" / "navigation.js").read_text(encoding="utf-8")
        home = (ROOT / "src" / "app" / "main.js").read_text(encoding="utf-8")
        self.assertNotIn("book.groups.map", nav)
        self.assertNotIn("الفهرس الموضوعي", nav)
        self.assertNotIn("TOPIC INDEX", home)
        self.assertNotIn("الفهرس الموضوعي", home)
        # the chapter data is untouched, so #/c/<chapter> still resolves to real content
        self.assertEqual(len(self.book["groups"]), 10)
        self.assertTrue(all(c["html"].strip() for c in self.book["chapters"].values()))
        self.assertIn("#/c/", home)

    def test_topic_chapters_still_present_beside_typed_sections(self):
        self.assertEqual(len(self.book["chapters"]), 42)
        self.assertEqual(len(self.book["groups"]), 10)
        self.assertTrue(all(chapter["html"].strip() for chapter in self.book["chapters"].values()))


if __name__ == "__main__":
    unittest.main()
