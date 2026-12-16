#!/usr/bin/env python3
"""Build the two self-hosted display fonts as small subsets.

  Hei      Noto Sans SC, weight 900    titles, wordmark, primary buttons: the sheet's printed gothic
  Pen      Ma Shan Zheng               every red-pen mark: scores, ticks, verdicts, the grader's praise
            pen-core.woff2             digits, Latin and punctuation (tiny, preloaded)
            pen-han.woff2              Han characters; the browser fetches it only when a red-pen
                                       Han character is on screen, through unicode-range

Glyphs come from the site's own source: the text of every element carrying the class `hei` or `pen`
in site/*.html, plus the copy exported by site/data/copy.js and the exam names in site/data/meta.js.
Output: site/assets/*.woff2 and site/assets/fonts.css (inlined into the pages by build_site.py).

    python scripts/build_fonts.py          # (re)write the subsets (needs: pip install fonttools brotli)
    python scripts/build_fonts.py --check  # exit 1 when a subset is out of date (no fonttools needed)

Source fonts (both SIL Open Font License 1.1) are downloaded once into the git-ignored
.font-cache/ at the repository root; pass --src <dir> to use copies you already have:
  https://raw.githubusercontent.com/google/fonts/main/ofl/notosanssc/NotoSansSC%5Bwght%5D.ttf
  https://raw.githubusercontent.com/google/fonts/main/ofl/mashanzheng/MaShanZheng-Regular.ttf
"""
import json, pathlib, string, subprocess, sys, urllib.request
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
OUT = SITE / "assets"
CACHE = ROOT / ".font-cache"
SOURCES = {
    "NotoSansSC-VF.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/notosanssc/NotoSansSC%5Bwght%5D.ttf",
    "MaShanZheng-Regular.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/mashanzheng/MaShanZheng-Regular.ttf",
}

# Text the script renders in the display voices, so the subsets carry it even before the page exists.
EXTRA_HEI = set("开始考试练习再考一次看错题未做过已批改上次成绩")
ASCII = set(string.printable[:95])
PUNCT = set("·—–…‰％℃±×÷≤≥≠→←↑↓")
CORE = ASCII | PUNCT | set("　、。〃〈〉《》「」『』【】〔〕〖〗〘〙〚〛〜〝〞〟〰、。〆＄％＆＃＊＋－／＝＠＼＾＿｀｜〜。！＂＃＄％＆＇（）＊＋，－．／：；＜＝＞？＠［＼］＾＿｀｛｜｝～")
HAN_RANGES = ((0x2E80, 0x2FDF), (0x3100, 0x312F), (0x3400, 0x4DBF), (0x4E00, 0x9FFF), (0xF900, 0xFAFF))
is_han = lambda c: any(a <= ord(c) <= b for a, b in HAN_RANGES)

NODE = """const walk = (v, out = []) => {
  if (typeof v === 'string') out.push(v);
  else if (v && typeof v === 'object') Object.values(v).forEach((x) => walk(x, out));
  return out;
};
const [c, m] = await Promise.all([import('./site/data/copy.js'), import('./site/data/meta.js')]);
console.log(JSON.stringify({
  hei: walk(c.ui.hei),
  pen: [...walk(c.ui.pen), ...walk(c.praise), ...walk(c.streakPraise), ...walk(c.comebackPraise), ...walk(c.verdictLines)],
  names: m.exams.flatMap((x) => [x.name, x.code]),
}));"""


class Marks(HTMLParser):
    """Collect the text inside elements whose class list has `hei` or `pen`."""

    def __init__(self):
        super().__init__()
        self.stack, self.text = [], {"hei": set(), "pen": set()}

    def handle_starttag(self, tag, attrs):
        classes = (dict(attrs).get("class") or "").split()
        own = next((c for c in ("hei", "pen") if c in classes), None)
        self.stack.append(own or (self.stack[-1] if self.stack else None))

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        if self.stack:
            self.stack.pop()

    def handle_data(self, data):
        if self.stack and self.stack[-1]:
            self.text[self.stack[-1]].update(data)


def glyph_text():
    p = Marks()
    for page in sorted(SITE.glob("*.html")):
        p.feed(page.read_text(encoding="utf-8"))
    data = json.loads(subprocess.run(["node", "--input-type=module", "-e", NODE], cwd=ROOT, capture_output=True, text=True, check=True).stdout)
    hei = "".join(sorted(p.text["hei"] | set(data["hei"]) | set(data["names"]) | EXTRA_HEI | ASCII | PUNCT))
    pen = set("".join(p.text["pen"] | set(data["pen"])))
    return {"hei": hei, "core": "".join(sorted(CORE | {c for c in pen if not is_han(c)})), "han": "".join(sorted(c for c in pen if is_han(c)))}


def subset(src, text, out, weight=None):
    from fontTools.ttLib import TTFont
    from fontTools.varLib.instancer import instantiateVariableFont
    tmp = OUT / "_static.ttf"
    if weight:
        font = TTFont(src)
        instantiateVariableFont(font, {"wght": weight}, inplace=True)
        font.save(tmp)
        src = tmp
    subprocess.run([sys.executable, "-m", "fontTools.subset", str(src), f"--text={text}", "--flavor=woff2",
                    f"--output-file={out}", "--layout-features=*", "--no-hinting"], check=True)
    tmp.unlink(missing_ok=True)


CSS = """/* Noto Sans SC（Black）与 马善政楷书，均为 SIL Open Font License 1.1。由 scripts/build_fonts.py 生成，请勿手改。 */
@font-face{font-family:"Hei";src:url(assets/hei.woff2) format("woff2");font-weight:900;font-display:swap}
@font-face{font-family:"Pen";src:url(assets/pen-core.woff2) format("woff2");font-display:swap;unicode-range:U+20-7E,U+A0-FF,U+2000-206F,U+3000-303F,U+FF00-FFEF}
@font-face{font-family:"Pen";src:url(assets/pen-han.woff2) format("woff2");font-display:swap;unicode-range:U+2E80-2FDF,U+3100-312F,U+3400-4DBF,U+4E00-9FFF,U+F900-FAFF}
"""


def check():
    stamp = OUT / "fonts.json"
    want = json.dumps(glyph_text(), ensure_ascii=False, sort_keys=True)
    missing = [n for n in ("hei.woff2", "pen-core.woff2", "pen-han.woff2", "fonts.css") if not (OUT / n).exists()]
    if missing or not stamp.exists() or stamp.read_text(encoding="utf-8") != want:
        sys.exit("font subsets are out of date (run python scripts/build_site.py)")
    print("checked font subsets")


def build(src=CACHE):
    OUT.mkdir(parents=True, exist_ok=True)
    for name, url in SOURCES.items():
        if not (src / name).exists():
            src.mkdir(parents=True, exist_ok=True)
            print("downloading", name)
            urllib.request.urlretrieve(url, src / name)
    text = glyph_text()
    for name, source, chars, weight in (("hei.woff2", "NotoSansSC-VF.ttf", text["hei"], 900),
                                        ("pen-core.woff2", "MaShanZheng-Regular.ttf", text["core"], None),
                                        ("pen-han.woff2", "MaShanZheng-Regular.ttf", text["han"], None)):
        subset(src / source, chars, OUT / name, weight)
    (OUT / "fonts.css").write_text(CSS, encoding="utf-8")
    (OUT / "fonts.json").write_text(json.dumps(text, ensure_ascii=False, sort_keys=True), encoding="utf-8")
    for name, key in (("hei.woff2", "hei"), ("pen-core.woff2", "core"), ("pen-han.woff2", "han")):
        print(f"{name:14s} {len(text[key]):4d} glyphs  {(OUT / name).stat().st_size:6d} bytes")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build(pathlib.Path(sys.argv[sys.argv.index("--src") + 1]) if "--src" in sys.argv else CACHE)
