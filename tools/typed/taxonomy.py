#!/usr/bin/env python3
"""Type-based section taxonomy (approved 11 sections) and entry-level classification rules.

An *entry* is the atomic card unit of the book:
  - a `#####` sub-heading (230 of them), or
  - a `####` section that has no `#####` children (the section is the card).

Classification is rule-based and auditable; every rule is a keyword/shape test over
the entry's own text. Entries whose rule fit is weak are listed in OVERRIDES so the
decision is explicit rather than silently guessed.
"""
from __future__ import annotations
import json
import re
from pathlib import Path

_MANIFEST = Path(__file__).resolve().parents[2] / "content" / "typed" / "sections.json"
SECTIONS = [(s["id"], s["title"], s["desc"]) for s in json.loads(_MANIFEST.read_text(encoding="utf-8"))["sections"]]

SECTION_TITLE = {key: title for key, title, _ in SECTIONS}

# Third-party open-source tools that appear as CLI encyclopedia cards. The card is
# about the project (repo, install, removal), so it belongs to the OSS section even
# though it shows a command line.
OSS_TOOLS = {
    "fastfetch", "handle", "gsudo", "dust", "du", "sigcheck", "accesschk", "nmap", "gping",
    "exiftool", "ripgrep", "fd", "restic", "rclone", "gitleaks", "age", "7z", "hyperfine",
    "jq", "scoop", "fzf", "croc", "ffmpeg", "bat", "pktmon", "wpr", "logman",
}
# Windows-shipped commands that must stay in الأوامر even when a tool name is close.
BUILTIN_COMMANDS = {
    "robocopy", "certutil", "attrib", "mklink", "fsutil", "tar", "quser", "fc", "subst", "tree",
    "typeperf", "tracerpt", "powercfg", "compact", "chkdsk", "vssadmin", "diskpart", "pnputil",
    "driverquery", "tasklist", "sc", "wevtutil", "w32tm", "reagentc", "auditpol", "secedit",
    "cmdkey", "net", "whoami", "arp", "pathping", "netsh", "curl", "dism", "forfiles", "winget",
}

REGISTRY_RE = re.compile(r"HKEY_|HKLM|HKCU|HKCR|HKU\\|HKCC|Computer\\HKEY|\breg(\.exe)?\s+(add|query|delete|import|export)\b", re.I)
SERVICE_RE = re.compile(r"\bsc(\.exe)?\s+(config|stop|start|query|failure|qc)\b|services\.msc|Get-Service|Set-Service|New-Service|Start-Service|Stop-Service", re.I)
UI_RE = re.compile(r"Settings\s*→|Settings\s*>|الإعدادات\s*→|لوحة التحكم|Control Panel|Options\s*→|خصائص|Properties\s*→|NVIDIA Control Panel|AMD Software|Registry Editor|gpedit|Group Policy")
SHORTCUT_RE = re.compile(r"`?(Ctrl|Alt|Shift|Win)\s*\+\s*[A-Za-z0-9]|اختصار|اختصارات", re.I)
SCRIPT_RE = re.compile(r"\.ps1\b|\.bat\b|\.cmd\b|param\s*\(|function\s+\w+|foreach\s*\(|#Requires", re.I)
DIAG_RE = re.compile(r"تشخيص|استكشاف|حل المشكل|الأعراض|أعراض|الشاشة الزرقاء|BSOD|لا يعمل|يتوقف|بطء|تعليق|فشل|خطأ\s|أخطاء|إصلاح|استرداد|Event Viewer|eventvwr|Reliability|PSR|resmon", re.I)
CONCEPT_RE = re.compile(r"فهم|مفهوم|لماذا|الفرق بين|بنية|كيف يعمل|متى|قواعد|القاعدة|خلاصة|نظرة|مبادئ|مبادئ|أسئلة|FAQ|ملاحظات", re.I)


def snippet_features(text: str, code_text: str, langs: list[str]) -> dict:
    return {
        "has_code": bool(code_text.strip()),
        "langs": langs,
        "code_words": len(re.findall(r"\S+", code_text)),
        "fences": len(re.findall(r"^\s*(```|~~~)", text, re.M)) // 2,
        "registry": bool(REGISTRY_RE.search(text)),
        "service": bool(SERVICE_RE.search(text)),
        "ui": bool(UI_RE.search(text)),
        "shortcut": bool(SHORTCUT_RE.search(text)),
        "script": bool(SCRIPT_RE.search(text)) or len(re.findall(r"^\s*\$\w+\s*=", code_text, re.M)) >= 3,
        "diag": bool(DIAG_RE.search(text)),
        "concept": bool(CONCEPT_RE.search(text)),
        "urls": len(re.findall(r"https?://", text)),
        "winget": "winget " in text,
        "install": bool(re.search(r"تثبيت|install", text, re.I)),
        "table": bool(re.search(r"^\s*\|.+\|\s*$", text, re.M)),
    }


def tool_name(title: str) -> str:
    head = re.split(r"[—\-–:]", title.strip(), maxsplit=1)[0]
    return head.strip().lower()


def classify(chapter: str, section_title: str, entry_title: str, text: str,
             code_text: str, langs: list[str], overrides: dict | None = None) -> str:
    key = overrides_key(chapter, entry_title, section_title)
    if overrides and key in overrides:
        return overrides[key]
    f = snippet_features(text, code_text, langs)
    title = entry_title

    # Chapter-level shape: the three big "type catalogues" are unambiguous.
    if chapter == "p34":
        if re.search(r"ملاحظات", title):
            return "concepts"
        return "shortcuts"
    if chapter == "p33":
        return "web"
    if chapter == "p32":
        if "ملاحظة قبل التنزيل" in title or "قبل تثبيت" in title:
            return "concepts"
        if "winget" in section_title.lower():
            return "commands"
        if "CLI" in section_title:
            name = tool_name(title)
            if name in BUILTIN_COMMANDS:
                return "commands"
            return "oss"
        return "apps"
    if chapter == "p6":
        if re.search(r"متطلبات Windows 11|لا تتجاوزها", title):
            return "concepts"
        return "registry"

    name = tool_name(title)
    # CLI encyclopedia cards first: their shape decides, not their chapter.
    if "CLI" in section_title:
        if f["registry"] and re.search(r"\breg(\.exe)?\s+add", text, re.I):
            return "registry"
        if f["service"] and re.search(r"خدمة|service", text, re.I):
            return "services"
        if name in BUILTIN_COMMANDS:
            return "commands"
        if name in OSS_TOOLS:
            return "oss"
        if f["script"] and f["code_words"] > 110:
            return "scripts"
        return "commands"

    # Service-management sections.
    if chapter == "p8":
        if re.search(r"خدمات تلقائية|sc\.exe failure|تعديل خدمة|إدارة الخدمات", title):
            return "services"
        return "commands" if f["has_code"] else "services"

    # Registry-shaped entries outside p6.
    if f["registry"] and re.search(r"\breg(\.exe)?\s+(add|query)\b|Registry Editor|HKLM|HKCU", text):
        if f["concept"] and not f["ui"] and f["code_words"] < 40:
            return "concepts"
        return "registry"

    # Script-shaped entries.
    if f["script"] and (f["code_words"] > 100 or f["fences"] >= 2) and not f["ui"]:
        return "scripts"

    # Command cards outside the CLI sections (a fenced command plus its result).
    if f["has_code"] and not f["ui"] and f["langs"] and set(f["langs"]) & {"cmd", "bat", "powershell", "ps", "reg"}:
        if f["concept"] and f["code_words"] < 25:
            return "concepts"
        if f["service"] and re.search(r"خدمة|service", title, re.I):
            return "services"
        return "commands"

    if f["ui"] and re.search(r"المسار|Settings|الإعدادات|خصائص|Control Panel", text):
        return "settings"
    if f["diag"] and re.search(r"تشخيص|استكشاف|حل المشكل|الأعراض|أعراض|الشاشة الزرقاء|إصلاح|استرداد", title):
        return "repair"
    if f["shortcut"] and f["table"] and re.search(r"اختصار", title):
        return "shortcuts"
    if f["concept"]:
        return "concepts"
    if f["diag"]:
        return "repair"
    if f["table"] and f["ui"]:
        return "settings"
    return "concepts"


def overrides_key(chapter: str, entry_title: str, section_title: str) -> str:
    return f"{chapter}|{entry_title.strip()}"
