"""Write DESIGN.md and .impeccable/design.json from the same narrative strings, so the design system
and its sidecar never drift apart. Edit the strings in this file, then run it:

    python scripts/build_design.py

The tokens in the frontmatter must match what site/assets/site.css actually uses; impeccable's
detector checks every literal font size and family against them (see scripts/build_fonts.py for the fonts).
"""
import datetime, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / ".impeccable"
OUT.mkdir(exist_ok=True)

SANS = "'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', 'Noto Sans SC', 'Noto Sans CJK SC', system-ui, -apple-system, 'Segoe UI', sans-serif"
HEI = f"Hei, 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif"
PEN = "Pen, 'Songti SC', 'STSong', 'SimSun', serif"
SONG = "'Songti SC', 'STSong', 'SimSun', 'Noto Serif CJK SC', 'Source Han Serif SC', serif"
MONO = "ui-monospace, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
COLORS = {"paper": "#ffffff", "desk": "#d9dad7", "tint": "#f1f2f0", "ink": "#171715", "ink-2": "#4b4b46", "graphite": "#6b6b64", "rule": "#cdcfcc", "rule-2": "#8f918c", "pencil": "#2b2b28", "red": "#c9281a"}

NORTH_STAR = "批改过的答题卡（The Marked Answer Sheet）"
OVERVIEW = [
    "一位考生坐在桌前，面前是一张印好的白纸：黑墨印的表格外框、四角定位点、下划线字段、带圆圈的选项格。他用 2B 铅笔把圆圈涂黑，交卷，老师用红笔在纸上打勾打叉、写分数、画圈。网站就是这张纸：所有内容都落在纸面上，纸压在石墨灰的桌面上，唯一的颜色是那支红笔。",
    "它拒绝的是刷题 App 的那套语言：没有圆角卡片、没有强调色按钮、没有徽章和积分、没有渐变和阴影，也不走米白纸面配衬线大标题的编辑风。层级只靠三样东西表达：线的粗细、字的重轻、格子。",
    "读取场景决定了它是浅色：考生在灯下读 30 到 60 分钟的短句，白底黑字的对比最高。红笔只做一件事，批改。所以分数、勾叉、评语、及格线 720 是红的，按钮、链接、计时器永远不是。",
]
KEY = ["颜色只有四个来源：白纸、黑墨、石墨灰、红笔", "全是直角；唯一的圆是铅笔填涂的圆圈", "标题是厚重的印刷黑体，批改是手写楷书，正文用系统字体", "不做任何假装的材质：没有阴影、纹理、颗粒", "数字一律等宽，像印刷表格里那样对位"]

COLOR_INTRO = "四个来源，各管一摊：纸和桌面决定层次，墨和石墨决定文字的主次，红只属于批改。"
COLOR_ROWS = [
    ("纸白 Paper", "paper", "页面内容所在的答题卡纸面，也是按钮和选项的底。"),
    ("桌面 Desk", "desk", "整页背景，石墨灰。只出现在纸的外围，让白纸浮起来，替代阴影。"),
    ("底色带 Tint", "tint", "表格的斑马行、选中行、悬停行、注意事项块、禁用按钮的底。"),
    ("墨 Ink", "ink", "正文、1.5px 印刷外框、表头下横线、主按钮底、焦点环。"),
    ("次要墨 Ink-2", "ink-2", "第二层文字：表头、说明、适合谁、提示语。"),
    ("石墨 Graphite", "graphite", "第三层文字：字段标签、计数、禁用按钮文字；也是窄的控件边框。"),
    ("印刷线 Rule", "rule", "表格行线、分隔线，只分隔不框住任何可点的东西。"),
    ("控件线 Rule-2", "rule-2", "答题卡格、考点标签、次要按钮、静态选项的边框，对纸面 3:1 以上。"),
    ("铅芯 Pencil", "pencil", "填涂的圆点、答题卡格上的已答点、各领域正确率条。"),
    ("红笔 Red", "red", "只给批改笔迹：分数、勾叉、评语、是否通过、优先复习、及格线 720、已批改印章。"),
]
RULES = [
    ("唯一的一支红笔", "红色只出现在批改笔迹上。凡是用户要去点的东西，永远不用红；需要表示紧急（例如最后五分钟），用黑底反白。", "colors"),
    ("纸面规则", "内容只落在带印刷外框和四角定位点的纸面上，纸外只有桌面。不加阴影、不加纹理，层次全靠桌面的灰。", "elevation"),
]
TYPE_INTRO = "三个声部：印刷黑体是纸自己印上去的，系统黑体是读起来最省力的正文，红笔楷书是老师在纸上写的。代码、题号、计时用等宽字体，像印刷表格里对齐的数位。"
HIERARCHY = [
    ("Display", "900，32px（窄屏最小 22px），行高 1.3，字距 0.005em", "每页只有一个：首页的大标题、设置页的考试名、成绩单的「成绩单」。"),
    ("Headline", "900，18px，行高 1.4", "区块标题：怎么考、注意事项、各领域正确率、逐题批改。"),
    ("Button label", "900，15px，行高 1，字距 0.06em", "主按钮：开始答题、下一题、交卷、再考一次。"),
    ("Title", "900，20px，行高 1.15", "顶栏的站名；也是信息格里数字的字号（600 字重）。"),
    ("Stem", "400，18px，行高 1.75", "题干。"),
    ("Body", "400，16px，行高 1.7", "首页引言、复习区的题干；单行不超过 44 个汉字。"),
    ("Control", "400，15px，行高 1.65", "选项文字、次按钮、说明、成绩单上的解析。"),
    ("Small", "400，14px，行高 1.6", "表格正文、「适合谁」、考点标签以外的短说明。"),
    ("Label", "500，13px，行高 1，等宽", "考试代码、题号、倒计时、表格里的数字，全部等宽数位；也是小注的字号。"),
    ("Micro", "400，12px，行高 1.4", "字段标签、表头、图例、提示语、印章。"),
    ("Pen XL", "400，40px（窄屏最小 26px），行高 1.25，手写楷书", "全对时那句夸奖。"),
    ("Pen", "400，26px，行高 1.25，手写楷书", "分数旁的「24/30」、练习模式的即时夸奖、「优先复习」。"),
    ("Pen line", "400，22px，行高 1.3，手写楷书", "逐题批改里每道对题的一句夸、成绩单的评语（窄屏 22px，宽屏到 26px）；字段行里的及格线 720。"),
    ("Pen score", "400，96px（窄屏 56px），行高 0.95，倾斜 3 度，手写楷书", "成绩单的大分数。"),
    ("Pen verdict", "400，88px（窄屏最小 56px），倾斜 4 度，手写楷书", "被红圈围住的「通过 / 未通过」。勾叉是 3.4px 圆头描边的自绘 SVG，不用字符。"),
    ("Note", "400，14px，行高 1.85，宋体", "只用于「注意事项」「谁能考正式考试」这类印刷说明，用中文数字编号。"),
]
LAYOUT = "一切贴 4px 的格子。答题卡最大宽度 1240px（首页）、1120px（通用）、760px（设置页和成绩单），内边距 clamp(16px, 4vw, 40px)，窄屏左右各留 8px 桌面。断点 1000 / 960 / 800 / 640 / 480px。作答页在 960px 以上分两栏：题目最宽 40em，右侧 300px 答题卡格吸顶；960px 以下并成一栏，答题卡格收进顶栏按钮，上一题下一题吸在屏幕底部。首页总表在 1000px 以下把每一行折成两列格子，事实项带「模拟题」「参考限时」这样的行内标签。"
DEPTH = "没有阴影。深度只有两层：石墨灰的桌面，和白纸。纸的边界由 1.5px 黑墨外框和四角 9px 的黑色定位点标出。焦点环是 2px 黑墨、外偏移 2px。"
SHAPES = "所有控件都是直角，像印刷表格。唯一的圆是铅笔填涂的圆圈：18px，1.5px 黑墨描边，内里 10px 铅芯圆点在选中时 120ms 内放大出现。"
COMPONENTS = [
    ("答题卡 Sheet", "一张纸：白底、1.5px 黑墨外框、四角定位点。",
     "内边距 28px 40px 32px（窄屏 22px 16px 24px）。所有内容都在纸内。"),
    ("字段行 Fields", "纸顶部的一行下划线字段，科目、模拟题、及格线。",
     "标签 13px 石墨体，值后面 40px 下划线；末尾可放「已批改」印章，印章留在文档流里，不压字。"),
    ("选项行 Bubble option", "原生单选控件：圆圈、字母、选项文字。",
     "静止透明边；悬停底色带；选中时黑墨边框加底色带，圆圈里出现铅芯点；焦点时整行 2px 黑墨环。"),
    ("分段单选 Segmented bubbles", "筛选和设置用的一排带圆圈的标签。",
     "1.5px 黑墨边框，选中黑底白字；不可用的一组边框换成控件线、文字变石墨、指针为禁止。"),
    ("按钮 Buttons", "主按钮是黑墨实心，印着黑体字；次按钮是黑墨描边；弱化按钮用控件线描边。",
     "高 44px（小号 36px）。禁用时底色带加石墨字，颜色完全退掉。悬停都是一层底色带。"),
    ("印刷表格 Printed table", "表头 12px 石墨体压一条 1.5px 黑线，行之间 1px 印刷线。",
     "数字右对齐、等宽。斑马行和选中行用底色带。"),
    ("答题卡格 Rail cell", "正方形格子，题号用等宽字体。",
     "当前格 2px 黑墨外环；已答格右下角一个铅芯点；标记格左上角一个黑色折角；批改后格内是红勾或红叉，整格是跳到那道题的链接。"),
    ("红笔 Pen", "手写楷书，红色。分数、评语、勾叉旁的「答对了」、印章。",
     "分数略倾斜 3 到 4 度。成绩单上的「通过 / 未通过」被一个 700ms 画出来的红圈围住，这是整站唯一一段主动画。"),
    ("注意事项 Notice", "宋体的说明块，底色带。",
     "中文数字编号，14px，行高 1.85，单行不超过 44 个汉字。"),
    ("对话框 Dialog", "只在交卷前出现：白纸、黑墨外框、半透明黑遮罩。",
     "左边「放弃本次」，右边「确认交卷」。"),
]
DOS = [
    "Do 把红色留给批改笔迹：分数、勾叉、评语、及格线、印章，别的一律不用 #c9281a。",
    "Do 让所有内容待在答题卡纸面（#ffffff）上，纸外只有桌面色 #d9dad7。",
    "Do 用线、字重和格子表达层级：外框和表头线 1.5px #171715，行线 1px #cdcfcc，可点格子的边框 1px #8f918c。",
    "Do 给数字用等宽字体（题号、计时、分数、表格里的数）。",
    "Do 把勾叉画成 SVG 描边（3.4px，圆头），不用字符或表情。",
    "Do 在每一张成绩单上写明量表分是估算、题目不是真题。",
]
DONTS = [
    "Don't 给任何东西加阴影、模糊、渐变、纸纹或颗粒。",
    "Don't 用圆角（圆圈填涂格除外）、胶囊按钮或单侧色条。",
    "Don't 在标题上方加眉标题，给区块编号，或做同尺寸的图标卡片网格。",
    "Don't 用系统字体充当标题或红笔：标题必须是 Hei 子集，红笔必须是 Pen 子集。",
    "Don't 伪造成绩：首页的红笔只能写这台浏览器里真实做过的分数，没做过就写「未做过」。",
    "Don't 把可点的东西做成只有颜色之分：状态要同时有形状（勾、叉、铅点、折角）和文字。",
]

def hx(c):
    c = c.lstrip("#"); return [int(c[i:i + 2], 16) for i in (0, 2, 4)]
def mix(a, b, t):
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(hx(a), hx(b)))
ramp = lambda c: [mix(c, "#000000", 0.78), mix(c, "#000000", 0.6), mix(c, "#000000", 0.4), mix(c, "#000000", 0.18), c, mix(c, "#ffffff", 0.35), mix(c, "#ffffff", 0.65), mix(c, "#ffffff", 0.88)]

def fm(keys):
    out = []
    for k in keys:
        out.append(f"  {k}: \"{COLORS[k]}\"")
    return "\n".join(out)

md = f"""---
name: Claude 认证模拟答题卡
description: 一张会自己批改的标准化答题卡：白纸、黑墨、2B 铅笔填涂，和一支只用来批改的红笔。
colors:
{fm(["paper", "desk", "tint", "ink", "ink-2", "graphite", "rule", "rule-2", "pencil", "red"])}
typography:
  display:
    fontFamily: "{HEI}"
    fontSize: "32px"
    fontWeight: 900
    lineHeight: 1.3
    letterSpacing: "0.005em"
  headline:
    fontFamily: "{HEI}"
    fontSize: "18px"
    fontWeight: 900
    lineHeight: 1.4
  button-label:
    fontFamily: "{HEI}"
    fontSize: "15px"
    fontWeight: 900
    lineHeight: 1
    letterSpacing: "0.06em"
  body:
    fontFamily: "{SANS}"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.7
  label:
    fontFamily: "{MONO}"
    fontSize: "13px"
    fontWeight: 500
    lineHeight: 1
  stem:
    fontFamily: "{SANS}"
    fontSize: "18px"
    fontWeight: 400
    lineHeight: 1.75
  title:
    fontFamily: "{HEI}"
    fontSize: "20px"
    fontWeight: 900
    lineHeight: 1.15
  pen-xl:
    fontFamily: "{PEN}"
    fontSize: "40px"
    fontWeight: 400
    lineHeight: 1.25
  pen:
    fontFamily: "{PEN}"
    fontSize: "26px"
    fontWeight: 400
    lineHeight: 1.25
  pen-line:
    fontFamily: "{PEN}"
    fontSize: "22px"
    fontWeight: 400
    lineHeight: 1.3
  pen-verdict:
    fontFamily: "{PEN}"
    fontSize: "88px"
    fontWeight: 400
    lineHeight: 1.1
  pen-score:
    fontFamily: "{PEN}"
    fontSize: "96px"
    fontWeight: 400
    lineHeight: 0.95
  pen-score-narrow:
    fontFamily: "{PEN}"
    fontSize: "56px"
    fontWeight: 400
    lineHeight: 0.95
  control:
    fontFamily: "{SANS}"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.65
  small:
    fontFamily: "{SANS}"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.6
  micro:
    fontFamily: "{SANS}"
    fontSize: "12px"
    fontWeight: 400
    lineHeight: 1.4
  note:
    fontFamily: "{SONG}"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.85
rounded:
  none: "0"
  bubble: "50%"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "40px"
components:
  button-primary:
    backgroundColor: "{{colors.ink}}"
    textColor: "{{colors.paper}}"
    typography: "{{typography.button-label}}"
    rounded: "{{rounded.none}}"
    padding: "0 22px"
    height: "44px"
  button-primary-hover:
    backgroundColor: "#000000"
  button-secondary:
    backgroundColor: "{{colors.paper}}"
    textColor: "{{colors.ink}}"
    rounded: "{{rounded.none}}"
    padding: "0 16px"
    height: "44px"
  button-disabled:
    backgroundColor: "{{colors.tint}}"
    textColor: "{{colors.graphite}}"
  bubble:
    textColor: "{{colors.pencil}}"
    size: "18px"
    rounded: "{{rounded.bubble}}"
  sheet:
    backgroundColor: "{{colors.paper}}"
    padding: "28px 40px 32px"
---

<!-- Unofficial community guide; not affiliated with or endorsed by Anthropic. -->

# Design System: Claude 认证模拟答题卡

## Overview

**Creative North Star: "{NORTH_STAR}"**

{OVERVIEW[0]}

{OVERVIEW[1]}

{OVERVIEW[2]}

**Key Characteristics:**

{chr(10).join("- " + k for k in KEY)}

## Colors

{COLOR_INTRO}

### Neutral

{chr(10).join(f"- **{name}** ({COLORS[key]}): {use}" for name, key, use in COLOR_ROWS if key != "red")}

### Primary

- **红笔 Red** ({COLORS["red"]}): {COLOR_ROWS[-1][2]}

### Named Rules

{chr(10).join(f"**The {name} Rule.** {body}" for name, body, _ in RULES)}

## Typography

**Display:** Hei，即思源黑体 Black 的自托管子集（`site/assets/hei.woff2`），是纸面自己印出来的标题。
**Body:** 系统中文黑体栈，读 30 到 60 分钟不累。
**Label:** 等宽字体，只用于代码、题号、计时和数字。
**Pen:** 马善政楷书的自托管子集（`pen-core.woff2` 放数字和标点，`pen-han.woff2` 放汉字，按需加载），是老师的红笔。
**Note:** 系统宋体栈，只排印刷说明。

{TYPE_INTRO}

### Hierarchy

{chr(10).join(f"- **{r[0]}**（{r[1]}）：{r[2]}" for r in HIERARCHY)}

## Layout

{LAYOUT}

## Elevation & Depth

{DEPTH}

## Shapes

{SHAPES}

## Components

{chr(10).join(f"**{n}。** {c} {d}" for n, c, d in COMPONENTS)}

## Do's and Don'ts

### Do:

{chr(10).join("- " + d for d in DOS)}

### Don't:

{chr(10).join("- " + d for d in DONTS)}
"""
(ROOT / "DESIGN.md").write_text(md, encoding="utf-8")

def comp(name, kind, ref, desc, html, css):
    return {"name": name, "kind": kind, "refersTo": ref, "description": desc, "html": html, "css": css}
TICK = '<svg class="ds-mark" viewBox="0 0 32 32" aria-hidden="true"><path d="M5 19c3 .6 5.6 3.2 7.6 7.4C16.4 18 22 10.6 28 5.6"/></svg>'
BASE = f".ds-root{{font:16px/1.7 {SANS};color:{COLORS['ink']};background:{COLORS['desk']};padding:24px}}"
components = [
    comp("Primary button", "button", "button-primary", "主按钮：黑墨实心，黑体字。", '<button class="ds-btn-primary">开始答题</button>',
         f".ds-btn-primary{{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:0 22px;border:1.5px solid {COLORS['ink']};background:{COLORS['ink']};color:{COLORS['paper']};font:900 15px/1 {HEI};letter-spacing:.06em;cursor:pointer}} .ds-btn-primary:hover{{background:#000}} .ds-btn-primary:focus-visible{{outline:2px solid {COLORS['ink']};outline-offset:2px}} .ds-btn-primary[disabled]{{background:{COLORS['tint']};border-color:{COLORS['rule']};color:{COLORS['graphite']};cursor:not-allowed}}"),
    comp("Secondary button", "button", "button-secondary", "次按钮：黑墨描边。", '<button class="ds-btn-secondary">上一题</button>',
         f".ds-btn-secondary{{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;border:1.5px solid {COLORS['ink']};background:{COLORS['paper']};color:{COLORS['ink']};font:600 14px/1 {SANS};cursor:pointer}} .ds-btn-secondary:hover{{background:{COLORS['tint']}}} .ds-btn-secondary:focus-visible{{outline:2px solid {COLORS['ink']};outline-offset:2px}}"),
    comp("Bubble option", "input", "bubble", "选项行：圆圈、字母、文字；原生单选控件。", '<label class="ds-opt"><input type="radio" name="ds-q"><i class="ds-bubble"></i><span class="ds-opt-l">A</span><span>对 429 和过载错误用指数退避重试</span></label>',
         f".ds-opt{{position:relative;display:grid;grid-template-columns:18px 20px 1fr;gap:12px;align-items:start;padding:12px;border:1.5px solid transparent;cursor:pointer;line-height:1.65}} .ds-opt:hover{{background:{COLORS['tint']}}} .ds-opt:has(input:checked){{border-color:{COLORS['ink']};background:{COLORS['tint']}}} .ds-opt:focus-within{{outline:2px solid {COLORS['ink']};outline-offset:2px}} .ds-opt input{{position:absolute;width:1px;height:1px;opacity:0;clip-path:inset(50%)}} .ds-opt-l{{font:600 14px/1.65 {MONO};color:{COLORS['ink-2']}}}"),
    comp("Bubble", "custom", "bubble", "2B 铅笔填涂的圆圈。", '<i class="ds-bubble"></i> <i class="ds-bubble ds-on"></i>',
         f".ds-bubble{{display:inline-grid;place-items:center;width:18px;height:18px;border:1.5px solid {COLORS['ink']};border-radius:50%;background:{COLORS['paper']};vertical-align:middle}} .ds-bubble::after{{content:'';width:10px;height:10px;border-radius:50%;background:{COLORS['pencil']};transform:scale(0);transition:transform .12s ease-out}} .ds-opt input:checked~.ds-bubble::after,.ds-bubble.ds-on::after{{transform:scale(1)}}"),
    comp("Segmented bubbles", "input", None, "筛选和设置用的分段单选。", '<div class="ds-seg"><label><input type="radio" name="ds-f" checked><i class="ds-bubble"></i>全部<span class="ds-seg-n">6</span></label><label><input type="radio" name="ds-f"><i class="ds-bubble"></i>基础级<span class="ds-seg-n">3</span></label></div>',
         f".ds-seg{{display:flex;flex-wrap:wrap;gap:8px}} .ds-seg label{{position:relative;display:inline-flex;align-items:center;gap:8px;min-height:40px;padding:0 12px;border:1.5px solid {COLORS['ink']};font-size:14px;cursor:pointer;background:{COLORS['paper']}}} .ds-seg label:hover{{background:{COLORS['tint']}}} .ds-seg label:has(input:checked){{background:{COLORS['ink']};color:{COLORS['paper']}}} .ds-seg label:has(input:checked) .ds-bubble{{border-color:{COLORS['paper']};background:transparent}} .ds-seg label:has(input:checked) .ds-bubble::after{{background:{COLORS['paper']};transform:scale(1)}} .ds-seg label:has(input:focus-visible){{outline:2px solid {COLORS['ink']};outline-offset:2px}} .ds-seg input{{position:absolute;width:1px;height:1px;opacity:0;clip-path:inset(50%)}} .ds-seg-n{{font:500 12px/1 {MONO};color:{COLORS['graphite']}}}"),
    comp("Sheet", "custom", "sheet", "答题卡纸面：外框、四角定位点、字段行。", '<div class="ds-sheet"><div class="ds-fields"><span><b>科目</b>CCDV-F</span><span><b>及格线</b><span class="ds-pen ds-pen-num">720</span> / 1000</span><div class="ds-stamp">已批改</div></div></div>',
         f".ds-sheet{{position:relative;max-width:1120px;padding:28px 40px 32px;border:1.5px solid {COLORS['ink']};background:linear-gradient({COLORS['ink']},{COLORS['ink']}) left top/9px 9px no-repeat,linear-gradient({COLORS['ink']},{COLORS['ink']}) right top/9px 9px no-repeat,linear-gradient({COLORS['ink']},{COLORS['ink']}) left bottom/9px 9px no-repeat,linear-gradient({COLORS['ink']},{COLORS['ink']}) right bottom/9px 9px no-repeat,{COLORS['paper']}}} .ds-fields{{display:flex;flex-wrap:wrap;gap:10px 28px;align-items:flex-end;padding-bottom:14px;border-bottom:1.5px solid {COLORS['ink']};font-size:13px}} .ds-fields>span{{display:flex;gap:8px;align-items:baseline;min-width:112px;padding:0 40px 3px 0;border-bottom:1px solid {COLORS['ink']}}} .ds-fields b{{font-weight:400;color:{COLORS['ink-2']}}}"),
    comp("Stamp", "custom", None, "已批改印章：留在字段行末尾，不压字。", '<div class="ds-stamp">已批改</div>',
         f".ds-stamp{{display:inline-block;flex:none;align-self:center;margin:0 8px 0 auto;font:900 14px/1 {HEI};letter-spacing:.3em;color:{COLORS['red']};border:2.5px solid {COLORS['red']};padding:8px 8px 8px 12px;transform:rotate(-7deg)}}"),
    comp("Red pen", "custom", None, "红笔：分数与勾叉。", f'<div><span class="ds-pen ds-pen-score">730</span><span style="font-size:18px;color:{COLORS["ink-2"]}"> / 1000</span></div><p class="ds-pen">这题你都会，我直接原地转圈。{TICK}</p>',
         f".ds-pen{{font-family:{PEN};font-weight:400;color:{COLORS['red']};line-height:1.25}} .ds-pen-num{{font-size:22px;line-height:1}} .ds-pen-score{{display:inline-block;font-size:96px;line-height:.95;transform:rotate(-3deg);transform-origin:55% 60%}} .ds-mark{{display:inline-block;width:22px;height:22px;color:{COLORS['red']};vertical-align:-4px}} .ds-mark path{{fill:none;stroke:currentColor;stroke-width:3.4;stroke-linecap:round;stroke-linejoin:round}}"),
    comp("Answer-sheet cell", "custom", None, "答题卡格：当前、已答、标记三种状态。", '<button class="ds-cell ds-cur">1</button> <button class="ds-cell ds-done">2</button> <button class="ds-cell ds-flag">3</button> <button class="ds-cell">4</button>',
         f".ds-cell{{position:relative;aspect-ratio:1;width:44px;display:grid;place-items:center;padding:0;border:1.5px solid {COLORS['rule-2']};background:{COLORS['paper']};color:{COLORS['ink-2']};font:500 14px/1 {MONO};cursor:pointer}} .ds-cell:hover{{border-color:{COLORS['ink']};color:{COLORS['ink']}}} .ds-done{{border-color:{COLORS['ink']};color:{COLORS['ink']}}} .ds-done::after{{content:'';position:absolute;right:3px;bottom:3px;width:7px;height:7px;border-radius:50%;background:{COLORS['pencil']}}} .ds-flag::before{{content:'';position:absolute;left:0;top:0;border-left:7px solid {COLORS['ink']};border-bottom:7px solid transparent}} .ds-cur{{outline:2px solid {COLORS['ink']};outline-offset:2px}} .ds-cell:focus-visible{{outline:2px solid {COLORS['ink']};outline-offset:2px}}"),
    comp("Printed table", "custom", None, "印刷表格：表头压黑线，行间印刷线。", f'<table class="ds-tbl"><thead><tr><th>考试</th><th>模拟题</th></tr></thead><tbody><tr><td>Developer · 基础级</td><td class="ds-num">30</td></tr><tr class="ds-row-on"><td>Architect · 基础级</td><td class="ds-num">32</td></tr></tbody></table>',
         f".ds-tbl{{width:100%;border-collapse:collapse;font-size:14px;font-variant-numeric:tabular-nums}} .ds-tbl th{{padding:10px;text-align:left;font:600 12px/1.4 {SANS};color:{COLORS['graphite']};border-bottom:1.5px solid {COLORS['ink']};white-space:nowrap}} .ds-tbl td{{padding:12px 10px;vertical-align:top;border-bottom:1px solid {COLORS['rule']}}} .ds-tbl .ds-num{{text-align:right;font-family:{MONO};font-size:13px}} .ds-row-on td{{background:{COLORS['tint']}}}"),
]
sidecar = {
    "schemaVersion": 2,
    "generatedAt": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
    "title": "Design System: Claude 认证模拟答题卡",
    "extensions": {
        "colorMeta": {k: {"role": "primary" if k == "red" else "neutral", "displayName": next((n for n, key, _ in COLOR_ROWS if key == k), k), "canonical": v, "tonalRamp": ramp(v)} for k, v in COLORS.items()},
        "typographyMeta": {
            "display": {"displayName": "Display", "purpose": "每页唯一的大标题。"},
            "headline": {"displayName": "Headline", "purpose": "区块标题。"},
            "button-label": {"displayName": "Button label", "purpose": "主按钮文字。"},
            "title": {"displayName": "Title", "purpose": "站名和信息格里的数字。"},
            "stem": {"displayName": "Stem", "purpose": "题干。"},
            "control": {"displayName": "Control", "purpose": "选项、次按钮、解析。"},
            "small": {"displayName": "Small", "purpose": "表格正文和短说明。"},
            "micro": {"displayName": "Micro", "purpose": "字段标签、表头、图例。"},
            "pen-xl": {"displayName": "Pen XL", "purpose": "全对时的夸奖。"},
            "pen-line": {"displayName": "Pen line", "purpose": "逐题的夸奖与评语。"},
            "pen-verdict": {"displayName": "Pen verdict", "purpose": "被红圈围住的通过 / 未通过。"},
            "pen-score": {"displayName": "Pen score", "purpose": "成绩单的大分数。"},
            "pen-score-narrow": {"displayName": "Pen score (narrow)", "purpose": "窄屏上的大分数。"},
            "body": {"displayName": "Body", "purpose": "题干、选项、说明。"},
            "label": {"displayName": "Label", "purpose": "代码、题号、计时、数字。"},
            "pen": {"displayName": "Pen", "purpose": "红笔批改：分数、评语、勾叉旁的批注。"},
            "note": {"displayName": "Note", "purpose": "宋体印刷说明。"},
        },
        "shadows": [],
        "motion": [
            {"name": "pencil-fill", "value": "transform .12s ease-out", "purpose": "选中时圆圈里的铅芯点出现。"},
            {"name": "question-enter", "value": "rise .12s ease-out", "purpose": "换题时题目块上浮 6px 淡入。"},
            {"name": "verdict-ring", "value": "draw .7s .25s cubic-bezier(.2,.7,.2,1) forwards", "purpose": "成绩单上红圈画出「通过 / 未通过」，整站唯一一段主动画。"},
        ],
        "breakpoints": [{"name": "catalog", "value": "1000px"}, {"name": "exam", "value": "960px"}, {"name": "facts", "value": "800px"}, {"name": "phone", "value": "640px"}, {"name": "narrow", "value": "480px"}],
    },
    "components": [{"name": c["name"], "kind": c["kind"], **({"refersTo": c["refersTo"]} if c["refersTo"] else {}), "description": c["description"], "html": c["html"], "css": BASE + " " + c["css"]} for c in components],
    "narrative": {
        "northStar": NORTH_STAR,
        "overview": "\n\n".join(OVERVIEW),
        "keyCharacteristics": KEY,
        "rules": [{"name": f"The {n} Rule", "body": b, "section": s} for n, b, s in RULES],
        "dos": DOS,
        "donts": DONTS,
    },
}
(OUT / "design.json").write_text(json.dumps(sidecar, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote DESIGN.md", len(md.splitlines()), "lines; design.json", len(components), "components")
