import json, collections, re, glob
from pathlib import Path

ROOT = Path("/tmp/wbb")
audit = json.loads((ROOT / "tools/typed/fill-audit.json").read_text(encoding="utf-8"))
SECTIONS = [
    ("concepts", "1. المفاهيم الأساسية"),
    ("settings", "2. الإعدادات"),
    ("commands", "3. الأوامر"),
    ("services", "4. الخدمات"),
    ("registry", "5. الريجستري"),
    ("shortcuts", "6. الاختصارات"),
    ("apps", "7. البرامج"),
    ("oss", "8. أدوات مفتوحة المصدر"),
    ("web", "9. مواقع وأدوات ويب"),
    ("scripts", "10. السكربتات الجاهزة"),
    ("repair", "11. الإصلاح والصيانة"),
    ("refs", "12. مراجع وخرائط"),
]
SECTION_FILE = {
    "concepts": "01-concepts", "settings": "02-settings", "commands": "03-commands",
    "services": "04-services", "registry": "05-registry", "shortcuts": "06-shortcuts",
    "apps": "07-apps", "oss": "08-oss", "web": "09-web", "scripts": "10-scripts",
    "repair": "11-repair", "refs": "12-refs",
}


def basis(rule):
    parts = rule.split(":", 2)
    if parts[1] == "doc":
        return "مصدر رسمي: " + (parts[2] if len(parts) > 2 else "Microsoft Learn")
    if parts[1] == "src":
        return "من نص البطاقة نفسها"
    if parts[1] == "est":
        return "تقدير (معرفة عامة عن Windows)"
    return "لا ينطبق"


rows = collections.defaultdict(list)
counts = collections.Counter()
for row in audit:
    for field, info in row["fills"].items():
        if not info["rule"].startswith("grounded:"):
            continue
        b = info["rule"].split(":")[1]
        counts[b] += 1
        rows[row["section"]].append((row["id"], row["title"], field,
                                     " ".join(info["value"].split()), basis(info["rule"])))

# fields still «غير مذكور في المصدر» in the rendered book
refused = collections.defaultdict(list)
for sid, fname in SECTION_FILE.items():
    txt = (ROOT / "content/typed" / (fname + ".md")).read_text(encoding="utf-8")
    for block in txt.split("::: card")[1:]:
        m = re.search(r"id:\s*(\S+)", block)
        if not m:
            continue
        cid = m.group(1)
        title = re.search(r"title:\s*(.+)", block)
        for part in re.split(r"::: field ", block)[1:]:
            fld, _, body = part.partition("\n")
            if body.split("::: end")[0].strip().startswith("غير مذكور"):
                refused[sid].append((cid, (title.group(1) if title else "")[:40], fld.strip()))

tot_refused = sum(len(v) for v in refused.values())
out = ["# تقرير الحقول المملوءة: كل الأقسام", ""]
out.append("النطاق: البطاقات اللي كانت فيها حقول فاضية في الأقسام 1–12 من الكتاب.")
out.append("")
out.append("## الخلاصة")
out.append("")
out.append(f"- حقول مملوءة (قيمة فعلية أو «لا ينطبق» بجملة تشرح السبب): **{sum(counts.values())}**")
out.append(f"- من مصدر رسمي في خانة «المصدر» (Microsoft Learn / support / موقع المطوّر): **{counts['doc']}**")
out.append(f"- من نص البطاقة نفسها: **{counts['src']}**")
out.append(f"- مملوءة كتقدير معلَّم بـ (تقدير): **{counts['est']}**")
out.append(f"- حقول «لا ينطبق» أُضيفت بجملة تشرح السبب: **{counts['na']}**")
out.append(f"- حقول سُيبت فاضية (غير مذكور في المصدر): **{tot_refused}**")
out.append("")
out.append("كل قيمة (تقدير) ظاهرة في الموقع نفسه بجانب القيمة، فتُراجع من نظرة واحدة.")
out.append("")
out.append("## الحصيلة لكل قسم")
out.append("")
out.append("| القسم | حقول مملوءة | من مصدر | من نص البطاقة | تقدير | لا ينطبق | فاضية |")
out.append("| --- | --- | --- | --- | --- | --- | --- |")
for sid, title in SECTIONS:
    c = collections.Counter(r[4].split(":")[0] for r in rows.get(sid, []))
    n = len(rows.get(sid, []))
    doc = sum(1 for r in rows.get(sid, []) if r[4].startswith("مصدر رسمي"))
    src = sum(1 for r in rows.get(sid, []) if r[4].startswith("من نص البطاقة"))
    est = sum(1 for r in rows.get(sid, []) if r[4].startswith("تقدير"))
    na = sum(1 for r in rows.get(sid, []) if r[4].startswith("لا ينطبق"))
    out.append(f"| {title} | {n} | {doc} | {src} | {est} | {na} | {len(refused.get(sid, []))} |")
out.append("")

for sid, title in SECTIONS:
    items = rows.get(sid, [])
    if not items:
        continue
    out.append(f"## {title}: {len(items)} حقل")
    out.append("")
    out.append("| البطاقة | الحقل | القيمة المضافة | الأساس |")
    out.append("| --- | --- | --- | --- |")
    for cid, ctitle, field, value, b in items:
        value = value.replace("|", "/")[:170]
        b = b.replace("|", "/")
        out.append(f"| `{cid}` {ctitle[:40]} | {field} | {value} | {b} |")
    out.append("")

out.append("## حقول تُركت فارغة")
out.append("")
out.append("| القسم | البطاقة | الحقل | السبب |")
out.append("| --- | --- | --- | --- |")
for sid, title in SECTIONS:
    for cid, ctitle, fld in refused.get(sid, []):
        if fld == "المصدر":
            why = "البطاقة نفسها مفيش فيها مرجع خارجي، ومش هأضيف رابط مش متأكد إنه بيغطي القيمة"
        elif sid == "apps" and cid.startswith("p32-"):
            why = "البطاقة جدول مقارنة لعدة برامج؛ القيمة بتختلف لكل برنامج فمفيش قيمة واحدة صحيحة"
        else:
            why = "مفيش مصدر يثبت قيمة محددة للحقل"
        out.append(f"| {title.split('.')[0]} | `{cid}` {ctitle} | {fld} | {why} |")
out.append("")
(ROOT / "docs/filled-fields-report.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("wrote docs/filled-fields-report.md", sum(counts.values()), dict(counts), "refused", tot_refused)
