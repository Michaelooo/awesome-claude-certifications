---
version: 1
slug: "site-index-html"
primary_target: "site/index.html"
related_targets: ["site/exam.html"]
---

# Surface brief: Claude 认证模拟答题卡（首页 + 答题页）

## Scope

`site/index.html` (the homepage: introduce six credentials, start an exam) and `site/exam.html` (setup, sitting, graded results). Static, Chinese, no build step at runtime, deployed by GitHub Actions to GitHub Pages under a repository sub-path. Unofficial community guide, not affiliated with Anthropic.

- Mode: Operate. The visitor came to sit a mock exam.
- Audience: Chinese-speaking candidates for the five Claude certifications and the Claude Code Partner Badge (PRODUCT.md `## Users`).
- Job: understand the six credentials in one screen, pick one, sit it, learn from every wrong answer.
- Proof: 151 original questions in `site/data/`, facts from `PRODUCT.md` `## Evidence on Hand`.
- Constraints: no backend or accounts; red is reserved for grading marks and never colours a control; every results screen says the scaled score is an estimate.

## Direction contract

**THESIS:** A standardised answer sheet that grades itself: the visitor fills it in with pencil, the site marks it with red pen. It refuses the quiz-app default of cards, accents and gamified badges.

**OWN-WORLD:** Paper white on a grey desk, a printed outer frame with four corner registration marks, black 1.5px rules, a heavy printed gothic (Noto Sans SC Black) for titles, 2B-graphite bubble fills, and exactly one ink that is not black: the red pen (Ma Shan Zheng) used only for ticks, crosses, scores, verdicts and the grader's comments.

**STORY:** The visitor reads the six exams as one printed table, picks a row, fills the mode and question count like a form field, sits the exam one question at a time while an answer-sheet grid fills with graphite dots, submits, and receives a graded sheet: score and verdict circled in red, per-domain accuracy against official weights, and every wrong question with its reason and a copy-ready prompt for their own agent.

**FIRST VIEWPORT:** Top bar (brand, "非官方 · 原创模拟题", two anchor links). One bordered sheet: field row (科目 / 日期), a heavy printed headline "六项认证，151 道原创模拟题。", a filter row of four bubble tabs with a running total, then a nine-column table of the six exams with a solid black primary button per row; the second row is tinted and carries a red-pen "24/30" mark. Footer line states scoring and eligibility.

**FORM:** Printed master table: position 2 of the grounded structural list, dealt (not the lead) in surface round seed:c9333998e69ef21a. It is pinned by the user's round-1 choice of the "认证模拟答题卡" thumbnail and their words "我已经选择了我的方案，认证模拟答题卡的这个"; the round-2 structure page went unanswered. Raises carried in from the round's challengers: only values change when a choice is made, never the layout; state changes step in under 120ms; everything snaps to the sheet's printed cell grid; no nested boxes, rules and type size carry hierarchy; a label never separates from its control at any breakpoint; each exam row shows the time it takes.

**FINISH:** unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance
