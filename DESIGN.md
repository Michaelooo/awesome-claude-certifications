---
name: Claude 认证模拟答题卡
description: 一张会自己批改的标准化答题卡：白纸、黑墨、2B 铅笔填涂，和一支只用来批改的红笔。
colors:
  paper: "#ffffff"
  desk: "#d9dad7"
  tint: "#f1f2f0"
  ink: "#171715"
  ink-2: "#4b4b46"
  graphite: "#6b6b64"
  rule: "#cdcfcc"
  rule-2: "#8f918c"
  pencil: "#2b2b28"
  red: "#c9281a"
typography:
  display:
    fontFamily: "Hei, 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif"
    fontSize: "32px"
    fontWeight: 900
    lineHeight: 1.3
    letterSpacing: "0.005em"
  headline:
    fontFamily: "Hei, 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif"
    fontSize: "18px"
    fontWeight: 900
    lineHeight: 1.4
  button-label:
    fontFamily: "Hei, 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif"
    fontSize: "15px"
    fontWeight: 900
    lineHeight: 1
    letterSpacing: "0.06em"
  body:
    fontFamily: "'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', 'Noto Sans SC', 'Noto Sans CJK SC', system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.7
  label:
    fontFamily: "ui-monospace, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
    fontSize: "13px"
    fontWeight: 500
    lineHeight: 1
  stem:
    fontFamily: "'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', 'Noto Sans SC', 'Noto Sans CJK SC', system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "18px"
    fontWeight: 400
    lineHeight: 1.75
  title:
    fontFamily: "Hei, 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif"
    fontSize: "20px"
    fontWeight: 900
    lineHeight: 1.15
  pen-xl:
    fontFamily: "Pen, 'Songti SC', 'STSong', 'SimSun', serif"
    fontSize: "40px"
    fontWeight: 400
    lineHeight: 1.25
  pen:
    fontFamily: "Pen, 'Songti SC', 'STSong', 'SimSun', serif"
    fontSize: "26px"
    fontWeight: 400
    lineHeight: 1.25
  pen-line:
    fontFamily: "Pen, 'Songti SC', 'STSong', 'SimSun', serif"
    fontSize: "22px"
    fontWeight: 400
    lineHeight: 1.3
  pen-verdict:
    fontFamily: "Pen, 'Songti SC', 'STSong', 'SimSun', serif"
    fontSize: "88px"
    fontWeight: 400
    lineHeight: 1.1
  pen-score:
    fontFamily: "Pen, 'Songti SC', 'STSong', 'SimSun', serif"
    fontSize: "96px"
    fontWeight: 400
    lineHeight: 0.95
  pen-score-narrow:
    fontFamily: "Pen, 'Songti SC', 'STSong', 'SimSun', serif"
    fontSize: "56px"
    fontWeight: 400
    lineHeight: 0.95
  control:
    fontFamily: "'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', 'Noto Sans SC', 'Noto Sans CJK SC', system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.65
  small:
    fontFamily: "'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', 'Noto Sans SC', 'Noto Sans CJK SC', system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.6
  micro:
    fontFamily: "'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', 'Noto Sans SC', 'Noto Sans CJK SC', system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "12px"
    fontWeight: 400
    lineHeight: 1.4
  note:
    fontFamily: "'Songti SC', 'STSong', 'SimSun', 'Noto Serif CJK SC', 'Source Han Serif SC', serif"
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
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    typography: "{typography.button-label}"
    rounded: "{rounded.none}"
    padding: "0 22px"
    height: "44px"
  button-primary-hover:
    backgroundColor: "#000000"
  button-secondary:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "0 16px"
    height: "44px"
  button-disabled:
    backgroundColor: "{colors.tint}"
    textColor: "{colors.graphite}"
  bubble:
    textColor: "{colors.pencil}"
    size: "18px"
    rounded: "{rounded.bubble}"
  sheet:
    backgroundColor: "{colors.paper}"
    padding: "28px 40px 32px"
---

<!-- Unofficial community guide; not affiliated with or endorsed by Anthropic. -->

# Design System: Claude 认证模拟答题卡

## Overview

**Creative North Star: "批改过的答题卡（The Marked Answer Sheet）"**

一位考生坐在桌前，面前是一张印好的白纸：黑墨印的表格外框、四角定位点、下划线字段、带圆圈的选项格。他用 2B 铅笔把圆圈涂黑，交卷，老师用红笔在纸上打勾打叉、写分数、画圈。网站就是这张纸：所有内容都落在纸面上，纸压在石墨灰的桌面上，唯一的颜色是那支红笔。

它拒绝的是刷题 App 的那套语言：没有圆角卡片、没有强调色按钮、没有徽章和积分、没有渐变和阴影，也不走米白纸面配衬线大标题的编辑风。层级只靠三样东西表达：线的粗细、字的重轻、格子。

读取场景决定了它是浅色：考生在灯下读 30 到 60 分钟的短句，白底黑字的对比最高。红笔只做一件事，批改。所以分数、勾叉、评语、及格线 720 是红的，按钮、链接、计时器永远不是。

**Key Characteristics:**

- 颜色只有四个来源：白纸、黑墨、石墨灰、红笔
- 全是直角；唯一的圆是铅笔填涂的圆圈
- 标题是厚重的印刷黑体，批改是手写楷书，正文用系统字体
- 不做任何假装的材质：没有阴影、纹理、颗粒
- 数字一律等宽，像印刷表格里那样对位

## Colors

四个来源，各管一摊：纸和桌面决定层次，墨和石墨决定文字的主次，红只属于批改。

### Neutral

- **纸白 Paper** (#ffffff): 页面内容所在的答题卡纸面，也是按钮和选项的底。
- **桌面 Desk** (#d9dad7): 整页背景，石墨灰。只出现在纸的外围，让白纸浮起来，替代阴影。
- **底色带 Tint** (#f1f2f0): 表格的斑马行、选中行、悬停行、注意事项块、禁用按钮的底。
- **墨 Ink** (#171715): 正文、1.5px 印刷外框、表头下横线、主按钮底、焦点环。
- **次要墨 Ink-2** (#4b4b46): 第二层文字：表头、说明、适合谁、提示语。
- **石墨 Graphite** (#6b6b64): 第三层文字：字段标签、计数、禁用按钮文字；也是窄的控件边框。
- **印刷线 Rule** (#cdcfcc): 表格行线、分隔线，只分隔不框住任何可点的东西。
- **控件线 Rule-2** (#8f918c): 答题卡格、考点标签、次要按钮、静态选项的边框，对纸面 3:1 以上。
- **铅芯 Pencil** (#2b2b28): 填涂的圆点、答题卡格上的已答点、各领域正确率条。

### Primary

- **红笔 Red** (#c9281a): 只给批改笔迹：分数、勾叉、评语、是否通过、优先复习、及格线 720、已批改印章。

### Named Rules

**The 唯一的一支红笔 Rule.** 红色只出现在批改笔迹上。凡是用户要去点的东西，永远不用红；需要表示紧急（例如最后五分钟），用黑底反白。
**The 纸面规则 Rule.** 内容只落在带印刷外框和四角定位点的纸面上，纸外只有桌面。不加阴影、不加纹理，层次全靠桌面的灰。

## Typography

**Display:** Hei，即思源黑体 Black 的自托管子集（`site/assets/hei.woff2`），是纸面自己印出来的标题。
**Body:** 系统中文黑体栈，读 30 到 60 分钟不累。
**Label:** 等宽字体，只用于代码、题号、计时和数字。
**Pen:** 马善政楷书的自托管子集（`pen-core.woff2` 放数字和标点，`pen-han.woff2` 放汉字，按需加载），是老师的红笔。
**Note:** 系统宋体栈，只排印刷说明。

三个声部：印刷黑体是纸自己印上去的，系统黑体是读起来最省力的正文，红笔楷书是老师在纸上写的。代码、题号、计时用等宽字体，像印刷表格里对齐的数位。

### Hierarchy

- **Display**（900，32px（窄屏最小 22px），行高 1.3，字距 0.005em）：每页只有一个：首页的大标题、设置页的考试名、成绩单的「成绩单」。
- **Headline**（900，18px，行高 1.4）：区块标题：怎么考、注意事项、各领域正确率、逐题批改。
- **Button label**（900，15px，行高 1，字距 0.06em）：主按钮：开始答题、下一题、交卷、再考一次。
- **Title**（900，20px，行高 1.15）：顶栏的站名；也是信息格里数字的字号（600 字重）。
- **Stem**（400，18px，行高 1.75）：题干。
- **Body**（400，16px，行高 1.7）：首页引言、复习区的题干；单行不超过 44 个汉字。
- **Control**（400，15px，行高 1.65）：选项文字、次按钮、说明、成绩单上的解析。
- **Small**（400，14px，行高 1.6）：表格正文、「适合谁」、考点标签以外的短说明。
- **Label**（500，13px，行高 1，等宽）：考试代码、题号、倒计时、表格里的数字，全部等宽数位；也是小注的字号。
- **Micro**（400，12px，行高 1.4）：字段标签、表头、图例、提示语、印章。
- **Pen XL**（400，40px（窄屏最小 26px），行高 1.25，手写楷书）：全对时那句夸奖。
- **Pen**（400，26px，行高 1.25，手写楷书）：分数旁的「24/30」、练习模式的即时夸奖、「优先复习」。
- **Pen line**（400，22px，行高 1.3，手写楷书）：逐题批改里每道对题的一句夸、成绩单的评语（窄屏 22px，宽屏到 26px）；字段行里的及格线 720。
- **Pen score**（400，96px（窄屏 56px），行高 0.95，倾斜 3 度，手写楷书）：成绩单的大分数。
- **Pen verdict**（400，88px（窄屏最小 56px），倾斜 4 度，手写楷书）：被红圈围住的「通过 / 未通过」。勾叉是 3.4px 圆头描边的自绘 SVG，不用字符。
- **Note**（400，14px，行高 1.85，宋体）：只用于「注意事项」「谁能考正式考试」这类印刷说明，用中文数字编号。

## Layout

一切贴 4px 的格子。答题卡最大宽度 1240px（首页）、1120px（通用）、760px（设置页和成绩单），内边距 clamp(16px, 4vw, 40px)，窄屏左右各留 8px 桌面。断点 1000 / 960 / 800 / 640 / 480px。作答页在 960px 以上分两栏：题目最宽 40em，右侧 300px 答题卡格吸顶；960px 以下并成一栏，答题卡格收进顶栏按钮，上一题下一题吸在屏幕底部。首页总表在 1000px 以下把每一行折成两列格子，事实项带「模拟题」「参考限时」这样的行内标签。

## Elevation & Depth

没有阴影。深度只有两层：石墨灰的桌面，和白纸。纸的边界由 1.5px 黑墨外框和四角 9px 的黑色定位点标出。焦点环是 2px 黑墨、外偏移 2px。

## Shapes

所有控件都是直角，像印刷表格。唯一的圆是铅笔填涂的圆圈：18px，1.5px 黑墨描边，内里 10px 铅芯圆点在选中时 120ms 内放大出现。

## Components

**答题卡 Sheet。** 一张纸：白底、1.5px 黑墨外框、四角定位点。 内边距 28px 40px 32px（窄屏 22px 16px 24px）。所有内容都在纸内。
**字段行 Fields。** 纸顶部的一行下划线字段，科目、模拟题、及格线。 标签 13px 石墨体，值后面 40px 下划线；末尾可放「已批改」印章，印章留在文档流里，不压字。
**选项行 Bubble option。** 原生单选控件：圆圈、字母、选项文字。 静止透明边；悬停底色带；选中时黑墨边框加底色带，圆圈里出现铅芯点；焦点时整行 2px 黑墨环。
**分段单选 Segmented bubbles。** 筛选和设置用的一排带圆圈的标签。 1.5px 黑墨边框，选中黑底白字；不可用的一组边框换成控件线、文字变石墨、指针为禁止。
**按钮 Buttons。** 主按钮是黑墨实心，印着黑体字；次按钮是黑墨描边；弱化按钮用控件线描边。 高 44px（小号 36px）。禁用时底色带加石墨字，颜色完全退掉。悬停都是一层底色带。
**印刷表格 Printed table。** 表头 12px 石墨体压一条 1.5px 黑线，行之间 1px 印刷线。 数字右对齐、等宽。斑马行和选中行用底色带。
**答题卡格 Rail cell。** 正方形格子，题号用等宽字体。 当前格 2px 黑墨外环；已答格右下角一个铅芯点；标记格左上角一个黑色折角；批改后格内是红勾或红叉，整格是跳到那道题的链接。
**红笔 Pen。** 手写楷书，红色。分数、评语、勾叉旁的「答对了」、印章。 分数略倾斜 3 到 4 度。成绩单上的「通过 / 未通过」被一个 700ms 画出来的红圈围住，这是整站唯一一段主动画。
**注意事项 Notice。** 宋体的说明块，底色带。 中文数字编号，14px，行高 1.85，单行不超过 44 个汉字。
**对话框 Dialog。** 只在交卷前出现：白纸、黑墨外框、半透明黑遮罩。 左边「放弃本次」，右边「确认交卷」。

## Do's and Don'ts

### Do:

- Do 把红色留给批改笔迹：分数、勾叉、评语、及格线、印章，别的一律不用 #c9281a。
- Do 让所有内容待在答题卡纸面（#ffffff）上，纸外只有桌面色 #d9dad7。
- Do 用线、字重和格子表达层级：外框和表头线 1.5px #171715，行线 1px #cdcfcc，可点格子的边框 1px #8f918c。
- Do 给数字用等宽字体（题号、计时、分数、表格里的数）。
- Do 把勾叉画成 SVG 描边（3.4px，圆头），不用字符或表情。
- Do 在每一张成绩单上写明量表分是估算、题目不是真题。

### Don't:

- Don't 给任何东西加阴影、模糊、渐变、纸纹或颗粒。
- Don't 用圆角（圆圈填涂格除外）、胶囊按钮或单侧色条。
- Don't 在标题上方加眉标题，给区块编号，或做同尺寸的图标卡片网格。
- Don't 用系统字体充当标题或红笔：标题必须是 Hei 子集，红笔必须是 Pen 子集。
- Don't 伪造成绩：首页的红笔只能写这台浏览器里真实做过的分数，没做过就写「未做过」。
- Don't 把可点的东西做成只有颜色之分：状态要同时有形状（勾、叉、铅点、折角）和文字。
