# Product

<!-- impeccable:product-schema 1 -->

<!-- Unofficial community guide; not affiliated with or endorsed by Anthropic. -->

## Platform

web

## Stack

delegated: plain static HTML/CSS/JS with native ES modules, served from `site/` by GitHub Pages through a GitHub Actions workflow (`.github/workflows/pages.yml`). Chosen for the brief's "static, simple, fastest possible" requirement; the user did not answer the stack and hosting question, so this is an inferred default they later accepted by approving the built site. Nothing is built at deploy time: `scripts/build_questions.py`, `scripts/build_fonts.py` and `scripts/build_site.py` generate the question modules, the font subsets and the stamped pages ahead of time, and CI only runs their `--check` modes.

## Users

Inferred from the brief; the audience question went unanswered and the user later accepted the site as built. Chinese-speaking visitors who found the awesome-claude-certifications repository and want to practise for a Claude certification exam: engineers on the Developer and Architect tracks, business users on the Associate track, and consultants pursuing the Claude Code Partner Badge. Most arrive on a phone or a laptop with limited time, pick one category, and want to know where they stand.

## Product Purpose

A Chinese-language practice-exam site for the five Claude certifications and the Claude Code Partner Badge. It turns the repository's 151 original practice questions into scored mock exams: pick a category, answer, get a pass/fail estimate against the official 720/1000 scaled pass mark, a per-domain breakdown, praise for every correct answer, and an analysis of every wrong answer with a copy-ready prompt to hand to the visitor's own coding agent for a deeper explanation. Success: a visitor goes from landing to a finished, understood result in one sitting, without an account.

## Positioning

Every question comes from a public, auditable source file in the repository and is labelled as an original practice item, never a real exam item. Wrong answers ship with an agent prompt instead of only a canned explanation.

## Operating Context

Static hosting on GitHub Pages under a repository sub-path, so every asset path is relative. No backend, no accounts, no server storage; an exam in progress lives only in the page (optionally in sessionStorage). UI in Simplified Chinese; product and feature names (Claude Code, MCP, Agent SDK, hooks, Skills, stop_reason) stay in English.

## Capabilities and Constraints

- Homepage introduces each credential: code, level, who it is for, price, item count, duration, pass mark, and that only Claude Partner Network organisations can sit the real exams.
- Exam flow per category: one question per screen, a navigation rail for long sets, a timer at the official pace, submit with a confirmation, then results.
- Inferred (mode question unanswered): two modes. Exam mode is timed and shows results after submit; practice mode shows instant per-question feedback.
- Scoring: raw accuracy mapped to a 100–1000 scaled score by a linear estimate (100 + 900 × accuracy); 720 passes. Always labelled as an estimate, never as the official algorithm. Inferred (scoring question unanswered).
- Results include per-domain accuracy, an enthusiastic line of praise for each correct answer (the user asked for a "舔狗" voice), and for each wrong answer the correct option, the reason, and a copy-ready agent prompt.
- Storage is local to the browser only. An exam in progress lives in sessionStorage and resumes after a reload; a saved session whose question numbers no longer exist is discarded. The last result per exam and the mode and question-count settings live in localStorage, which is how the homepage marks the last score in red pen. "Abandon" in the submit dialog clears the session without recording a result.
- Never claim to be official; never present practice items as real exam items; the repository's unofficial notice must appear.

## Brand Commitments

- The site is the Chinese practice-exam companion to awesome-claude-certifications, named "Claude 认证模拟答题卡".
- Visual world, chosen by the user on the impeccable decision page on 2026-12-16: a standardised answer sheet graded in red pen ("答题卡与红笔"). White paper on a graphite-grey desk, black printed rules, a heavy printed gothic for titles, pencil-filled bubbles, and red reserved for grading marks. Recorded in `DESIGN.md`.
- Homepage structure: the printed master table, which is the sketch the user picked. The second decision round (three alternative structures) went unanswered; the user reviewed the built site the same day and accepted it.
- The unofficial notice in the header reads "非官方出品 · 模拟题，非真题". The earlier wording "非官方 · 原创模拟题" was read by the user as "非原创题库" (a non-original question bank); do not bring it back.
- The repository link (https://github.com/Michaelooo/awesome-claude-certifications) is always reachable: a GitHub button in the homepage header, the full address in the homepage footer, and links on the exam page.
- Voice: Simplified Chinese, plain and warm. Praise for correct answers is deliberately over-the-top and affectionate; wrong-answer analysis stays precise and never scolds.

## Evidence on Hand

- 151 original practice questions in Chinese with tag, stem, four options, answer, and a one-paragraph reason: `zh/*.md`, translated from `exams/*.md` and `badges/claude-code-partner-badge.md`.
- Exam facts (items, duration, fees, pass mark, eligibility) in the "At a glance" tables of `exams/*.md` and in `exam-rules.md`, fact-checked 2026-12-15.
- No official scaled-score formula is published in the repository; none may be fabricated.
- Badge images and course artwork belong to Anthropic and identify each credential only; they are not site branding.

## Product Principles

1. Honest about status: every results screen says the site is unofficial and the scaled score is an estimate.
2. One question at a time; long sets are navigable, never a wall of questions.
3. The result must teach: every wrong answer gets its reason and a way to go deeper.
4. Zero friction: no account, no loading screen, works from a cold start on a phone.

## Accessibility & Inclusion

Not established by the user. Default target: WCAG 2.1 AA contrast, full keyboard operation of the exam flow, and prefers-reduced-motion respected.
