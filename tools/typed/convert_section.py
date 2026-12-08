#!/usr/bin/env python3
"""Convert every entry of ONE type-based section into cards, moving text verbatim.

Rules (no rewriting, no summarising):
  * Each source block (paragraph, list item, quote line, code fence, table) is moved
    whole into exactly one of the nine approved fields.
  * A recognised bold label (**المتطلبات:** ...) is re-labeling: the label becomes the
    field name and its value text moves verbatim. Unrecognised blocks are content and
    land in الخطوات in source order.
  * Nothing is invented. A field with no matching source text stays empty and is counted.
"""
from __future__ import annotations
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import outline as outline_mod  # noqa: E402
import taxonomy  # noqa: E402

ROOT = HERE.parents[1]
FIELDS = ["القسم", "نسخة ويندوز", "مستوى الخطر", "المتطلبات", "الخطوات",
          "الأمر أو المسار", "النتيجة المتوقعة", "التراجع", "المصدر"]

LABEL_FIELD = {
    "الأمر": "الأمر أو المسار", "الأوامر": "الأمر أو المسار",
    "أمثلة أو أوامر مرتبطة": "الأمر أو المسار", "أمثلة": "الأمر أو المسار",
    "المسار": "الأمر أو المسار", "الطريق": "الأمر أو المسار",
    "المتطلبات": "المتطلبات", "الصلاحيات": "المتطلبات", "المتطلب": "المتطلبات",
    "الخطورة حسب المصدر": "مستوى الخطر", "مستوى الأمان": "مستوى الخطر",
    "مستوى الخطر": "مستوى الخطر", "الخطورة": "مستوى الخطر",
    "التوافق": "نسخة ويندوز", "نسخة ويندوز": "نسخة ويندوز", "الإصدار": "نسخة ويندوز",
    "النتيجة": "النتيجة المتوقعة", "النتيجة المتوقعة": "النتيجة المتوقعة",
    "المخرجات": "النتيجة المتوقعة",
    "التراجع/الإزالة": "التراجع", "التراجع": "التراجع", "الإزالة": "التراجع",
    "كيف ترجع": "التراجع",
    "المرجع": "المصدر", "المصدر": "المصدر", "المصادر": "المصدر", "المراجع": "المصدر",
    "الفئة": "الخطوات", "البيئة": "الخطوات", "النوع": "الخطوات",
    "الفائدة": "الخطوات", "طريقة الاستخدام": "الخطوات", "الآلية": "الخطوات",
    "الهدف": "الخطوات", "القاعدة": "الخطوات", "ملاحظة": "الخطوات",
    "للتفصيل المتقدم": "الخطوات", "معلومة": "الخطوات", "تنبيه": "الخطوات",
    "الخلاصة": "الخطوات", "بديل": "الخطوات", "تحذير": "الخطوات",
}
LABEL_RE = re.compile(r"^(?P<pre>[^\w*]*?)\*\*(?P<label>[^*]{1,60}?):\*\*\s*(?P<rest>.*)$")
BULLET_LABEL_RE = re.compile(r"^[-*+]\s+(?P<pre>[^\w*]*?)\*\*(?P<label>[^*]{1,60}?):\*\*\s*(?P<rest>.*)$")


def strip_quote(line: str) -> str:
    return re.sub(r"^\s*(?:>\s?)+", "", line)


def blocks(text: str):
    lines = text.split("\n")
    out, i = [], 0
    while i < len(lines):
        raw = lines[i]
        s = raw.strip()
        if not s:
            i += 1
            continue
        if s.startswith("```") or s.startswith("~~~"):
            fence = s[:3]
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith(fence):
                j += 1
            out.append(("fence", "\n".join(lines[i:j + 1])))
            i = j + 1
            continue
        if s.startswith(">"):
            grp = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                grp.append(lines[i])
                i += 1
            out.append(("quote", "\n".join(grp)))
            continue
        if s.startswith("|"):
            grp = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                grp.append(lines[i])
                i += 1
            out.append(("table", "\n".join(grp)))
            continue
        if re.match(r"^\d+\.\s", s):
            grp = [raw]
            i += 1
            while i < len(lines):
                nxt = lines[i]
                if not nxt.strip():
                    k = i + 1
                    if k < len(lines) and lines[k].startswith(("  ", "\t")) and lines[k].strip():
                        grp.append("")
                        i += 1
                        continue
                    break
                if nxt.startswith(("  ", "\t")) or re.match(r"^\d+\.\s", nxt.strip()):
                    grp.append(nxt)
                    i += 1
                    continue
                break
            out.append(("steps", "\n".join(grp)))
            continue
        if re.match(r"^[-*+]\s", s):
            # one bullet item per block, with its indented children attached
            grp = [raw]
            i += 1
            while i < len(lines):
                nxt = lines[i]
                if not nxt.strip():
                    break
                if nxt.startswith(("  ", "\t")) and nxt.strip():
                    grp.append(nxt)
                    i += 1
                    continue
                break
            out.append(("item", "\n".join(grp)))
            continue
        grp = []
        while i < len(lines) and lines[i].strip() and not re.match(r"^(>|\||```|~~~|[-*+]\s|\d+\.\s)", lines[i].strip()):
            grp.append(lines[i])
            i += 1
        out.append(("para", "\n".join(grp)))
    return out


def fragments(text: str):
    """Yield (label|None, value, consumed_label_text|None, target_field) in source order.

    A label that re-names a field is consumed (its words become the field name). A label
    with no matching field in the approved schema keeps its own words inside the value,
    so nothing is lost and nothing is invented.
    """
    frags = []
    blks = blocks(text)
    for bi, (kind, body) in enumerate(blks):
        if kind in ("para", "item") and bi + 1 < len(blks) and blks[bi + 1][0] == "fence":
            plain = re.sub(r"[*`]", "", body).strip()
            if plain.endswith(":") and len(plain.split()) <= 9 and not LABEL_RE.match(body.strip()):
                frags.append((None, body, None, "الأمر أو المسار"))
                continue
        if kind == "fence":
            frags.append((None, body, None, "الأمر أو المسار"))
            continue
        if kind == "quote":
            for line in body.split("\n"):
                content = strip_quote(line).strip()
                if not content:
                    continue
                for seg in content.split(" · "):
                    seg = seg.strip()
                    m = LABEL_RE.match(seg)
                    if m and m.group("label").strip() in LABEL_FIELD:
                        label = m.group("label").strip()
                        target = LABEL_FIELD[label]
                        if target == "الخطوات":
                            frags.append((label, seg, None, target))
                        else:
                            frags.append((label, (m.group("pre") + m.group("rest")).strip(), label, target))
                    else:
                        frags.append((None, seg, None, "الخطوات"))
            continue
        first = body.split("\n")[0]
        m = BULLET_LABEL_RE.match(first) if kind in ("item", "steps") else LABEL_RE.match(first.strip())
        if m and m.group("label").strip() in LABEL_FIELD:
            label = m.group("label").strip()
            target = LABEL_FIELD[label]
            if target == "الخطوات":
                value = re.sub(r"^\s*[-*+]\s+", "", body).strip()
                frags.append((label, value, None, target))
            else:
                rest = [m.group("pre") + m.group("rest")]
                rest.extend(body.split("\n")[1:])
                frags.append((label, "\n".join(rest).strip(), label, target))
        else:
            frags.append((None, body, None, "الخطوات"))
    return frags


ORDER_HINT = {
    "المتطلبات": lambda l, v: 0 if l == "المتطلبات" else 1,
    "المصدر": lambda l, v: 0 if "http" in v else 1,
}


def build_card(entry, section_title):
    fields = {f: [] for f in FIELDS}
    labels_used = []
    collected = {f: [] for f in FIELDS}
    for label, value, label_text, target in fragments(entry["text"]):
        if label_text:
            labels_used.append(label_text)
        collected[target].append((label, value))
    for f in FIELDS:
        items = collected[f]
        if f in ORDER_HINT:
            items = sorted(items, key=lambda lv: ORDER_HINT[f](*lv))
        fields[f] = [v for _, v in items]
    card_fields = {f: "\n\n".join([v for v in vals if v.strip()]).strip() for f, vals in fields.items()}
    card_fields["القسم"] = section_title
    return card_fields, labels_used


def norm_tokens(text: str):
    """Content tokens with markdown structure removed, so equality means equality of text."""
    out = []
    for line in text.replace("**", "").split("\n"):
        line = re.sub(r"^\s*(?:>\s?)+", "", line)
        line = re.sub(r"^\s*[-*+]\s+", "", line)
        if re.fullmatch(r"\s*\|?[\s:|-]+\|?\s*", line):
            continue
        for tok in line.split():
            tok = tok.strip("*:\u00b7|\u2014\u2013")
            if tok:
                out.append(tok)
    return Counter(out)


def main(section_id: str):
    rows = json.loads((HERE / "map.json").read_text(encoding="utf-8"))
    groups, chapters = outline_mod.parse()
    by_key = {(c["key"], si, ei): (c, sec, ent)
              for c in chapters
              for si, sec in enumerate(c["sections"], 1)
              for ei, ent in enumerate(sec["entries"] or [sec], 1)}
    # A chapter with no #### sections is one entry of its own (appendix A/B/C, the outro).
    for c in chapters:
        if not c["sections"]:
            by_key[(c["key"], 0, 0)] = (c, {"title": ""}, {"title": c["title"], "text": c["text"],
                                                          "line": c["line"], "lines": c["lines"],
                                                          "langs": c["langs"]})
    rows = [r for r in rows if r["target"] == section_id]
    section_title = taxonomy.SECTION_TITLE[section_id]
    cards, problems, empty_counts = [], [], Counter()
    src_words = card_words = 0
    for r in rows:
        ch, sec, ent = by_key[(r["chapter"], r["section_index"], r["entry_index"])]
        origin = (f"{ch['title']} › {sec['title'] or ent['title']} › "
                  f"الأسطر {ent['line']}–{ent['line'] + len(ent['lines']) - 1}")
        fields, labels_used = build_card(ent, section_title)
        for f in FIELDS:
            if not fields[f]:
                empty_counts[f] += 1
        src_tok = norm_tokens(ent["text"])
        got = Counter()
        for f in FIELDS:
            if f != "القسم":
                got += norm_tokens(fields[f])
        got += norm_tokens(" ".join(labels_used))
        if src_tok != got:
            problems.append({"id": f"{r['chapter']}:{r['line']}", "entry": ent["title"],
                             "missing": list((src_tok - got).elements())[:12],
                             "extra": list((got - src_tok).elements())[:12]})
        src_words += sum(norm_tokens(ent["text"]).values())
        card_words += sum(len(re.findall(r"\S+", fields[f])) for f in FIELDS if f != "القسم")
        cards.append({"id": f"{r['chapter']}-{r['line']}", "title": ent["title"], "origin": origin,
                      "chapter": r["chapter"], "line": r["line"], "fields": fields,
                      "langs": ent["langs"], "source_text": ent["text"],
                      "audit": {"source_tokens": sum(src_tok.values()),
                                "card_tokens": sum(len(re.findall(r"\S+", fields[f])) for f in FIELDS if f != "القسم"),
                                "label_tokens": sum(norm_tokens(" ".join(labels_used)).values()),
                                "filled": sum(1 for f in FIELDS if fields[f]),
                                "empty": [f for f in FIELDS if not fields[f]]}})
    report = {"section": section_id, "section_title": section_title, "cards": len(cards),
              "source_words": src_words, "card_words": card_words,
              "empty_fields": dict(empty_counts), "problems": problems,
              "per_part": dict(Counter(c["chapter"] for c in cards))}
    return cards, report


def render_md(cards, report, out_path: Path):
    out = [
        f"<!-- typed-section: {report['section']} | {report['section_title']} -->",
        f"# {report['section_title']} — النموذج المحوَّل",
        "",
        "> ملف مولَّد آلياً من `content/source/Windows_Black_Book.md` بواسطة "
        "`tools/typed/convert_section.py`. لا تُحرَّر البطاقات يدوياً: عدّل المصدر ثم أعد التوليد.",
        "",
        f"- البطاقات: **{report['cards']}**",
        f"- كلمات المصدر: **{report['source_words']}** · كلمات البطاقات: **{report['card_words']}**",
        "- الحقول الفارغة: " + "، ".join(f"{k} {v}" for k, v in report["empty_fields"].items()),
        "",
        "قواعد النقل: كل كتلة نصية تُنقل كما هي إلى حقل واحد فقط. العنوان الغامق المعروف "
        "(مثل `**النتيجة:**`) يُعاد تسميته إلى اسم الحقل وتنتقل قيمته حرفياً. أي كتلة بلا "
        "عنوان معروف تنتقل إلى «الخطوات» بترتيب المصدر.",
        "",
        "---",
        "",
    ]
    for c in cards:
        out.append("::: card")
        out.append(f"id: {c['id']}")
        out.append(f"title: {c['title']}")
        out.append(f"origin: {c['origin']}")
        for f in FIELDS:
            out.append(f"::: field {f}")
            if c["fields"][f].strip():
                out.append(c["fields"][f])
        out.append("::: end")
        out.append("")
    out_path.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    section = sys.argv[1] if len(sys.argv) > 1 else "commands"
    name = sys.argv[2] if len(sys.argv) > 2 else "03-commands.md"
    cards, report = main(section)
    out = ROOT / "content" / "typed" / name
    out.parent.mkdir(parents=True, exist_ok=True)
    render_md(cards, report, out)
    audit = [{"id": c["id"], "title": c["title"], **c["audit"]} for c in cards]
    (HERE / "convert-audit.json").write_text(json.dumps(audit, ensure_ascii=False, indent=1), encoding="utf-8")
    slim = {k: v for k, v in report.items()}
    (HERE / "convert-report.json").write_text(json.dumps(slim, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"cards={report['cards']} src_words={report['source_words']} card_words={report['card_words']}")
    print("empty fields:", report["empty_fields"])
    print(f"token mismatches: {len(report['problems'])}")
    for p in report["problems"][:10]:
        print("  ", p)
