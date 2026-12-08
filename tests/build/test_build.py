import json
import re
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "generated" / "book.js"
SOURCE = ROOT / "content" / "source" / "Windows_Black_Book.md"


def load_book():
    text = DATA.read_text(encoding="utf-8")
    return json.loads(text[text.index("{"):text.rindex(";")])


class GeneratedBookTests(unittest.TestCase):
    def test_source_and_generated_data_exist(self):
        self.assertTrue(SOURCE.is_file())
        self.assertTrue(DATA.is_file())

    def test_groups_cover_every_chapter_once(self):
        book = load_book()
        grouped = [key for group in book["groups"] for key in group["chapters"]]
        self.assertEqual(len(grouped), len(set(grouped)))
        self.assertEqual(set(grouped), set(book["chapters"]))

    def test_chapters_and_sections_are_valid(self):
        book = load_book()
        for key, chapter in book["chapters"].items():
            self.assertTrue(chapter["title"].strip(), key)
            self.assertTrue(chapter["html"].strip(), key)
            ids = re.findall(r'\bid="([^"]+)"', chapter["html"])
            self.assertEqual(len(ids), len(set(ids)), f"duplicate heading id in {key}")
            for section in chapter["sections"]:
                self.assertIn(section["id"], ids, f"missing section anchor {section['id']}")

    def test_cli_additions_are_present_and_searchable(self):
        book = load_book()
        corpus = "\n".join(chapter["html"] for chapter in book["chapters"].values())
        for command in ["Get-NetTCPConnection", "Get-LocalUser", "CHKDSK", "ripgrep (rg)", "WMI Event Subscriptions"]:
            self.assertIn(command, corpus)
        self.assertEqual(book["meta"]["version"], "5.1")
        self.assertEqual(book["meta"]["cliCards"], 109)
        self.assertEqual(book["stats"]["chapters"], 42)

    def test_intro_duplicate_summary_table_is_removed(self):
        book = load_book()
        source = SOURCE.read_text(encoding="utf-8")
        self.assertNotIn("جدول ملخص — الإعدادات المتوازنة الآمنة", source)
        self.assertNotIn("جدول ملخص — الإعدادات المتوازنة الآمنة", book["chapters"]["intro"]["html"])
        self.assertIn("intro-s7", [section["id"] for section in book["chapters"]["intro"]["sections"]])
        route = next(d for d in book["decisions"] if d["goal"] == "قياس الأداء")["to"][0]
        self.assertEqual(route["s"], "intro-s7")

    def test_home_safety_checklist_is_conditional_not_a_blanket_gate(self):
        book = load_book()
        checklist = " ".join(book["meta"]["checklist"])
        self.assertIn("نسخة احتياطية", checklist)
        self.assertIn("صلاحيات المسؤول فقط", checklist)
        self.assertNotIn("إنشاء نقطة استعادة نظام", checklist)
        self.assertNotIn("إغلاق جميع البرامج المفتوحة", checklist)
        self.assertNotIn("الحصول على صلاحيات المسؤول", checklist)
        source = SOURCE.read_text(encoding="utf-8")
        self.assertIn("هذه قائمة تحقق وليست شرطاً لكل قراءة أو تشخيص", source)

    def test_decision_routes_exist(self):
        book = load_book()
        for decision in book["decisions"]:
            for target in decision["to"]:
                self.assertIn(target["c"], book["chapters"])
                if target["s"]:
                    self.assertRegex(book["chapters"][target["c"]]["html"],
                                     rf'\bid="{re.escape(target["s"])}"')

    def test_group_and_chapter_order_comes_from_marked_source(self):
        source = SOURCE.read_text(encoding="utf-8").splitlines()
        book = load_book()
        current_group = None
        source_groups = []
        for line in source:
            group = re.fullmatch(r"## .* <!-- book-group:([\w-]+) -->", line.strip())
            if group:
                current_group = {"id": group.group(1), "chapters": []}
                source_groups.append(current_group)
            chapter = re.fullmatch(r"\s*<!-- book-chapter:([\w+-]+) -->\s*", line)
            if chapter:
                self.assertIsNotNone(current_group, "chapter marker must be inside a marked group")
                current_group["chapters"].append(chapter.group(1))
        self.assertEqual(
            [(g["id"], g["chapters"]) for g in book["groups"]],
            [(g["id"], g["chapters"]) for g in source_groups],
        )
        self.assertEqual(sum(len(g["chapters"]) for g in source_groups), 42)

    def test_unedited_chapter_code_and_tables_remain_unchanged(self):
        baseline = ROOT / "tests" / "fixtures" / "pre-edit-baseline.md"
        self.assertTrue(baseline.is_file(), "pre-reorganization source archive is required")
        old_lines = baseline.read_text(encoding="utf-8").splitlines()
        new_lines = SOURCE.read_text(encoding="utf-8").splitlines()
        book = load_book()
        edited = {"intro", "p1", "p2", "p3", "p4", "p5", "p6", "p7", "p8", "p9", "p10", "p11", "p12", "p13", "m13", "p14", "p15", "p16", "p17", "p18", "p19", "p20", "p21", "p22", "p23", "p24", "p25", "p26", "p27", "p28", "p29", "p30", "p31", "p32", "p33", "p34", "appA", "appB", "appC", "appD", "appE", "outro"}

        def extract_old_chapters(lines):
            starts = []
            for key, chapter in book["chapters"].items():
                title = "خاتمة الكتاب" if key == "outro" else chapter["title"]
                matches = [i for i, line in enumerate(lines) if line.strip() == "### " + title]
                self.assertEqual(len(matches), 1, f"baseline title mismatch: {key}")
                starts.append((matches[0], key))
            starts.sort()
            return {key: lines[pos + 1:(starts[i + 1][0] if i + 1 < len(starts) else len(lines))]
                    for i, (pos, key) in enumerate(starts)}

        def extract_new_chapters(lines):
            starts = []
            for i, line in enumerate(lines):
                match = re.fullmatch(r"\s*<!-- book-chapter:([\w+-]+) -->\s*", line)
                if match:
                    starts.append((i, match.group(1)))
            result = {}
            for i, (pos, key) in enumerate(starts):
                end = starts[i + 1][0] if i + 1 < len(starts) else len(lines)
                heading = next(j for j in range(pos + 1, end) if lines[j].startswith("### "))
                result[key] = lines[heading + 1:end]
            return result

        def blocks(lines):
            found, active, block = [], None, []
            for line in lines:
                normalized = re.sub(r"^\s*(?:>\s*)+", "", line)
                match = re.match(r"^\s*(```+|~~~+)(.*)$", normalized)
                if active is None and match:
                    active, block = match.group(1)[0], [normalized]
                elif active is not None:
                    block.append(normalized)
                    if re.match(r"^\s*" + re.escape(active) + r"{3,}\s*$", normalized):
                        found.append("\n".join(block))
                        active, block = None, []
            return Counter(found)

        def tables(lines):
            found, i = [], 0
            while i < len(lines) - 1:
                if "|" in lines[i] and re.match(r"^\s*\|?\s*:?-{3,}", lines[i + 1]):
                    j = i + 2
                    while j < len(lines) and "|" in lines[j] and lines[j].strip():
                        j += 1
                    found.append("\n".join(lines[i:j]))
                    i = j
                else:
                    i += 1
            return Counter(found)

        old_chapters = extract_old_chapters(old_lines)
        new_chapters = extract_new_chapters(new_lines)
        self.assertEqual(set(old_chapters), set(new_chapters))
        for key in set(book["chapters"]) - edited:
            self.assertEqual(blocks(old_chapters[key]), blocks(new_chapters[key]),
                             f"fenced code changed without editorial review in {key}")
            self.assertEqual(tables(old_chapters[key]), tables(new_chapters[key]),
                             f"table changed without editorial review in {key}")

        # The conflict matrix was deliberately fact-checked, but every topic row remains.
        def topics(lines):
            matrix = next(table for table in tables(lines) if table.startswith("| التعديل الأول |"))
            return Counter(row.split("|", 2)[1].strip() for row in matrix.splitlines()[2:]
                           if row.strip().startswith("|"))
        old_topics, new_topics = topics(old_chapters["p25"]), topics(new_chapters["p25"])
        old_topics["**تعطيل SysMain** (ت.5 / 8.1)"] -= 2
        old_topics["**SysMain** (ت.5 / 8.1)"] += 2
        old_topics["**Spectre/Meltdown** (10.5)"] -= 1
        old_topics["**Spectre/Meltdown** (10.6)"] += 1
        self.assertEqual(+old_topics, +new_topics, "each pre-existing conflict topic must remain represented")

        # Counts expose intentional removals of stale procedures/claims for review.
        self.assertEqual(sum(len(blocks(lines)) for lines in new_chapters.values()), 276)  # fenced blocks; builder also counts two indented code blocks

    def test_reorganized_parts_render_no_source_markers(self):
        book = load_book()
        self.assertEqual(len(book["groups"]), 10)
        for chapter in book["chapters"].values():
            self.assertNotIn("book-group:", chapter["html"])
            self.assertNotIn("book-chapter:", chapter["html"])
        self.assertEqual(book["stats"]["chapters"], 42)
        self.assertEqual(book["stats"]["code"], 278)
        # The duplicate intro summary table and one categorical software blacklist table were removed.
        self.assertEqual(book["stats"]["tables"], 148)


if __name__ == "__main__":
    unittest.main()
