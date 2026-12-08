#!/usr/bin/env python3
"""Rebuild data/generated/book.js from the reorganized, deduplicated Markdown edition.
Run from any directory: python3 tools/build_merged.py
"""
from __future__ import annotations
import html as htmlmod
import json
import re
import sys
from pathlib import Path

from markdown_it import MarkdownIt
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name
from pygments.util import ClassNotFound

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "content" / "source" / "Windows_Black_Book.md"
OUT = ROOT / "data" / "generated" / "book.js"

if not SRC.exists() or not OUT.exists():
    raise SystemExit("يلزم وجود مصدر الكتاب وdata/generated/book.js قبل البناء.")
raw_js = OUT.read_text(encoding="utf-8").strip()
prefix = "window.BOOK = "
if not raw_js.startswith(prefix):
    raise SystemExit("تنسيق data/book.js غير متوقع.")
book = json.loads(raw_js[len(prefix):].removesuffix(";"))
lines = SRC.read_text(encoding="utf-8").splitlines()

# The Markdown source is the single source of truth for chapter and group order.
# Stable book-chapter comments preserve route IDs independently of visible titles.
chapter_markers = []
for i, line in enumerate(lines):
    match = re.fullmatch(r"\s*<!-- book-chapter:([\w+-]+) -->\s*", line)
    if match:
        chapter_markers.append((i, match.group(1)))
if len(chapter_markers) != len(book["chapters"]):
    raise SystemExit(f"عدد علامات الفصول {len(chapter_markers)} لا يطابق الفهرس {len(book['chapters'])}.")
if len({key for _, key in chapter_markers}) != len(chapter_markers) or {key for _, key in chapter_markers} != set(book["chapters"]):
    raise SystemExit("علامات الفصول تحتوي مفتاحاً مكرراً أو غير معروف.")
chunks = {}
group_marker_lines = [i for i, line in enumerate(lines) if re.fullmatch(r"## .* <!-- book-group:[\w-]+ -->", line.strip())]
for pos, (marker_line, key) in enumerate(chapter_markers):
    boundaries = [chapter_markers[pos + 1][0]] if pos + 1 < len(chapter_markers) else [len(lines)]
    boundaries.extend(i for i in group_marker_lines if i > marker_line)
    end = min(boundaries)
    chapter_heading = next((j for j in range(marker_line + 1, end) if lines[j].startswith("### ")), None)
    if chapter_heading is None:
        raise SystemExit(f"علامة الفصل {key} لا تتبعها ترويسة فصل.")
    chunks[key] = lines[chapter_heading + 1:end]

# Metadata/icons remain builder-owned, while IDs, names, and membership/order
# are read from the source's visible group headings and chapter markers.
GROUP_META = {
    "foundation": ("flag", "تهيئة Windows ومفاهيمه الأساسية."),
    "administration": ("wrench", "أدوات الإدارة وإعداد النظام."),
    "performance": ("gauge", "القياس والأداء والتخصيص والعتاد."),
    "network": ("wifi", "الشبكات والاتصال."),
    "security": ("shield", "الأمن والحماية والمراقبة."),
    "repair": ("wrench", "التشخيص والصيانة والإصلاح."),
    "advanced": ("layers", "البيئات الافتراضية وميزات Windows الحديثة والنشر."),
    "automation": ("terminal", "الأتمتة وسير العمل."),
    "guides": ("grid", "الأدلة العملية."),
    "appendices": ("grid", "الملاحق والمراجع الختامية."),
}
GROUPS = []
current_group = None
for line in lines:
    group_match = re.fullmatch(r"## (.*?) <!-- book-group:([\w-]+) -->", line.strip())
    if group_match:
        group_id = group_match.group(2)
        if group_id not in GROUP_META:
            raise SystemExit(f"معرّف جزء غير معروف في المصدر: {group_id}")
        icon, desc = GROUP_META[group_id]
        current_group = {"id":group_id,"title":group_match.group(1),"desc":desc,"icon":icon,"chapters":[]}
        GROUPS.append(current_group)
        continue
    chapter_match = re.fullmatch(r"\s*<!-- book-chapter:([\w+-]+) -->\s*", line)
    if chapter_match:
        if current_group is None:
            raise SystemExit("علامة فصل خارج أي جزء في المصدر.")
        current_group["chapters"].append(chapter_match.group(1))
all_keys = [k for g in GROUPS for k in g["chapters"]]
if sorted(all_keys) != sorted(book["chapters"]):
    raise SystemExit(f"توزيع الأبواب غير مكتمل: {set(book['chapters']) ^ set(all_keys)}")
book["groups"] = GROUPS

md = MarkdownIt("commonmark", {"html": False, "breaks": True}).enable("table").enable("strikethrough")
fmt = HtmlFormatter(nowrap=True, classstyle=False)
stats = {"code": 0, "tables": 0}
LANG_ALIAS = {"cmd":"batch","ps":"powershell","ps1":"powershell","reg":"registry"}
LANG_LABEL = {"cmd":"CMD","batch":"Batch","powershell":"PowerShell","reg":"Registry","bash":"Bash","ini":"INI","json":"JSON","xml":"XML","yaml":"YAML","text":"نص"}

def render_fence(self, tokens, idx, options, env):
    tok = tokens[idx]
    lang = (tok.info or "").strip().split()[0].lower() if tok.info else ""
    code = tok.content.rstrip("\n")
    stats["code"] += 1
    if lang:
        try:
            body = highlight(code, get_lexer_by_name(LANG_ALIAS.get(lang, lang)), fmt)
        except ClassNotFound:
            body = htmlmod.escape(code)
        label = LANG_LABEL.get(lang, lang.upper())
        return (f'<figure class="code" data-lang="{htmlmod.escape(lang)}"><figcaption><span class="lang">{htmlmod.escape(label)}</span>'
                '<button class="copy" type="button" aria-label="نسخ الكود">نسخ</button></figcaption>'
                f'<pre dir="ltr"><code>{body}</code></pre></figure>\n')
    return ('<figure class="code plain"><figcaption><span class="lang">نص</span>'
            '<button class="copy" type="button" aria-label="نسخ">نسخ</button></figcaption>'
            f'<pre dir="auto"><code>{htmlmod.escape(code)}</code></pre></figure>\n')
md.add_render_rule("fence", render_fence)
md.add_render_rule("code_block", render_fence)

def strip_tags(text: str) -> str:
    return htmlmod.unescape(re.sub(r"<[^>]+>", " ", text))

def chapter_html(key: str, body_lines: list[str], title: str):
    # Trim separators at chapter boundaries without altering fenced code.
    body=[]; fenced=False
    for line in body_lines:
        if line.lstrip().startswith("```") or line.lstrip().startswith("~~~"):
            fenced = not fenced
        if not fenced and line.strip() == "---":
            continue
        body.append(line)
    source="\n".join(body).strip()
    tokens=md.parse(source)
    sections=[]; sec_no=0; sub_no=0; paired_heading_level=None
    for i,tok in enumerate(tokens):
        if tok.type == "table_open": stats["tables"] += 1
        if tok.type == "heading_close":
            if paired_heading_level is not None:
                tok.tag=f"h{paired_heading_level}"
                paired_heading_level=None
            continue
        if tok.type != "heading_open": continue
        inline=tokens[i+1] if i+1<len(tokens) else None
        heading=inline.content.strip() if inline else ""
        level=int(tok.tag[1])
        # Reorganization raised Markdown heading depth by one level; restore
        # article hierarchy for rendered chapters and keep imported cards nested.
        level=max(3,min(level-1,6))
        tok.tag=f"h{level}"
        paired_heading_level=level
        if level==3:
            sec_no+=1; sub_no=0; sid=f"{key}-s{sec_no}"
            sections.append({"id":sid,"lvl":3,"title":re.sub(r"[`*_]","",heading)})
        else:
            sub_no+=1; sid=f"{key}-s{sec_no}-{sub_no}"
        tok.attrSet("id",sid)
    html=md.renderer.render(tokens,md.options,{})
    html=html.replace("<table>",'<div class="table-wrap"><table>').replace("</table>","</table></div>")
    # Color-coded callouts (preserve the text and safety markers).
    classes={"🔴":"danger","⚠️":"warn","💡":"tip","📚":"ref","🟢":"safe","🟡":"caution","📌":"note"}
    def style_quote(m):
        plain=strip_tags(m.group(1))
        cls=""
        for icon, name in classes.items():
            if icon in plain[:60]: cls=name; break
        return f'<blockquote class="callout {cls}">{m.group(1)}</blockquote>'
    html=re.sub(r"<blockquote>(.*?)</blockquote>",style_quote,html,flags=re.S)
    # Render markdown task lists as persisted checkboxes in the reader.
    html=re.sub(r"<li>\[( |x|X)\]\s*",lambda m:'<li class="task"><label><input type="checkbox"'+(' checked' if m.group(1).strip() else '')+'><span>',html)
    html=re.sub(r'(<li class="task"><label><input[^>]*><span>.*?)</li>',lambda m:m.group(1)+'</span></label></li>',html,flags=re.S)
    # Link in-text references to the corresponding part, outside code and anchors.
    chunks=re.split(r'(<pre.*?</pre>|<a\b[^>]*>.*?</a>|<h[3-6]\b[^>]*>.*?</h[3-6]>)',html,flags=re.S)
    for j in range(0,len(chunks),2):
        chunks[j]=re.sub(r"الجزء (\d{1,2})(?!\d|\.)",lambda m:f'<a class="xref" href="#/c/p{m.group(1)}">الجزء {m.group(1)}</a>' if f"p{m.group(1)}" in book["chapters"] else m.group(0),chunks[j])
    html="".join(chunks)
    words=len(re.findall(r"\S+",strip_tags(html)))
    chapter=book["chapters"][key]
    chapter["html"]=html
    chapter["sections"]=sections
    chapter["subs"]=max(0,sum(1 for t in tokens if t.type=="heading_open")-len(sections))
    chapter["words"]=words

for key, body in chunks.items():
    chapter_html(key, body, book["chapters"][key]["title"])

cli_cards=0
in_cli_section=False
for line in SRC.read_text(encoding="utf-8").splitlines():
    if line.startswith("#### أوامر CLI إضافية مُدمجة من الموسوعة"):
        in_cli_section=True
    elif in_cli_section and (line.startswith("#### ") or line.startswith("### ")):
        in_cli_section=False
    if in_cli_section and line.startswith("##### "):
        cli_cards+=1
if cli_cards==0:
    raise SystemExit("فشل التحقق: لم تُعثر على بطاقات CLI مدمجة.")

book["meta"]["version"]="5.1"
book["meta"]["cliCards"]=cli_cards
book["meta"]["versionNote"]=f"5.1 — إعادة تنظيم موضوعي ودمج {cli_cards} بطاقة CLI فريدة"
book["meta"]["subtitle"]="دليل مُعاد التنظيم للتحسين المتقدم وإدارة النظام"
book["meta"]["compat"]="Windows 10/11 عند انطباق الخطوة؛ تحقق من الدعم والإصدار والطبعة والجهاز"
book["meta"]["updated"]="7 ديسمبر 2026 (مراجعة تحريرية مستمرة) | المحتوى الأصلي: مايو 2026"
# Keep the reader's home-page safety checklist and legend aligned with the
# reviewed source instead of carrying forward legacy, unconditional prompts.
front=[]
for line in SRC.read_text(encoding="utf-8").splitlines():
    if line.startswith("## الجزء الأول —"):
        break
    front.append(line)
try:
    check_start=front.index("### فحوص السلامة قبل أي تغيير مؤثر")+1
    check_end=next(i for i in range(check_start,len(front)) if front[i].startswith("### "))
except (ValueError, StopIteration):
    raise SystemExit("فشل التحقق: لم يُعثر على قسم فحوص السلامة في مقدمة المصدر.")
checklist=[md.renderInline(m.group(1).strip()) for line in front[check_start:check_end]
           if (m:=re.match(r"^- \[ \] (.+)$",line.strip()))]
if not checklist:
    raise SystemExit("فشل التحقق: قائمة فحوص السلامة في المصدر فارغة.")
book["meta"]["checklist"]=checklist
book["meta"]["legend"]=[
    {"sym":"⚠️","text":"تحذير - قد يسبب مشاكل"},
    {"sym":"🔴","text":"خطر - قد يعطل النظام"},
    {"sym":"🟡","text":"احترس - يتطلب فهمًا عميقًا"},
    {"sym":"🟢","text":"منخفض المخاطر عادةً ضمن الشروط الموضحة؛ اقرأ التعليمات ولا يعني انعدام المخاطر"},
    {"sym":"💡","text":"نصيحة إضافية"},
    {"sym":"📚","text":"مرجع تقني رسمي"},
]
book["meta"]["howto"]=[
    "ابدأ بالإعدادات المدمجة والفحوصات غير المدمرة، ثم انتقل إلى الخطوات المتقدمة عند الحاجة.",
    "حدد هدفك من خريطة القرار، وراجع التحذير والتوافق ومسار التراجع في القسم نفسه.",
    "الخطوات الإدارية ليست لازمة لكل قارئ؛ نفّذ فقط ما يلائم جهازك وخبرتك." ,
]
book["stats"]={
    "chapters":len(book["chapters"]),
    "sections":sum(len(c["sections"]) for c in book["chapters"].values()),
    "code":stats["code"],
    "tables":stats["tables"],
}

# Fail the build early if a chapter, anchor, group, or in-book link is broken.
all_group_keys=[key for group in book["groups"] for key in group["chapters"]]
if len(all_group_keys)!=len(set(all_group_keys)) or set(all_group_keys)!=set(book["chapters"]):
    raise SystemExit("فشل التحقق: مجموعة الفصول تحتوي على تكرار أو فصل غير مصنّف.")
for key,chapter in book["chapters"].items():
    if not chapter["title"].strip() or not chapter["html"].strip():
        raise SystemExit(f"فشل التحقق: بيانات الفصل {key} فارغة.")
    ids=re.findall(r'\bid="([^"]+)"',chapter["html"])
    if len(ids)!=len(set(ids)):
        raise SystemExit(f"فشل التحقق: معرّف متكرر في الفصل {key}.")
    if any(section["id"] not in ids or not section["title"].strip() for section in chapter["sections"]):
        raise SystemExit(f"فشل التحقق: قسم أو عنوان مفقود في الفصل {key}.")
    for route in re.findall(r'href="#/c/([^"]+)"',chapter["html"]):
        parts=route.split("/")
        if parts[0] not in book["chapters"]:
            raise SystemExit(f"فشل التحقق: رابط داخلي غير موجود #{route} في {key}.")
        if len(parts)>1 and parts[1] and parts[1] not in re.findall(r'\bid="([^"]+)"',book["chapters"][parts[0]]["html"]):
            raise SystemExit(f"فشل التحقق: مرساة غير موجودة #{route} في {key}.")
for decision in book["decisions"]:
    for target in decision["to"]:
        if target["c"] not in book["chapters"]:
            raise SystemExit(f"فشل التحقق: وجهة خريطة القرار {target['c']} غير موجودة.")
        if target["s"] and target["s"] not in re.findall(r'\bid="([^"]+)"',book["chapters"][target["c"]]["html"]):
            raise SystemExit(f"فشل التحقق: مرساة خريطة القرار {target['s']} غير موجودة.")

# Type-based sections (content/typed/*.md) live beside the topic chapters: the
# chapter/groups contract above is untouched, so existing routes keep working.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from typed_cards import build as build_typed  # noqa: E402

book["typed"] = build_typed(ROOT / "content" / "typed")

# Old topic chapters are no longer rendered: every #/c/<chapter> link redirects to the
# typed section that now holds that chapter's content ('' means the typed index).
assignment = json.loads((ROOT / "tools" / "typed" / "assignment.json").read_text(encoding="utf-8"))
votes = {}
for table in ("sections", "entries"):
    for key, section_id in assignment[table].items():
        chapter_key = key.split("|")[0]
        votes.setdefault(chapter_key, {})
        votes[chapter_key][section_id] = votes[chapter_key].get(section_id, 0) + 1
for chapter_key, section_id in assignment["chapters"].items():
    votes.setdefault(chapter_key, {})[section_id] = 10 ** 6  # an explicit chapter assignment wins
chapter_map = {}
for chapter_key in book["chapters"]:
    ranked = sorted(votes.get(chapter_key, {}).items(), key=lambda kv: -kv[1])
    chosen = ranked[0][0] if ranked else ""
    chapter_map[chapter_key] = "" if chosen == "nowhere" else chosen
book["typed"]["chapterMap"] = chapter_map

# What the site serves now, for the home page counters.
typed_md = "".join(p.read_text(encoding="utf-8") for p in sorted((ROOT / "content" / "typed").glob("[0-9]*.md")))
book["typed"]["stats"]["code"] = typed_md.count("```") // 2
book["typed"]["stats"]["tables"] = len(re.findall(r"^\|[-: |]+\|$", typed_md, flags=re.M))

OUT.write_text("window.BOOK = "+json.dumps(book,ensure_ascii=False,separators=(",",":"))+";\n",encoding="utf-8")
print(f"Updated {OUT.relative_to(ROOT)}: {len(book['chapters'])} chapters; {book['stats']['sections']} sections; {stats['code']} code blocks; {stats['tables']} tables")
print(f"Typed sections: {book['typed']['stats']['sections']} sections; {book['typed']['stats']['cards']} cards; {book['typed']['stats']['emptyFields']} empty fields")
