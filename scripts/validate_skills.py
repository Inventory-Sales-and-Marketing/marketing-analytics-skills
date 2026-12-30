#!/usr/bin/env python3
"""Validate every skills/*/SKILL.md: frontmatter name matches folder, description present and <= 1024 chars."""
import pathlib, re, sys

def check(root):
    errors, n = [], 0
    for md in sorted(pathlib.Path(root, "skills").glob("*/SKILL.md")):
        n += 1
        m = re.match(r"---\n(.*?)\n---\n", md.read_text(), re.S)
        if not m:
            errors.append(f"{md}: missing frontmatter"); continue
        fm = dict(l.split(":", 1) for l in m.group(1).splitlines() if ":" in l and not l.startswith(" "))
        name, desc = fm.get("name", "").strip(), fm.get("description", "").strip()
        if name != md.parent.name: errors.append(f"{md}: name '{name}' != folder")
        if not desc: errors.append(f"{md}: empty description")
        if len(desc) > 1024: errors.append(f"{md}: description over 1024 chars")
        if "Use when" not in desc: errors.append(f"{md}: description should say when to use it")
    return n, errors

if __name__ == "__main__":
    n, errs = check(sys.argv[1] if len(sys.argv) > 1 else ".")
    print(f"{n} skills checked, {len(errs)} errors")
    for e in errs: print(" -", e)
    sys.exit(1 if errs else 0)
