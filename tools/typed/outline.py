#!/usr/bin/env python3
"""Parse content/source/Windows_Black_Book.md into group -> chapter -> section -> entry tree.

Read-only structural pass used by the type-based reorganization (Phase 1).
"""
from __future__ import annotations
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "content" / "source" / "Windows_Black_Book.md"

GROUP_RE = re.compile(r"^## (.*?) <!-- book-group:([\w-]+) -->$")
CHAPTER_RE = re.compile(r"^\s*<!-- book-chapter:([\w+-]+) -->\s*$")
H_RE = re.compile(r"^(#{2,5}) (.+)$")
FENCE_RE = re.compile(r"^\s*(```+|~~~+)\s*([\w+-]*)")

REGISTRY_RE = re.compile(r"HKEY_|HKLM|HKCU|HKCR|HKU\\|HKCC|Computer\\\\HKEY", re.I)
UI_RE = re.compile(r"Settings\s*→|الإعدادات\s*→|لوحة التحكم|Control Panel|Settings >|إعدادات النظام|Options\s*→|خصائص النظام")
SERVICE_RE = re.compile(r"services\.msc|sc\s+(config|query|start|stop)|Get-Service|Set-Service|New-Service|الخدمة|خدمات النظام|service\b", re.I)
SHORTCUT_RE = re.compile(r"Ctrl\s*\+|Alt\s*\+|Shift\s*\+|Win\s*\+|Win\+|اختصار|اختصارات|shortcut|hotkey", re.I)
URL_RE = re.compile(r"https?://[^\s)\]>]+")
GITHUB_RE = re.compile(r"github\.com", re.I)
SCRIPT_RE = re.compile(r"\.ps1|\.bat\b|\.cmd\b|سكربت|script|#!/|param\(", re.I)
DIAG_RE = re.compile(r"تشخيص|فحص|إصلاح|SFC|DISM\s*/RestoreHealth|Event Viewer|eventvwr|chkdsk|Blue Screen|الشاشة الزرقاء|symptom|الأعراض|المشكلة|سبب", re.I)
CONCEPT_RE = re.compile(r"فهم|مفهوم|لماذا|الفرق بين|بنية|كيف يعمل|متى|قاعدة|مبدأ|خلاصة|نظرة", re.I)


def parse():
    lines = SRC.read_text(encoding="utf-8").splitlines()
    groups: list[dict] = []
    chapters: list[dict] = []
    g = None
    ch = None
    sec = None
    ent = None
    in_fence = False
    fence_lang = ""
    pending_chapter_key = None
    for idx, line in enumerate(lines):
        m = GROUP_RE.match(line.strip())
        if m:
            g = {"id": m.group(2), "title": m.group(1).strip(), "line": idx + 1, "chapters": []}
            groups.append(g)
            ch = sec = ent = None
            continue
        m = CHAPTER_RE.match(line)
        if m:
            pending_chapter_key = m.group(1)
            continue
        fm = FENCE_RE.match(line)
        if fm:
            if not in_fence:
                in_fence = True
                fence_lang = fm.group(2).strip().lower()
            else:
                in_fence = False
                fence_lang = ""
            target = ent or sec or ch
            if target is not None:
                target["lines"].append(line)
                target["code_lines"].append(line)
                if fence_lang:
                    target["langs"].add(fence_lang)
            continue
        hm = H_RE.match(line)
        if hm and not in_fence:
            level = len(hm.group(1))
            title = hm.group(2).strip()
            if level == 3 and pending_chapter_key:
                ch = {"key": pending_chapter_key, "title": title, "line": idx + 1,
                      "group": g["id"] if g else None, "sections": [], "lines": [], "code_lines": [], "langs": set()}
                chapters.append(ch)
                g["chapters"].append(ch["key"])
                pending_chapter_key = None
                sec = ent = None
                continue
            if level == 4:
                sec = {"title": title, "line": idx + 1, "entries": [], "lines": [], "code_lines": [], "langs": set()}
                ch["sections"].append(sec)
                ent = None
                continue
            if level == 5:
                if sec is None:
                    # A ##### entry with no #### parent: keep it addressable without
                    # inventing a section that the reader would show.
                    sec = {"title": "", "line": idx + 1, "entries": [], "lines": [],
                           "code_lines": [], "langs": set(), "synthetic": True}
                    ch["sections"].append(sec)
                ent = {"title": title, "line": idx + 1, "lines": [], "code_lines": [], "langs": set()}
                sec["entries"].append(ent)
                continue
        target = ent or sec or ch
        if target is not None:
            target["lines"].append(line)
    for container in chapters:
        for node in [container, *container["sections"], *[e for s in container["sections"] for e in s["entries"]]]:
            node["text"] = "\n".join(node["lines"]).strip()
            node["langs"] = sorted(node["langs"])
            node["code_text"] = "\n".join(node["code_lines"])
            node["words"] = len(re.findall(r"\S+", node["text"]))
            node["code_words"] = len(re.findall(r"\S+", node["code_text"]))
    return groups, chapters


if __name__ == "__main__":
    groups, chapters = parse()
    out = {"groups": groups, "chapters": chapters}
    print(f"groups={len(groups)} chapters={len(chapters)}")
    print(f"sections={sum(len([s for s in c['sections'] if not s.get('synthetic')]) for c in chapters)}")
    print(f"entries={sum(len(s['entries']) for c in chapters for s in c['sections'])}")
    print(f"loose_sections={sum(len([s for s in c['sections'] if s.get('synthetic')]) for c in chapters)}")
    (Path(__file__).parent / "outline.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
