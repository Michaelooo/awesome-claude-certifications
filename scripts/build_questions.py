#!/usr/bin/env python3
"""Build the site's question modules from the Chinese practice questions in zh/*.md.

Output: site/data/q-<exam id>.js, one ES module per exam whose default export is a
list of [number, domain, tag, stem, [4 options], answer index, reason].

    python scripts/build_questions.py          # (re)write the modules
    python scripts/build_questions.py --check  # exit 1 when a module is out of date

Named tags (set 1 of the Developer guides) and the bare scenario tags of CCAR-F
carry no domain, so DOMAIN_MAP assigns one by content. Keys are "file stem:question".
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "site" / "data"

SOURCES = {
    "ccao-f": "associate-foundations",
    "ccdv-f": "developer-foundations",
    "ccar-f": "architect-foundations",
    "ccdv-p": "developer-professional",
    "ccar-p": "architect-professional",
    "partner-cc": "claude-code-partner-badge",
}

DOMAIN_MAP = {
    "developer-foundations:1": 2, "developer-foundations:2": 5, "developer-foundations:3": 5,
    "developer-foundations:4": 7, "developer-foundations:5": 1, "developer-foundations:6": 8,
    "developer-foundations:7": 4, "developer-foundations:8": 6, "developer-foundations:9": 6,
    "developer-foundations:10": 3,
    "developer-professional:1": 2, "developer-professional:2": 3, "developer-professional:3": 5,
    "developer-professional:4": 7, "developer-professional:5": 8, "developer-professional:6": 6,
    "developer-professional:7": 4, "developer-professional:8": 1,
    "architect-foundations:1": 1, "architect-foundations:2": 1, "architect-foundations:3": 1,
    "architect-foundations:4": 5, "architect-foundations:5": 3, "architect-foundations:6": 3,
    "architect-foundations:7": 3, "architect-foundations:8": 4, "architect-foundations:9": 4,
    "architect-foundations:10": 4, "architect-foundations:11": 2, "architect-foundations:12": 4,
}

Q_RE = re.compile(r"^### 第 (\d+) 题 · (.+)$")
OPT_RE = re.compile(r"^- \*\*([A-D])\.\*\* (.*)$")
ANS_RE = re.compile(r"^\*\*答案：([A-D])。\*\* (.*)$")


# Only the five exams have domains; the Partner Badge questions keep domain 0.
DOMAIN_MAP_STEMS = {key.split(":")[0] for key in DOMAIN_MAP}


def domain_of(tag):
    m = re.match(r"^(\d+)\. ", tag) or re.match(r"领域 (\d+)$", tag)
    if m:
        return int(m.group(1))
    m = re.search(r"领域 (\d+)$", tag)
    return int(m.group(1)) if m else None


def parse(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    questions, i = [], 0
    while i < len(lines):
        m = Q_RE.match(lines[i])
        if not m:
            i += 1
            continue
        num, tag = int(m.group(1)), m.group(2).strip()
        i += 1
        while not lines[i].strip():
            i += 1
        stem = lines[i].strip()
        i += 1
        while not lines[i].strip():
            i += 1
        opts = []
        while (om := OPT_RE.match(lines[i])):
            opts.append(om.group(2).strip())
            i += 1
        while i < len(lines) and not lines[i].startswith("**答案"):
            i += 1
        am = ANS_RE.match(lines[i])
        questions.append((num, tag, stem, opts, "ABCD".index(am.group(1)), am.group(2).strip()))
    return questions


def build(exam_id, stem):
    qs = parse(ROOT / "zh" / f"{stem}.md")
    rows = []
    for num, tag, stem_text, opts, ans, reason in qs:
        dom = domain_of(tag)
        if dom is None:
            dom = DOMAIN_MAP[f"{stem}:{num}"] if stem in DOMAIN_MAP_STEMS else 0
        rows.append([num, dom, tag, stem_text, opts, ans, reason])
    return rows


def render(stem, rows):
    body = ",".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) for r in rows)
    return (f"// 由 scripts/build_questions.py 从 zh/{stem}.md 生成，请勿手改。\n"
            f"export default [\n{body}\n];\n")


def main():
    check = "--check" in sys.argv
    OUT.mkdir(parents=True, exist_ok=True)
    stale, total = [], 0
    for exam_id, stem in SOURCES.items():
        rows = build(exam_id, stem)
        for num, dom, tag, _, opts, ans, reason in rows:
            assert len(opts) == 4 and 0 <= ans < 4 and reason, (stem, num)
        text = render(stem, rows)
        target = OUT / f"q-{exam_id}.js"
        if check:
            if not target.exists() or target.read_text(encoding="utf-8") != text:
                stale.append(target.relative_to(ROOT).as_posix())
        else:
            target.write_text(text, encoding="utf-8")
        total += len(rows)
    if stale:
        print("out of date (run python scripts/build_questions.py):", *stale, sep="\n  ")
        sys.exit(1)
    print(f"{'checked' if check else 'wrote'} {total} questions in {len(SOURCES)} modules")


if __name__ == "__main__":
    main()
