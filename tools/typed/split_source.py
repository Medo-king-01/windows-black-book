#!/usr/bin/env python3
"""Split the single source file into one file per typed section.

Every line of the source lands in exactly one output file, verbatim and in document
order inside its file, so the concatenation of the split files holds exactly the same
tokens as the single source (order aside). Structure lines (group markers, chapter and
section headings, front matter) travel with the entry that follows them.
"""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import outline  # noqa: E402
from convert_section import norm_tokens  # noqa: E402

SRC = ROOT / "content" / "source" / "Windows_Black_Book.md"
OUT = ROOT / "content" / "source" / "sections"
SECTIONS = ROOT / "content" / "typed" / "sections.json"
ASSIGN = ROOT / "tools" / "typed" / "assignment.json"

ENTRY_RE = re.compile(r"^#{5,6} ")
CHAPTER_MARK_RE = re.compile(r"^\s*<!-- book-chapter:")
MAX_LINES = 1500
FENCE_RE = re.compile(r"^\s*(```+|~~~+)")


def entry_spans(lines):
    """(start, end) 0-based spans of every entry block, in document order. A #### section
    with no ##### child is itself the entry (the converter treats it the same way)."""
    def scan(i, level):
        j = i + 1
        fence = False
        while j < len(lines):
            l2 = lines[j]
            if FENCE_RE.match(l2):
                fence = not fence
            elif not fence:
                if CHAPTER_MARK_RE.match(l2):
                    break
                m = re.match(r"^(#{2,6}) ", l2)
                if m and len(m.group(1)) <= level:
                    break
            j += 1
        return j

    def has_child_entry(i):
        j = i + 1
        fence = False
        while j < len(lines):
            l2 = lines[j]
            if FENCE_RE.match(l2):
                fence = not fence
            elif not fence:
                m = re.match(r"^(#{2,6}) ", l2)
                if m:
                    level = len(m.group(1))
                    if level in (5, 6):
                        return True
                    if level <= 4:
                        return False
            j += 1
        return False

    spans = []
    i = 0
    fence = False
    while i < len(lines):
        line = lines[i]
        if FENCE_RE.match(line):
            fence = not fence
            i += 1
            continue
        if not fence:
            m = re.match(r"^(#{4,6}) ", line)
            if m:
                level = len(m.group(1))
                if level == 4 and not has_child_entry(i):
                    spans.append((i, scan(i, level)))
                    i = spans[-1][1]
                    continue
                if level in (5, 6):
                    spans.append((i, scan(i, level)))
                    i = spans[-1][1]
                    continue
        i += 1
    return spans


def entry_keys(lines):
    """0-based line index -> (chapter key, section index, entry index), numbered like
    outline.parse: chapter marker + ### heading, #### sections, #####/###### entries."""
    keys = {}
    chapter = None
    si = 0
    ei = 0
    pending = None
    in_fence = False
    for idx, line in enumerate(lines):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = re.match(r"^\s*<!-- book-chapter:([\w+-]+) -->\s*$", line)
        if m:
            pending = m.group(1)
            continue
        m = re.match(r"^(#{2,6}) ", line)
        if not m:
            continue
        level = len(m.group(1))
        if level == 3 and pending:
            chapter = pending
            pending = None
            si = 0
            continue
        if level == 4 and chapter:
            si += 1
            ei = 0
            keys[idx] = (chapter, si, 0)
            continue
        if level in (5, 6) and chapter:
            ei += 1
            keys[idx] = (chapter, si, ei)
    return keys


def main(write=False):
    text = SRC.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)
    sections = json.loads(SECTIONS.read_text(encoding="utf-8"))["sections"]
    order = [s["id"] for s in sections]
    titles = {s["id"]: s["title"] for s in sections}
    assign = json.loads(ASSIGN.read_text(encoding="utf-8"))
    rows = json.loads((ROOT / "tools" / "typed" / "map.json").read_text(encoding="utf-8"))
    targets = {r["line"]: r["target"] for r in rows}
    target_by_key = {(r["chapter"], r["section_index"], r["entry_index"]): r["target"] for r in rows}
    chapter_rows = {r["line"]: r for r in rows if r.get("source") == "chapter"}

    def target_for_line(line_no):
        target = targets.get(line_no)
        return None if target in (None, "nowhere") else target

    def target_for(key_parts):
        if key_parts is None:
            return None
        chapter_key, si, ei = key_parts
        for probe in (f"{chapter_key}|{si}|{ei}", f"{chapter_key}|{si}", chapter_key):
            table = assign["entries"] if probe.count("|") == 2 else assign["sections"] if probe.count("|") == 1 else assign["chapters"]
            if probe in table:
                target = table[probe]
                return None if target == "nowhere" else target
        return None

    keys = entry_keys(lines)
    spans = entry_spans(lines)
    # a chapter with no #### section is itself the entry (appendix A/B/C, closing note)
    for line_no in chapter_rows:
        start = line_no - 1
        if any(a == start for a, _ in spans):
            continue
        end = next((i for i in range(start + 1, len(lines))
                    if CHAPTER_MARK_RE.match(lines[i]) or re.match(r"^#{2,3} ", lines[i])), len(lines))
        spans.append((start, end))
        keys[start] = (chapter_rows[line_no]["chapter"], 0, 0)
    spans.sort()
    # lines covered by an entry: trailing blank lines and --- separators stay structure
    def trimmed_end(start, end):
        last = end
        while last > start + 1 and (not lines[last - 1].strip() or CHAPTER_MARK_RE.match(lines[last - 1])):
            last -= 1
        return last

    owner = {}
    for start, end in spans:
        for idx in range(start, trimmed_end(start, end)):
            owner[idx] = start

    # group / chapter / section titles, tracked across the document so each entry can
    # carry the origin string the cards use today (metadata comment, not book text)
    span_end = {a: b for a, b in spans}
    origin_of = {}
    span_of = {}
    group_title = section_title = ""
    in_fence = False
    for idx, line in enumerate(lines):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = re.match(r"^### (.+)$", line)
        if m:
            group_title = m.group(1).strip()   # the part/chapter title the cards quote
            section_title = ""
        m = re.match(r"^#### (.+)$", line)
        if m:
            section_title = m.group(1).strip()
        if idx in keys and idx in span_end:
            chapter_key, si, ei = keys[idx]
            last = max(idx + 1, span_end[idx] - 1)
            title = section_title or re.sub(r"^#+\s*", "", lines[idx]).strip()
            origin_of[idx] = f"{group_title} › {title} › الأسطر {idx + 1}–{last}"
            span_of[idx] = (idx + 1, last)

    blocks = []  # (section_id or None, [lines]) — built span by span, so every entry keeps
    # its metadata line and the structure between entries travels with the next entry
    prev_end = 0
    for start, end in spans:
        stop = trimmed_end(start, end)
        key = keys.get(start)
        target = target_for_line(start + 1)
        if target is None and key in target_by_key:
            raw = target_by_key[key]
            target = None if raw in (None, "nowhere") else raw
        if target is None and key:
            target = target_for(key)
        meta = ""
        if key and key[0] != "outro":
            first = start + 1
            last = max(first, end - 1)
            meta = (f"<!-- entry: {key[0]}|{key[1]}|{key[2]} lines: {first}-{last} "
                    f"origin: {origin_of.get(start, '')} -->\n")
        chunk = lines[prev_end:start] + ([meta] if meta else []) + lines[start:end]
        blocks.append((target, chunk))
        prev_end = end
    if prev_end < len(lines):
        blocks.append((None, lines[prev_end:]))

    # fold structure runs into the next real block
    folded = []
    carry = []
    for target, chunk in blocks:
        if target is None:
            carry.extend(chunk)
            continue
        folded.append((target, carry + chunk)); carry = []
    if carry:
        folded.append((None, carry))

    files = {sid: [] for sid in order}
    intro = []
    for target, chunk in folded:
        if target is None:
            intro.extend(chunk)
        else:
            files[target].extend(chunk)

    out_text = {}
    if intro:
        out_text["00-intro"] = intro
    for sid in order:
        if not files[sid]:
            continue
        name = f"{order.index(sid) + 1:02d}-{sid.replace('refs', 'references')}"
        chunks = files[sid]
        if len(chunks) > MAX_LINES:
            # split at an entry boundary near the middle so no file gets unwieldy
            mid = len(chunks) // 2
            cut = next((i for i in range(mid, len(chunks)) if re.match(r"^#{4,6} ", chunks[i])), mid)
            # never separate an entry's metadata line from its heading
            while cut > 0 and chunks[cut - 1].startswith("<!-- entry:"):
                cut -= 1
            out_text[f"{name}-1"] = chunks[:cut]
            out_text[f"{name}-2"] = chunks[cut:]
        else:
            out_text[name] = chunks

    # token audit: split files (minus their header comments) vs the single source
    def toks(chunks):
        body = "".join("".join(c) for c in chunks)
        body = "\n".join(l for l in body.splitlines()
                         if not l.startswith(("<!-- typed-section:", "<!-- entry:")))  # our own metadata only
        return norm_tokens(body)

    src_tokens = norm_tokens(text)
    split_tokens = toks(list(out_text.values()))
    same = src_tokens == split_tokens
    print(f"files: {len(out_text)}  source tokens: {len(src_tokens)}  split tokens: {len(split_tokens)}  identical: {same}")
    if not same:
        missing = src_tokens - split_tokens
        extra = split_tokens - src_tokens
        print("missing:", list(missing)[:10])
        print("extra:", list(extra)[:10])
        return 1

    if write:
        OUT.mkdir(parents=True, exist_ok=True)
        for name, chunks in out_text.items():
            header = f"<!-- typed-section: {name} -->\n"
            (OUT / f"{name}.md").write_text(header + "".join("".join(c) for c in chunks), encoding="utf-8")
        print("wrote", len(out_text), "files to", OUT.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main(write="--write" in sys.argv))
