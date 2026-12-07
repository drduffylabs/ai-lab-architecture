#!/usr/bin/env python3
"""Validate every skills/*/SKILL.md against the Agent Skills spec (agentskills.io/specification).
Standard library only. Exit code 1 on any failure."""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
ALLOWED = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}

def frontmatter(text):
    if not text.startswith("---\n"):
        return None, "missing opening ---"
    end = text.find("\n---", 4)
    if end == -1:
        return None, "missing closing ---"
    fields, key = {}, None
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        if line[0] in " \t" and key:      # nested (metadata) line
            continue
        k, _, v = line.partition(":")
        key = k.strip()
        fields[key] = v.strip().strip('"').strip("'")
    return fields, None

errors = 0
for skill in sorted(p for p in ROOT.iterdir() if p.is_dir()):
    f = skill / "SKILL.md"
    problems = []
    if not f.exists():
        problems.append("no SKILL.md")
    else:
        text = f.read_text(encoding="utf-8")
        fm, err = frontmatter(text)
        if err:
            problems.append(err)
        else:
            name, desc = fm.get("name", ""), fm.get("description", "")
            if not (1 <= len(name) <= 64 and NAME_RE.match(name)):
                problems.append(f"invalid name '{name}'")
            if name != skill.name:
                problems.append(f"name '{name}' != folder '{skill.name}'")
            if not (1 <= len(desc) <= 1024):
                problems.append(f"description length {len(desc)} not in 1..1024")
            if "compatibility" in fm and not (1 <= len(fm["compatibility"]) <= 500):
                problems.append("compatibility length not in 1..500")
            unknown = set(fm) - ALLOWED
            if unknown:
                problems.append(f"unknown fields {sorted(unknown)}")
            if len(text.splitlines()) > 500:
                problems.append("SKILL.md over 500 lines (spec recommendation)")
    status = "FAIL" if problems else "ok"
    errors += bool(problems)
    print(f"{status:4}  {skill.name}" + (f"  -> {'; '.join(problems)}" if problems else ""))

sys.exit(1 if errors else 0)
