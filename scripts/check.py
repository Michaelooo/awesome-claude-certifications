#!/usr/bin/env python3
"""Check internal links, images, anchors and practice-question blocks in every markdown page."""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors, nq = [], 0

def anchors(f):
    return {re.sub(r"[^\w\- ]", "", h.strip().lower()).replace(" ", "-") for h in re.findall(r"^#+ (.+)$", f.read_text(), re.M)}

for f in sorted(ROOT.rglob("*.md")):
    if ".git" in f.parts or ".github" in f.parts or f.name in ("CLAUDE.md", "CONTRIBUTING.md"):
        continue
    t = f.read_text()
    body = re.sub(r"```.*?```", "", t, flags=re.S)
    for l in re.findall(r"\]\(([^)\s]+)\)", body) + re.findall(r'(?:src|srcset|href)="([^"]+)"', body):
        if l.startswith(("http", "mailto")):
            continue
        p, _, a = l.partition("#")
        target = (f.parent / p) if p else f
        if not target.exists():
            errors.append(f"{f.relative_to(ROOT)}: missing {l}")
        elif a and target.suffix == ".md" and a not in anchors(target):
            errors.append(f"{f.relative_to(ROOT)}: missing anchor {l}")
    qs = re.findall(r"^\*\*Q\d+\.\*\*", t, re.M)
    nq += len(qs)
    if len(qs) != t.count("<details><summary><b>Show answer</b></summary>") or t.count("<details>") != t.count("</details>"):
        errors.append(f"{f.relative_to(ROOT)}: question/answer blocks do not match")
    if "nofficial" not in t:
        errors.append(f"{f.relative_to(ROOT)}: missing the unofficial notice")
if errors:
    print(*errors, sep="\n"); sys.exit(f"{len(errors)} problem(s)")
print(f"OK: links, images and {nq} practice questions")
