#!/usr/bin/env python3
"""Pre-commit scan: flags likely secrets, real identifiers, and any names listed in a local,
untracked deny list (scripts/.denylist, one term per line). Standard library only."""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PATTERNS = {
    "aws access key": r"AKIA[0-9A-Z]{16}",
    "private key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "bearer literal": r"Bearer [A-Za-z0-9\-_\.]{20,}",
    "generic api key": r"(?i)(api[_-]?key|secret|token)\s*[:=]\s*['\"][A-Za-z0-9\-_]{16,}['\"]",
    "jwt": r"eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}",
    "email address": r"[A-Za-z0-9._%+-]+@(?!example\.com|noreply)[A-Za-z0-9.-]+\.[a-z]{2,}",
    "phone number": r"\b\d{3}[-.\s]\d{3}[-.\s]\d{4}\b",
    "uuid": r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b",
}
deny_file = ROOT / "scripts" / ".denylist"
deny = [t.strip() for t in deny_file.read_text().splitlines() if t.strip()] if deny_file.exists() else []

hits = 0
for f in ROOT.rglob("*"):
    if not f.is_file() or ".git" in f.parts or f.name == ".denylist" or f.suffix in {".png", ".zip"}:
        continue
    text = f.read_text(encoding="utf-8", errors="ignore")
    for i, line in enumerate(text.splitlines(), 1):
        for label, pat in PATTERNS.items():
            if re.search(pat, line):
                hits += 1; print(f"{f.relative_to(ROOT)}:{i}: {label}")
        for term in deny:
            if term.lower() in line.lower():
                hits += 1; print(f"{f.relative_to(ROOT)}:{i}: deny-listed term")
print("clean" if not hits else f"{hits} finding(s)")
sys.exit(1 if hits else 0)
