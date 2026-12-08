#!/usr/bin/env python3
"""Render the type-based map (docs/type-map.md) from map.json."""
from __future__ import annotations
import json
import sys
from collections import Counter, OrderedDict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import taxonomy  # noqa: E402

ROOT = HERE.parents[1]
rows = json.loads((HERE / "map.json").read_text(encoding="utf-8"))
counts, words = Counter(), Counter()
for r in rows:
    counts[r["target"]] += 1
    words[r["target"]] += r["words"]

GROUP_ORDER = ["foundation", "administration", "performance", "network", "security",
               "repair", "advanced", "automation", "guides", "appendices"]
parts = OrderedDict()
for r in rows:
    parts.setdefault((r["group"], r["chapter"], r["chapter_title"]), []).append(r)
parts = OrderedDict(sorted(parts.items(), key=lambda kv: (GROUP_ORDER.index(kv[0][0]), min(x["line"] for x in kv[1]))))

out = [
    "# خريطة إعادة التنظيم بحسب النوع — الكتاب الأسود لنظام Windows",
    "",
    "> مولَّدة آلياً من `content/source/Windows_Black_Book.md` عبر `tools/typed/build_map.py`.",
    "> كل مدخل في الكتاب (فقرة مستقلة قابلة للتحويل إلى بطاقة) مسند إلى قسم واحد من الأقسام الأحد عشر.",
    "",
    "## كيف تُقرأ الخريطة",
    "",
    "- **المدخل** هو أصغر وحدة محتوى: عنوان فرعي من المستوى الخامس `#####`، أو قسم من المستوى الرابع `####` بلا عناوين فرعية تحته.",
    "- عدد المداخل: **%d** موزعة على **42** فصلاً/ملحقاً في **10** أبواب موضوعية." % len(rows),
    "- الأجزاء المرقّمة 36 جزءاً (التمهيدي + 1–34 + ملحق 13) في 9 أبواب، ويضاف إليها 6 ملاحق ختامية في الباب العاشر.",
    "",
    "## الحصيلة لكل قسم",
    "",
    "| # | القسم | المداخل | الكلمات |",
    "|---|-------|---------|---------|",
]
for key, title, desc in taxonomy.SECTIONS:
    out.append(f"| {title.split('.')[0]} | {title.split('. ',1)[1]} | {counts[key]} | {words[key]} |")
out.append(f"| — | (بلا قسم — يبقى في مكانه) | {counts['nowhere']} | {words['nowhere']} |")
out.append(f"| | **المجموع** | **{len(rows)}** | **{sum(words.values())}** |")
out += ["", "## المداخل التي لا تنتمي إلى أي قسم", "",
        "هذه ليست محتوى تعليمي بل بنية تنقّل أو مراجع ختامية؛ تبقى كما هي خارج الأقسام الأحد عشر:", ""]
for r in rows:
    if r["target"] == "nowhere":
        out.append(f"- **{r['entry']}** — {r['chapter_title']} (سطر {r['line']})")
out += ["", "## الخريطة الكاملة", ""]
for (group, chapter, title), items in parts.items():
    out.append(f"### {title}")
    out.append("")
    out.append("| القسم المصدر | المدخل | السطر | ← القسم النوعي |")
    out.append("|---|---|---|---|")
    for r in items:
        sec = r["section"] or "—"
        target = taxonomy.SECTION_TITLE.get(r["target"], "بلا قسم")
        out.append(f"| {sec} | {r['entry']} | {r['line']} | {target} |")
    out.append("")
out += [
    "## قواعد الإسناد",
    "",
    "- **الأوامر** = أمر واحد بصيغة وأمثلة ونتيجة وخطر وتراجع. أوامر Windows المدمجة أولاً.",
    "- **مشاريع مفتوحة المصدر** = البطاقة تتحدث عن مشروع خارجي (مستودع، تثبيت، إزالة) حتى لو ظهر سطر أوامر.",
    "- **الريجستري** = مفتاح أو قيمة بعينها. **الخدمات** = خدمة بعينها. **الإعدادات** = إعداد من واجهة Windows.",
    "- **المفاهيم** = شرح بلا خطوات تنفيذ. **التشخيص والإصلاح** = عَرَض أو خطأ وخطوات تشخيص وإصلاح.",
    "- **السكربتات الجاهزة** = كتلة متعددة الخطوات تُنسخ وتُنفَّذ كوحدة.",
    "- عند تعارض احتمالين، أُسند المدخل بحسب **ما تفعله البطاقة** لا بحسب الفصل الذي وُلد فيه.",
    "",
]
(ROOT / "docs" / "type-map.md").write_text("\n".join(out) + "\n", encoding="utf-8")

summary = []
summary.append(f"entries={len(rows)}")
for key, title, _ in taxonomy.SECTIONS:
    summary.append(f"{title}\t{counts[key]}\t{words[key]}")
summary.append(f"بلا قسم\t{counts['nowhere']}\t{words['nowhere']}")
(HERE / "summary.txt").write_text("\n".join(summary) + "\n", encoding="utf-8")
print("\n".join(summary))
print("wrote docs/type-map.md", len("\n".join(out)), "chars")
