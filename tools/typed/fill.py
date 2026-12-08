#!/usr/bin/env python3
"""Stage 2 of the typed-section pipeline: plain-language field + grounded fills.

Input   tools/typed/cards.json   (verbatim cards from convert_all.py)
        content/typed/simple.json (hand-written "ببساطة" per card and per section)
        tools/typed/verified.json (official reference URL per entity, fetched and checked)
Output  content/typed/NN-<section>.md  (cards, ready for the build)
        tools/typed/fill-report.json / fill-audit.json

Fill policy, in order, for every empty field:
  text  value taken from the entry's own source text (quoted, never paraphrased)
  doc   value taken from an official reference page recorded in verified.json;
        the page URL goes into المصدر
  na    the field cannot exist for this kind of card: a visible "لا ينطبق — ..." marker
  unk   the field could exist but the source says nothing: "غير مذكور في المصدر"
A field with no fill and no marker stays empty. Markers are not content: the build
counts them as empty and the site shows them in a muted style.
"""
from __future__ import annotations
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "content" / "typed"
GROUNDED = HERE / "grounded"

SIMPLE = "ببساطة"
NINE = ["القسم", "نسخة ويندوز", "مستوى الخطر", "المتطلبات", "الخطوات",
        "الأمر أو المسار", "النتيجة المتوقعة", "التراجع", "المصدر"]
FIELDS = [SIMPLE] + NINE
PREFIX = None  # filled from the manifest below

NA_PREFIX = "لا ينطبق"
UNK = "غير مذكور في المصدر"

FENCE = re.compile(r"^\s*(```|~~~).*?^\s*\1[^\n]*$", re.M | re.S)
URL_RE = re.compile(r"https?://[^\s)\]|>\"'،]+")
# example/placeholder hosts are never a source: a card that shows
# https://example.com/file.exe or http://localhost:<port> is quoting a sample
PLACEHOLDER_RE = re.compile(r"example\.(com|org|net)|localhost|127\.0\.0\.1|<[a-z]+>|your[-_]|xxx", re.I)
ADMIN_RE = re.compile(r"كمسؤول|كمسئول|Run as administrator|Administrator|صلاحيات المسؤول|صلاحيات مسؤول|بصلاحيات إدارية", re.I)
VER_RE = re.compile(r"Windows\s*(?:11|10|8\.1|8|7)|Win\s*(?:11|10)\b|Windows Server\s*20\d\d|Windows 10/11")
RISK_RE = re.compile(r"(🔴|⚠️|🟡|🟢)\s*\**\s*(خطر|تحذير|احترس|تنبيه|آمن|منخفض|عالٍ|مرتفع|طبيعي)")
RISK_WORDS = [
    ("خطر عالٍ", "خطر عالٍ — حسب المصدر", "text"),
    ("خطر محتمل", "خطر محتمل — حسب المصدر", "text"),
    ("منخفض المخاطر", "منخفض المخاطر — حسب المصدر", "text"),
    ("غير مدمّر", "منخفض — قراءة فقط بلا تغيير", "type"),
    ("قراءة فقط", "منخفض — قراءة فقط بلا تغيير", "type"),
    ("للقراءة فقط", "منخفض — قراءة فقط بلا تغيير", "type"),
]
LEGEND = {
    "🔴": "خطر — قد يعطل النظام",
    "⚠️": "تحذير — قد يسبب مشاكل",
    "🟡": "احترس — يتطلب فهمًا عميقًا",
    "🟢": "منخفض المخاطر عادةً ضمن الشروط الموضحة",
}
RISK_ORDER = ["🔴", "⚠️", "🟡", "🟢"]
RESULT_CUES = ("سيظهر", "ستظهر", "يظهر", "تظهر", "يعرض", "بيعرض", "يفتح", "تفتح", "رسالة", "النتيجة", "المخرجات", "بيرجّع")
REVERT_CUES = ("تراجع", "إرجاع", "ترجّع", "رجّع", "أعد القيمة", "الافتراضي", "احذف", "إزالة", "Undo")
READONLY_RE = re.compile(r"^\s*(?:Get-[A-Za-z]+|query\s|\w+\s+/(?:query|enum|info|status|list|show|scan)\b|\w+\s+(?:show|list|query)\b|msinfo32|winver|resmon|perfmon)", re.I)
MUTATING_RE = re.compile(r"\b(?:Set-|New-|Remove-|Disable-|Enable-|Start-|Stop-|Restart-|reg\s+add|reg\s+delete|sc\.exe\s+(?:config|delete|stop|start)|takeown|icacls|diskpart|format|del\b|rmdir|netsh\s+\w+\s+(?:set|reset|add|delete))", re.I)
PATH_RE = re.compile(r"(HKEY_[A-Z_]+\\[^`\s،]+|HKLM:\\[^`\s،]+|HKCU:\\[^`\s،]+|[A-Z]:\\[^`\s،]+|\b[a-z0-9_]+\.msc\b|Settings\s*→[^`\n]{3,60}|Control Panel\s*→[^`\n]{3,60})")


def strip_fences(text: str) -> str:
    return FENCE.sub("\n", text)


def sentences(text: str) -> list[str]:
    """Prose sentences only: table rows, headings and quote lines are skipped."""
    out = []
    for line in strip_fences(text).split("\n"):
        if line.strip().startswith(("|", ">", "#")):
            continue
        for part in re.split(r"(?<=[.!؟?])\s+", line):
            part = re.sub(r"\s+", " ", part).strip(" -–—*")
            if part:
                out.append(part)
    return out


def first_sentence(text: str, cues, limit: int = 220) -> str | None:
    for s in sentences(text):
        if any(c in s for c in cues) and len(s) > 12:
            return s[:limit].strip()
    return None


def risk_from_text(text: str) -> tuple[str | None, str]:
    """(value, bucket): the book's own legend line for a marker the entry carries, or the
    entry's own risk wording. Nothing else."""
    plain = strip_fences(text)
    hits = [m.group(1) for m in RISK_RE.finditer(plain)]
    if hits:
        for emoji in RISK_ORDER:
            if emoji in hits:
                return LEGEND[emoji], "text"
    for word, value, bucket in RISK_WORDS:
        if word in plain:
            return value, bucket
    return None, "text"


def versions_from_text(text: str) -> str | None:
    plain = strip_fences(text)
    found = []
    for m in VER_RE.finditer(plain):
        raw = re.sub(r"\s+", " ", m.group(0))  # quoted as written, never rewritten
        if raw not in found:
            found.append(raw)
    if not found:
        return None
    return "، ".join(found)


def requirement_from_text(text: str) -> str | None:
    parts = []
    if ADMIN_RE.search(strip_fences(text)):
        parts.append("صلاحيات المسؤول (Administrator)")
    plain = strip_fences(text)
    if re.search(r"نسخة احتياطية|نقطة استعادة|Restore Point", plain):
        parts.append("نسخة احتياطية أو نقطة استعادة قبل التنفيذ")
    return " · ".join(parts) if parts else None


def command_from_text(text: str) -> str | None:
    plain = strip_fences(text)
    for m in re.finditer(r"`([^`\n]{3,90})`", plain):
        cand = m.group(1).strip()
        if PATH_RE.search(cand):
            return cand
    m = PATH_RE.search(plain)
    if not m:
        return None
    cand = re.split(r"\*\*|`|،|؛|\s{2,}", m.group(0))[0].strip(" -–—*")
    return cand[:70] or None


def entity_keys(card) -> list[str]:
    keys = []
    title = card["title"]
    head = re.split(r"[—\-–:(]", title)[0]
    head = re.sub(r"^(?:[^\w]+)", "", head).strip().lower()
    if head:
        keys.append(head)
    for tok in re.findall(r"[A-Za-z][A-Za-z0-9\-\.]{2,}", head):
        keys.append(tok.lower())
    cmd = card["fields"]["الأمر أو المسار"]
    for tok in re.findall(r"[A-Za-z][A-Za-z0-9\-\.]{2,}", cmd):
        keys.append(tok.lower().replace(".exe", ""))
    out = []
    for k in keys:
        if k and k not in out:
            out.append(k)
    return out


# ---- structural ("لا ينطبق") rules per section -------------------------------

def na_rules(section: str, card) -> dict[str, str]:
    f = card["fields"]
    text = card["source_text"]
    has_command = bool(f["الأمر أو المسار"].strip()) or bool(re.search(r"```", text))
    out: dict[str, str] = {}
    if section == "concepts" and not has_command:
        out["الأمر أو المسار"] = f"{NA_PREFIX} — بطاقة شرح بلا أمر تنفيذ"
        out["التراجع"] = f"{NA_PREFIX} — مفيش تغيير على النظام"
        out["النتيجة المتوقعة"] = f"{NA_PREFIX} — بطاقة شرح، مفيش نتيجة تنفيذ"
        out["المتطلبات"] = f"{NA_PREFIX} — مفيش خطوات تنفيذ"
        out["مستوى الخطر"] = f"{NA_PREFIX} — بطاقة شرح بلا تغيير"
    if section == "web":
        out["نسخة ويندوز"] = "أي إصدار — بيفتح في المتصفح"
        out["مستوى الخطر"] = "منخفض — موقع ويب، مفيش تغيير على جهازك"
        out["المتطلبات"] = "متصفح واتصال بالإنترنت"
        out["النتيجة المتوقعة"] = "الصفحة أو الخدمة بتفتح في المتصفح"
        out["التراجع"] = f"{NA_PREFIX} — مفيش تغيير على جهازك"
    if section == "shortcuts":
        out["مستوى الخطر"] = "منخفض — اختصار كيبورد، مفيش تغيير على النظام"
        out["المتطلبات"] = "كيبورد"
        out["النتيجة المتوقعة"] = "بتنفّذ الوظيفة المذكورة في الجدول"
        out["التراجع"] = f"{NA_PREFIX} — مفيش تغيير على النظام"
    if section == "refs" and card.get("kind") == "router":
        out["الخطوات"] = f"{NA_PREFIX} — المسار نفسه مكتوب في خانة الأمر أو المسار"
    if section == "refs":
        out["نسخة ويندوز"] = f"{NA_PREFIX} — بطاقة مرجع أو خريطة"
        out["مستوى الخطر"] = "منخفض — قراءة فقط"
        out["المتطلبات"] = f"{NA_PREFIX} — مفيش تنفيذ"
        out["النتيجة المتوقعة"] = f"{NA_PREFIX} — بطاقة مرجع، مفيش تنفيذ"
        out["التراجع"] = f"{NA_PREFIX} — مفيش تغيير على النظام"
    return out


def load_grounded() -> dict:
    """Authored fills: tools/typed/grounded/*.json, keyed by card id then field.

    Each value is [text, basis, url?]:
      doc  the text is stated by the official page at url (the url goes to المصدر)
      src  the text comes from the card's own source lines
      est  the text is reasoned from general Windows knowledge: marked (تقدير)
      na   the field cannot exist for this card
    """
    data: dict[str, dict] = {}
    if GROUNDED.is_dir():
        for path in sorted(GROUNDED.glob("*.json")):
            for card_id, fields in json.loads(path.read_text(encoding="utf-8")).items():
                data.setdefault(card_id, {}).update(fields)
    return data


BUCKET = {"doc": "doc", "src": "text", "est": "est", "na": "na"}


def fill(cards, simple, verified, grounded=None):
    audit = []
    counts = Counter()
    for card in cards:
        f = card["fields"]
        sid = card["section"]
        text = card["source_text"]
        card["simple"] = simple["cards"].get(card["id"], "")
        fills: dict[str, dict] = {}

        def put(field, value, bucket, rule):
            if not value or f[field].strip():
                return
            if bucket == "na" and not value.startswith(NA_PREFIX):
                bucket = "type"  # a stated fact about this kind of card, not a marker
            f[field] = value
            fills[field] = {"bucket": bucket, "rule": rule, "value": value}
            counts[bucket] += 1

        # 1) the entry's own text
        put("نسخة ويندوز", versions_from_text(text), "text", "version-mention")
        risk_value, risk_bucket = risk_from_text(text)
        put("مستوى الخطر", risk_value, risk_bucket, "risk-marker")
        put("المتطلبات", requirement_from_text(text), "type", "requirement-mention")
        put("الأمر أو المسار", command_from_text(text), "text", "inline-path")
        steps_text = f["الخطوات"]
        for field, cues, rule in (("النتيجة المتوقعة", RESULT_CUES, "result-sentence"),
                                  ("التراجع", REVERT_CUES, "revert-sentence")):
            sentence = first_sentence(text, cues)
            if sentence and sentence not in steps_text:
                put(field, sentence, "text", rule)
        if sid == "web":
            dom = re.search(r"🔗\s*([a-z0-9][a-z0-9.\-/]*)", text, re.I)
            if dom:
                put("المصدر", dom.group(1).strip("/"), "text", "site-address")  # quoted as written
        urls = [u for u in URL_RE.findall(text) if not PLACEHOLDER_RE.search(u)]
        if urls:
            put("المصدر", urls[0], "text", "source-url")
        cmd_text = f["الأمر أو المسار"]
        if cmd_text.strip() and not MUTATING_RE.search(cmd_text) and READONLY_RE.search(cmd_text):
            put("مستوى الخطر", "منخفض — قراءة فقط بلا تغيير", "type", "readonly-command")
            put("التراجع", f"{NA_PREFIX} — قراءة فقط، مفيش تغيير على النظام", "na", "readonly-command")

        # 2) official reference pages
        for key in entity_keys(card):
            rec = verified.get(key)
            if not rec:
                continue
            if rec.get("windows"):
                put("نسخة ويندوز", rec["windows"], "doc", f"doc:{key}:versions")
            put("المصدر", rec["source"], "doc", f"doc:{key}:page")
            if rec.get("note"):
                card.setdefault("doc_notes", []).append(rec["note"])
            break

        # 2b) authored fills, each one grounded in a checked page, the card's own
        #     lines, or marked as an estimate the reader can review.
        for field, spec in (grounded or {}).get(card["id"], {}).items():
            value, basis = spec[0], spec[1]
            url = spec[2] if len(spec) > 2 else None
            if basis == "est" and not value.rstrip().endswith("(تقدير)"):
                value = f"{value} (تقدير)"
            rule = f"grounded:{basis}" + (f":{url}" if url else "")
            put(field, value, BUCKET.get(basis, "text"), rule)

        # 3) structural markers, 4) explicit "source is silent" markers
        for field, value in na_rules(sid, card).items():
            put(field, value, "na", "structural")
        for field in NINE:
            if field == "القسم" or f[field].strip():
                continue
            put(field, UNK, "unk", "source-silent")

        card["fills"] = fills
        audit.append({"section": sid, "id": card["id"], "title": card["title"],
                      "fills": fills,
                      "markers": [k for k, v in fills.items() if v["bucket"] in ("na", "unk")],
                      "empty": [k for k in NINE if not f[k].strip()]})
    return audit, counts


def render(cards, path: Path, title: str, simple_line: str):
    out = [
        f"<!-- typed-section: {path.stem.split('-', 1)[1]} | {title} -->",
        f"<!-- typed-simple: {simple_line} -->",
        "",
    ]
    for c in cards:
        out.append("::: card")
        out.append(f"id: {c['id']}")
        out.append(f"title: {c['title']}")
        out.append(f"origin: {c['origin']}")
        if c.get("kind"):
            out.append(f"kind: {c['kind']}")
        for fld in FIELDS:
            value = c["simple"] if fld == SIMPLE else c["fields"][fld]
            out.append(f"::: field {fld}")
            if (value or "").strip():
                out.append(value)
        out.append("::: end")
        out.append("")
    path.write_text("\n".join(out) + "\n", encoding="utf-8")


def render_page(text: str, path: Path, title: str):
    path.write_text(f"<!-- typed-page: end | {title} -->\n\n{text}\n", encoding="utf-8")


def main():
    sys.path.insert(0, str(HERE))
    import taxonomy  # noqa: E402
    prefix = {sid: f"{i:02d}-{sid}.md" for i, (sid, _, _) in enumerate(taxonomy.SECTIONS, 1)}
    cards = json.loads((HERE / "cards.json").read_text(encoding="utf-8"))
    simple = json.loads((OUT / "simple.json").read_text(encoding="utf-8"))
    vpath = HERE / "verified.json"
    verified = json.loads(vpath.read_text(encoding="utf-8")) if vpath.exists() else {}

    grounded = load_grounded()
    refs_split(cards)
    audit, counts = fill(cards, simple, verified, grounded)

    by_section = defaultdict(list)
    for c in cards:
        by_section[c["section"]].append(c)
    for sid, items in by_section.items():
        title = taxonomy.SECTION_TITLE[sid]
        render(items, OUT / prefix[sid], title, simple["sections"][sid])

    # The outro lives in the split source files now; keep the committed page when the
    # single original file is absent instead of failing the whole render.
    try:
        render_page(outro_text(), OUT / "end.md", "خاتمة الكتاب")
    except FileNotFoundError:
        pass

    report = {"cards": len(cards), "buckets": dict(counts),
              "fields_total": len(cards) * len(NINE),
              "by_section": {sid: {"cards": len(v),
                                   "filled": sum(1 for c in v for k in NINE if c["fills"].get(k, {}).get("bucket") in ("text", "doc", "est")),
                                   "markers": sum(1 for c in v for k in NINE if c["fills"].get(k, {}).get("bucket") in ("na", "unk")),
                                   "empty": sum(1 for c in v for k in NINE if not c["fields"][k].strip())}
                             for sid, v in by_section.items()},
              "simple_missing": [c["id"] for c in cards if not c["simple"]],
              "doc_verified_cards": sorted({c["id"] for c in cards if any(v["bucket"] == "doc" for v in c["fills"].values())}),
              }
    (HERE / "fill-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    (HERE / "fill-audit.json").write_text(json.dumps(audit, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(report["buckets"], ensure_ascii=False))
    print("fields:", report["fields_total"], "cards:", report["cards"],
          "missing simple:", len(report["simple_missing"]))
    for sid, s in report["by_section"].items():
        print(f"  {sid:10s} cards={s['cards']:3d} filled={s['filled']:4d} markers={s['markers']:4d} empty={s['empty']:4d}")


ROUTER_IDS = {"p24-688", "p24-702", "p24-716", "p24-730", "p24-750", "p24-762"}


def outro_text() -> str:
    sys.path.insert(0, str(HERE))
    import outline  # noqa: E402
    _groups, chapters = outline.parse()
    for ch in chapters:
        if ch["key"] == "outro":
            return ch["text"].strip()
    raise SystemExit("outro chapter not found in the source")


def refs_split(cards):
    """Reference section: the six decision paths are routers, the timing table its own card."""
    for c in cards:
        if c["section"] != "refs":
            continue
        if c["id"] in ROUTER_IDS:
            c["kind"] = "router"
        if c["id"] == "p24-762":
            steps = c["fields"]["الخطوات"]
            if steps.strip():
                c["fields"]["الخطوات"] = ""
                cards.append({
                    "id": "p24-762b", "title": "جدول التقدير الزمني للتطبيق",
                    "origin": c["origin"], "chapter": c["chapter"], "line": c["line"],
                    "fields": {**{k: "" for k in NINE}, "القسم": c["fields"]["القسم"], "الخطوات": steps},
                    "langs": c["langs"], "source_text": steps, "audit": c["audit"],
                    "section": "refs", "section_title": c["section_title"],
                })


if __name__ == "__main__":
    main()
