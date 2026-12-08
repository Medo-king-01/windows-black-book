import json, collections
audit = json.load(open("/tmp/wbb/tools/typed/fill-audit.json", encoding="utf-8"))
wave = {"commands", "registry", "services", "scripts"}
out = []
for row in audit:
    if row["section"] not in wave:
        continue
    fills = row["fills"]
    src = fills.get("المصدر", {}).get("value", "")
    url = src.strip().split()[0] if src.strip().startswith("http") else ""
    if not url and "grounded:doc:" in fills.get("المصدر", {}).get("rule", ""):
        url = fills["المصدر"]["rule"].split(":", 2)[2]
    est = [f for f in ("نسخة ويندوز", "التراجع") if fills.get(f, {}).get("rule") == "grounded:est"]
    if url and est:
        out.append((row["id"], row["section"], url, est))
print(len(out))
for o in out:
    print(o[0], o[1], ",".join(o[3]), o[2])
