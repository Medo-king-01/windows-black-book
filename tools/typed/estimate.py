#!/usr/bin/env python3
"""Dry-run the converter over every section to estimate how much converts mechanically.

For each section it builds the same cards the converter would produce (nothing is written)
and reports how many of the nine fields the source text can fill. High fill = the source
already carries labelled structure; low fill = a human has to write those fields.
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
from convert_section import FIELDS, build_card  # noqa: E402

rows = json.loads((HERE / "map.json").read_text(encoding="utf-8"))
_, chapters = outline_mod.parse()
by_key = {(c["key"], si, ei): (c, sec, ent)
          for c in chapters
          for si, sec in enumerate(c["sections"], 1)
          for ei, ent in enumerate(sec["entries"] or [sec], 1)}

buckets = {}
for r in rows:
    if r["target"] == "nowhere":
        continue
    if r["section_index"] == 0:
        ch = next(c for c in chapters if c["key"] == r["chapter"])
        sec = ent = ch
    else:
        ch, sec, ent = by_key[(r["chapter"], r["section_index"], r["entry_index"])]
    fields, _ = build_card(ent, taxonomy.SECTION_TITLE[r["target"]])
    filled = sum(1 for f in FIELDS if fields[f])
    buckets.setdefault(r["target"], []).append(filled)

print(f"{'section':26s} {'cards':>5s} {'avg/9':>6s} {'>=6':>5s} {'3-5':>5s} {'<=2':>5s} {'empty total':>11s}")
tot = Counter()
for key, title, _ in taxonomy.SECTIONS:
    vals = buckets.get(key, [])
    if not vals:
        continue
    hi = sum(1 for v in vals if v >= 6)
    mid = sum(1 for v in vals if 3 <= v <= 5)
    lo = sum(1 for v in vals if v <= 2)
    tot.update({"n": len(vals), "hi": hi, "mid": mid, "lo": lo, "empty": sum(9 - v for v in vals)})
    print(f"{title:26s} {len(vals):5d} {sum(vals)/len(vals):6.1f} {hi:5d} {mid:5d} {lo:5d} {sum(9-v for v in vals):11d}")
print(f"{'TOTAL':26s} {tot['n']:5d} {tot['hi']:5d} {tot['mid']:5d} {tot['lo']:5d} {tot['empty']:11d}")
