#!/usr/bin/env python3
"""Assign every book entry to one of the 11 type-based sections and emit the map.

Assignment precedence, most specific first:
  1. assignment.json -> entries   ("chapter|sectionIndex|entryIndex")
  2. assignment.json -> sections  ("chapter|sectionIndex")
  3. assignment.json -> chapters  (chapter with no sections)
  4. taxonomy.classify()          (rule fallback; reported so a human can review it)
"""
from __future__ import annotations
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import outline as outline_mod  # noqa: E402
import taxonomy  # noqa: E402

ROOT = HERE.parents[1]
ASSIGN = HERE / "assignment.json"
MAP_JSON = HERE / "map.json"


def build():
    groups, chapters = outline_mod.parse()
    a = json.loads(ASSIGN.read_text(encoding="utf-8"))
    rows = []
    for ch in chapters:
        if not ch["sections"]:
            target = a["chapters"].get(ch["key"])
            if not target:
                raise SystemExit(f"unmapped chapter: {ch['key']}")
            rows.append({"chapter": ch["key"], "chapter_title": ch["title"], "group": ch["group"],
                         "section": "", "section_index": 0, "entry": ch["title"], "entry_index": 0,
                         "line": ch["line"], "target": target, "words": ch["words"],
                         "langs": ch["langs"], "source": "chapter"})
            continue
        for si, sec in enumerate(ch["sections"], 1):
            units = sec["entries"] or [sec]
            for ei, ent in enumerate(units, 1):
                ekey, skey = f"{ch['key']}|{si}|{ei}", f"{ch['key']}|{si}"
                if ekey in a["entries"]:
                    target, src = a["entries"][ekey], "entry"
                elif skey in a["sections"]:
                    target, src = a["sections"][skey], "section"
                else:
                    target = taxonomy.classify(ch["key"], sec["title"], ent["title"], ent["text"],
                                               ent["code_text"], ent["langs"])
                    src = "rule"
                rows.append({"chapter": ch["key"], "chapter_title": ch["title"], "group": ch["group"],
                             "section": sec["title"], "section_index": si, "entry": ent["title"],
                             "entry_index": ei, "line": ent["line"], "target": target,
                             "words": ent["words"], "langs": ent["langs"], "source": src})
    return groups, chapters, rows


if __name__ == "__main__":
    groups, chapters, rows = build()
    MAP_JSON.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    counts, words = Counter(), Counter()
    for r in rows:
        counts[r["target"]] += 1
        words[r["target"]] += r["words"]
    print(f"entries={len(rows)}  groups={len(groups)}  chapters={len(chapters)}")
    for key, title, _ in taxonomy.SECTIONS:
        print(f"  {title:26s} {counts[key]:4d} entries {words[key]:7d} words")
    print(f"  {'(بلا قسم)':26s} {counts['nowhere']:4d} entries {words['nowhere']:7d} words")
    bad = [r for r in rows if r["target"] not in {k for k, _, _ in taxonomy.SECTIONS} | {"nowhere"}]
    print(f"unknown targets: {len(bad)}")
    rule = [r for r in rows if r["source"] == "rule"]
    print(f"rule-fallback rows: {len(rule)}")
    for r in rule:
        print(f"   {r['chapter']} | {r['section'][:44]} | {r['entry'][:44]} -> {r['target']}")
