#!/usr/bin/env python3
"""Convert every type-based section into cards, in one deterministic pass.

Stage 1 of the pipeline:
  source -> outline -> map -> cards.json (pre-fill) + verbatim audit

Stage 2 (tools/typed/fill.py) adds the "ببساطة" explanation and the grounded
field fills, then renders content/typed/*.md for the build.
"""
from __future__ import annotations
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import convert_section as cs  # noqa: E402
import taxonomy  # noqa: E402

ROOT = HERE.parents[1]
OUT = ROOT / "content" / "typed"
PREFIX = {sid: f"{i:02d}-{sid}.md" for i, (sid, _, _) in enumerate(taxonomy.SECTIONS, 1)}


def build(only: list[str] | None = None):
    report = {"sections": {}, "total": {}}
    audit_all, cards_all = [], []
    totals = {"cards": 0, "source_words": 0, "card_words": 0, "problems": 0}
    empty_total = {}
    for sid, title, _desc in taxonomy.SECTIONS:
        if only and sid not in only:
            continue
        cards, rep = cs.main(sid)
        if not cards:
            continue
        for c in cards:
            c["section"] = sid
            c["section_title"] = title
            cards_all.append(c)
        report["sections"][sid] = {k: v for k, v in rep.items() if k != "problems"}
        report["sections"][sid]["problem_count"] = len(rep["problems"])
        for k, v in rep["empty_fields"].items():
            empty_total[k] = empty_total.get(k, 0) + v
        totals["cards"] += rep["cards"]
        totals["source_words"] += rep["source_words"]
        totals["card_words"] += rep["card_words"]
        totals["problems"] += len(rep["problems"])
        audit_all.extend([{"section": sid, "id": c["id"], "title": c["title"], **c["audit"]} for c in cards])
    report["total"] = {**totals, "empty_fields": empty_total}
    (HERE / "convert-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    (HERE / "convert-audit.json").write_text(json.dumps(audit_all, ensure_ascii=False, indent=1), encoding="utf-8")
    (HERE / "cards.json").write_text(json.dumps(cards_all, ensure_ascii=False, indent=1), encoding="utf-8")
    for sid, rep in report["sections"].items():
        print(f"{sid:10s} cards={rep['cards']:4d} src={rep['source_words']:6d} words={rep['card_words']:6d} "
              f"mismatch={rep['problem_count']:3d} empty={sum(rep['empty_fields'].values()):4d}")
    print("TOTAL", json.dumps(report["total"], ensure_ascii=False))
    return cards_all


if __name__ == "__main__":
    build(sys.argv[1:] or None)
