#!/usr/bin/env python3
"""Build the typed cards from content/source/sections/*.md, in filename order.

Each split file declares its typed section in a header comment and stamps every entry
with `<!-- entry: chapter|section|entry lines: A-B origin: ... -->`, so this pass needs
neither the single source file nor the assignment table.
"""
from __future__ import annotations
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "typed"))
import taxonomy  # noqa: E402
from convert_section import FIELDS, build_card, norm_tokens  # noqa: E402

SECTIONS_DIR = ROOT / "content" / "source" / "sections"
HEADER_RE = re.compile(r"^<!-- typed-section: (.+?) -->$")
ENTRY_RE = re.compile(r"^<!-- entry: ([\w+-]+)\|(\d+)\|(\d+) lines: (\d+)-(\d+) origin: (.*) -->$")


def section_id(name: str) -> str:
    name = re.sub(r"^\d+-", "", name)
    name = re.sub(r"-\d+$", "", name)
    return "refs" if name == "references" else name


def parse_file(path: Path):
    lines = path.read_text(encoding="utf-8").splitlines()
    header = HEADER_RE.match(lines[0])
    if not header:
        raise SystemExit(f"{path.name}: missing typed-section header")
    sid = section_id(header.group(1))
    entries = []
    current = None
    in_fence = False
    for line in lines[1:]:
        m = ENTRY_RE.match(line)
        if m:
            current = {"chapter": m.group(1), "first": int(m.group(4)), "last": int(m.group(5)),
                       "origin": m.group(6), "lines": []}
            entries.append(current)
            in_fence = False
        elif current is not None:
            if line.strip().startswith("```"):
                in_fence = not in_fence
                current["lines"].append(line)
                continue
            # structure that travels between entries is not part of the entry text
            hm = re.match(r"^(#{1,6}) ", line)
            level = next((len(l) - len(l.lstrip("#")) for l in current["lines"]
                          if re.match(r"^#{1,6} ", l)), None)
            if not in_fence and (
                re.match(r"^\s*<!-- book-chapter:", line)
                or (hm and level is not None and len(hm.group(1)) <= level)
            ):
                current = None
                continue
            current["lines"].append(line)
    for entry in entries:
        body = entry["lines"]
        head = next((i for i, line in enumerate(body) if line.strip()), None)
        if head is None:
            entry["title"], entry["text"] = "", ""
        else:
            entry["title"] = re.sub(r"^#{2,6}\s*", "", body[head]).strip()
            entry["text"] = "\n".join(body[head + 1:]).strip("\n")
    return sid, entries


def build():
    cards = []
    report = {}
    for path in sorted(SECTIONS_DIR.glob("*.md")):
        if path.name.startswith("00-"):
            continue
        sid, entries = parse_file(path)
        title = taxonomy.SECTION_TITLE[sid]
        made = 0
        for entry in entries:
            fields, labels_used = build_card(entry, title)
            src_tok = norm_tokens(entry["text"])
            got = Counter()
            for f in FIELDS:
                if f != "القسم":
                    got += norm_tokens(fields[f])
            got += norm_tokens(" ".join(labels_used))
            cards.append({
                "id": f"{entry['chapter']}-{entry['first']}",
                "title": entry["title"],
                "origin": entry["origin"],
                "chapter": entry["chapter"],
                "line": entry["first"],
                "fields": fields,
                "langs": sorted(set(re.findall(r"^```([A-Za-z0-9_+-]+)", entry["text"], re.M))),
                "source_text": entry["text"],
                "section": sid,
                "section_title": title,
                "audit": {
                    "source_tokens": sum(src_tok.values()),
                    "card_tokens": sum(len(re.findall(r"\S+", fields[f])) for f in FIELDS if f != "القسم"),
                    "label_tokens": sum(norm_tokens(" ".join(labels_used)).values()),
                    "filled": sum(1 for f in FIELDS if fields[f]),
                    "empty": [f for f in FIELDS if not fields[f]],
                    "mismatch": src_tok != got,
                },
            })
            made += 1
        report[sid] = made
    print(json.dumps(report, ensure_ascii=False))
    print("cards", len(cards), "mismatched", sum(1 for c in cards if c["audit"]["mismatch"]))
    return cards


if __name__ == "__main__":
    build()
