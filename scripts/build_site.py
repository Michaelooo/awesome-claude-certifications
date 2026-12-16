#!/usr/bin/env python3
"""Assemble the static site in site/: inline the stylesheet and scripts, and generate the two tables
that repeat facts from site/data/meta.js, so every page loads with no render-blocking request.

    python scripts/build_site.py          # rebuild fonts (needs fonttools+brotli) and stamp every page
    python scripts/build_site.py --check  # exit 1 when anything stamped is out of date (no fonttools needed)

Markers inside site/*.html:
    /* build:css start */ ... /* build:css end */        site.css + generated @font-face rules
    // build:js start ... // build:js end                 the page's script, inlined
    <!-- build:catalog start --> ... <!-- build:catalog end -->   the six-exam table body
    <!-- build:need start --> ... <!-- build:need end -->         the "how many correct to pass" table body
"""
import json, math, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
ASSETS = SITE / "assets"
sys.path.insert(0, str(ROOT / "scripts"))


def meta():
    out = subprocess.run(["node", "--input-type=module", "-e",
                          "import('./site/data/meta.js').then(m => console.log(JSON.stringify({exams: m.exams, total: m.total})))"],
                         cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def scaled(correct, total):
    return math.floor(100 + 900 * correct / total + 0.5)  # same rounding as Math.round


def level_of(exam):
    if exam["kind"] == "badge":
        return "徽章", "badge"
    return ("专业级", "pro") if "专业级" in exam["name"] else ("基础级", "base")


def catalog(m):
    rows = []
    for i, x in enumerate(m["exams"], 1):
        level, cat = level_of(x)
        limit = f"{round(x['count'] * x['pace'])} 分钟" if x["pace"] else "不限时"
        act = f'<a class="btn sm" href="./exam.html?e={x["id"]}&amp;m=practice">练习</a>'
        if x["kind"] == "exam":
            act = f'<a class="btn sm pri" href="./exam.html?e={x["id"]}&amp;m=exam">开始考试</a>' + act
        else:
            act = act.replace('class="btn sm"', 'class="btn sm pri"')
        rows.append(
            f'<tr data-id="{x["id"]}" data-cat="{cat}" data-count="{x["count"]}">'
            f'<td class="num c-no">{i:02d}</td>'
            f'<td class="c-name"><span class="name">{x["name"]}<code>{x["code"]}</code></span><span class="lvl">{level}</span></td>'
            f'<td class="c-who">{x["who"]}</td>'
            f'<td class="num" data-th="模拟题">{x["count"]}</td>'
            f'<td class="num" data-th="参考限时">{limit}</td>'
            f'<td class="num" data-th="考试费">{x["fee"]}</td>'
            f'<td class="num" data-th="正式题量">{x["items"]} 题 · {"含多选" if x["multi"] else "单选"}</td>'
            f'<td class="c-last" data-th="上次成绩"><span class="muted">未做过</span></td>'
            f'<td class="c-act">{act}</td></tr>')
    return "\n".join(rows)


def need(m):
    """Group exams by practice-question count and compute the fewest correct answers that estimates a pass."""
    groups = {}
    for x in m["exams"]:
        if x["count"] < 10:
            continue
        groups.setdefault(x["count"], []).append(x["code"])
    rows = []
    for count in sorted(groups, reverse=True):
        k = next(k for k in range(count + 1) if scaled(k, count) >= 720)
        rows.append(f'<tr><td>{count} 题（{"、".join(groups[count])}）</td><td class="num">{k}</td>'
                    f'<td class="num">{math.floor(100 * k / count + 0.5)}%</td><td class="num">{scaled(k, count)}</td></tr>')
    return "\n".join(rows)


def stamp(html, start, end, body):
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if not pattern.search(html):
        raise SystemExit(f"marker not found: {start}")
    return pattern.sub(lambda _: start + "\n" + body.rstrip("\n") + "\n" + end, html)


PAGES = {"index.html": "home.js", "exam.html": "exam.js", "404.html": None}


def render(name, script):
    page = (SITE / name).read_text(encoding="utf-8")
    fonts = (ASSETS / "fonts.css").read_text(encoding="utf-8") if (ASSETS / "fonts.css").exists() else ""
    css = (ASSETS / "site.css").read_text(encoding="utf-8") + "\n" + fonts
    page = stamp(page, "/* build:css start */", "/* build:css end */", css.strip())
    if script:
        js = (ASSETS / script).read_text(encoding="utf-8")
        if "</script" in js.lower():
            raise SystemExit(f"{script} contains a closing script tag and cannot be inlined")
        page = stamp(page, "// build:js start", "// build:js end", js.strip())
    if name == "index.html":
        m = meta()
        page = stamp(page, "<!-- build:catalog start -->", "<!-- build:catalog end -->", catalog(m))
        page = stamp(page, "<!-- build:need start -->", "<!-- build:need end -->", need(m))
    return page


def main():
    check = "--check" in sys.argv
    if check:
        import build_fonts
        stale = [n for n, script in PAGES.items() if (SITE / n).read_text(encoding="utf-8") != render(n, script)]
        if stale:
            print("stamped pages are out of date (run python scripts/build_site.py):", *stale, sep="\n  ")
            sys.exit(1)
        build_fonts.check()
        print("checked site: pages, catalog and font subsets are in sync")
        return
    import build_fonts
    build_fonts.build()
    for name, script in PAGES.items():
        (SITE / name).write_text(render(name, script), encoding="utf-8")
    print("built " + ", ".join("site/" + n for n in PAGES))


if __name__ == "__main__":
    main()
