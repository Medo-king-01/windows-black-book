#!/usr/bin/env python3
"""Print cards from a typed section file for inspection: python3 show_cards.py 09-web 2"""
import re, sys
from pathlib import Path
FIELDS=["القسم","نسخة ويندوز","مستوى الخطر","المتطلبات","الخطوات","الأمر أو المسار","النتيجة المتوقعة","التراجع","المصدر"]
def cards(p):
    t=Path(p).read_text(encoding='utf-8'); out=[]
    for ch in re.split(r"^::: card$",t,flags=re.M)[1:]:
        body=ch.split("::: end")[0]; cut=body.index("::: field ")
        meta=dict(re.findall(r"^(\w+): (.+)$",body[:cut],flags=re.M))
        parts=re.split(r"^::: field (.+)$",body[cut:],flags=re.M)
        out.append((meta,{parts[i].strip():parts[i+1].strip() for i in range(1,len(parts),2)}))
    return out
if __name__=="__main__":
    stem=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 2
    skip=int(sys.argv[3]) if len(sys.argv)>3 else 0
    cs=cards(f'content/typed/{stem}.md'); print('#'*20,stem,len(cs),'cards')
    for meta,f in cs[skip:skip+n]:
        print('---',meta['id'],'|',meta['title'][:90])
        for k in FIELDS[1:]:
            v=' '.join(f.get(k,'').split()); print(f'   {k:18s}: {v[:150] if v else "—"}')
