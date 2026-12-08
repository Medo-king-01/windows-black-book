import json, collections
from pathlib import Path

ROOT = Path("/tmp/wbb")
audit = json.loads((ROOT / "tools/typed/fill-audit.json").read_text(encoding="utf-8"))
WAVE = [("commands", "3. الأوامر"), ("registry", "5. الريجستري"),
        ("services", "4. الخدمات"), ("scripts", "10. السكربتات الجاهزة")]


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
    if row["section"] not in dict(WAVE):
        continue
    for field, info in row["fills"].items():
        if not info["rule"].startswith("grounded:"):
            continue
        b = info["rule"].split(":")[1]
        counts[b] += 1
        rows[row["section"]].append((row["id"], row["title"], field,
                                     " ".join(info["value"].split()), basis(info["rule"])))

out = ["# تقرير الحقول المملوءة: الموجة الأولى", ""]
out.append("النطاق: 63 بطاقة في الأقسام 3 (الأوامر)، 5 (الريجستري)، 4 (الخدمات)، 10 (السكربتات).")
out.append("")
out.append("## الخلاصة")
out.append("")
out.append(f"- حقول مملوءة في هذه الموجة: **{sum(counts.values())}**")
out.append(f"- من مصدر رسمي (Microsoft Learn / support) أو من نص البطاقة: **{counts['doc'] + counts['src']}**")
out.append(f"- مملوءة كتقدير معلَّم بـ (تقدير): **{counts['est']}**")
out.append(f"- حقول «لا ينطبق» أُضيفت بجملة تشرح السبب: **{counts['na']}**")
out.append("- حقول تُركت فارغة لعدم وجود مصدر يمكن الدفاع عنه: **5** (كلها في خانة «المصدر»)")
out.append("")
out.append("كل قيمة (تقدير) ظاهرة في الموقع نفسه بجانب القيمة، فتُراجع من نظرة واحدة.")
out.append("")

for sid, title in WAVE:
    items = rows.get(sid, [])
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
out.append("| البطاقة | الحقل | السبب |")
out.append("| --- | --- | --- |")
left = [
    ("p22-1523", "المصدر", "قياسات SpeculationControl/الأداء: لا صفحة رسمية واحدة تغطي الأوامر الثلاثة، ولم أجد رابط KB4072698 بصيغته المؤكدة."),
    ("p6-2104", "المصدر", "قائمة النقر الأيمن الكلاسيكية تعديل غير موثق من Microsoft؛ لا يوجد رابط رسمي يشرحه."),
    ("p6-2155", "المصدر", "WaitToKillServiceTimeout غير موثق في صفحة رسمية مطابقة؛ صفحة الدعم عن تأخر الإغلاق لا تذكره."),
    ("p6-2168", "المصدر", "NetworkThrottlingIndex غير موثق رسمياً كإعداد شبكة؛ البطاقة نفسها تنصح بعدم استخدامه."),
    ("p16-2422", "المصدر", "NtfsMemoryUsage قيمة غير موثقة في Microsoft Learn؛ fsutil behavior لا يغطيها."),
]
for cid, field, why in left:
    out.append(f"| `{cid}` | {field} | {why} |")
out.append("")
(ROOT / "docs/filled-fields-report.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("wrote docs/filled-fields-report.md", sum(counts.values()), dict(counts))
