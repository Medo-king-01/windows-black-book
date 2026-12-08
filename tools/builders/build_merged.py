#!/usr/bin/env python3
"""Rebuild data/generated/book.js from the split typed-section sources.

Two committed layers feed the build:

  content/source/sections/*.md   one file per typed section, one metadata comment per
                                 entry. tools/builders/typed_from_files.py parses them
                                 into cards; this build checks the result against
                                 tools/typed/cards.json, the reviewed card table, and
                                 fails on any drift.
  content/typed/*.md             the reviewed card files the reader is served.

The old topic chapters are no longer part of the payload. #/c/<chapter> routes resolve
through the committed 42-entry table in tools/typed/chapter-map.json.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "generated" / "book.js"
SECTIONS = ROOT / "content" / "source" / "sections"
CARDS = ROOT / "tools" / "typed" / "cards.json"
CHAPTER_MAP = ROOT / "tools" / "typed" / "chapter-map.json"
TYPED_DIR = ROOT / "content" / "typed"
PREFIX = "window.BOOK = "
CLI_ORIGIN = "أوامر CLI إضافية مُدمجة من الموسوعة"
COMPARED = ("chapter", "section", "title", "origin", "fields", "langs")


def fail(message: str) -> None:
    raise SystemExit(message)


sys.path.insert(0, str(Path(__file__).resolve().parent))
from typed_cards import build as build_typed  # noqa: E402
from typed_from_files import build as build_cards  # noqa: E402


def main() -> int:
    for path in (OUT, CARDS, CHAPTER_MAP):
        if not path.is_file():
            fail(f"ملف مفقود قبل البناء: {path.relative_to(ROOT)}")
    if not any(SECTIONS.glob("*.md")):
        fail("لا توجد ملفات أقسام في content/source/sections.")

    raw = OUT.read_text(encoding="utf-8").strip()
    if not raw.startswith(PREFIX):
        fail("تنسيق data/generated/book.js غير متوقع.")
    book = json.loads(raw[len(PREFIX):].removesuffix(";"))

    # The split files are the source of truth; the reviewed card table must still match
    # them field by field, so a hand edit on either side stops the build.
    from_files = {card["id"]: card for card in build_cards()}
    reviewed = {card["id"]: card for card in json.loads(CARDS.read_text(encoding="utf-8"))}
    if set(from_files) != set(reviewed):
        missing = sorted(set(reviewed) - set(from_files))[:5]
        extra = sorted(set(from_files) - set(reviewed))[:5]
        fail(f"البطاقات المستخرجة من الملفات لا تطابق tools/typed/cards.json: ناقص {missing} زائد {extra}")
    for card_id, card in reviewed.items():
        mine = from_files[card_id]
        for key in COMPARED:
            if mine[key] != card[key]:
                fail(f"انحراف في البطاقة {card_id} عند الحقل {key}")

    for key in ("chapters", "groups", "stats"):
        book.pop(key, None)

    book["typed"] = build_typed(TYPED_DIR)
    typed = book["typed"]
    section_ids = {section["id"] for section in typed["sections"]}
    if len(typed["sections"]) != 12:
        fail(f"عدد الأقسام النوعية {len(typed['sections'])} لا يساوي 12.")

    # Home-page counters read the card files themselves: code fences and reference tables.
    typed_md = "".join(path.read_text(encoding="utf-8") for path in sorted(TYPED_DIR.glob("[0-9]*.md")))
    typed["stats"]["code"] = typed_md.count("```") // 2
    typed["stats"]["tables"] = len(re.findall(r"^\|[-: |]+\|$", typed_md, flags=re.M))

    chapter_map = json.loads(CHAPTER_MAP.read_text(encoding="utf-8"))
    if len(chapter_map) != 42:
        fail(f"جدول تحويل الفصول يحوي {len(chapter_map)} مدخلاً بدل 42.")
    broken = {key: value for key, value in chapter_map.items() if value and value not in section_ids}
    if broken:
        fail(f"جدول تحويل الفصول يشير إلى أقسام غير موجودة: {broken}")
    typed["chapterMap"] = chapter_map

    cli_cards = sum(1 for card in reviewed.values() if CLI_ORIGIN in card["origin"])
    if cli_cards == 0:
        fail("فشل التحقق: لم تُعثر على بطاقات CLI مدمجة.")
    book["meta"]["cliCards"] = cli_cards

    for decision in book["decisions"]:
        for target in decision["to"]:
            if target["c"] not in chapter_map:
                fail(f"خريطة القرار تشير إلى فصل غير معروف: {target['c']}")

    for key, value in (("meta", book.get("meta")), ("typed", typed), ("decisions", book.get("decisions"))):
        if not value:
            fail(f"حقل {key} فارغ في بيانات الكتاب.")
    if any(key in book for key in ("chapters", "groups", "stats")):
        fail("بقيت بيانات فصول في الكتاب بعد إسقاطها.")

    OUT.write_text(PREFIX + json.dumps(book, ensure_ascii=False, separators=(",", ":")) + ";\n",
                   encoding="utf-8")
    print(f"Updated {OUT.relative_to(ROOT)}: {len(typed['sections'])} typed sections; "
          f"{typed['stats']['cards']} cards; {typed['stats']['emptyFields']} empty fields; "
          f"{cli_cards} CLI cards; {len(chapter_map)} chapter routes redirected")
    return 0


if __name__ == "__main__":
    sys.exit(main())
