**[🏠 Home](README.md)** · **[🧭 Start here](start-here.md)** · **[📝 Exams](exams/README.md)** · **[🏅 Badges](badges/README.md)** · **[🎓 Free courses](free-courses.md)** · **[📋 Exam rules](exam-rules.md)** · **[💬 Tips](community-tips.md)**

# 💬 What candidates say: experiences and tips

What people who took the exams reported. **This is candidate experience, not official information.** Where it conflicts with Anthropic's pages, the official fact wins.

[![Get a personal prep checklist](https://img.shields.io/badge/Get_a_personal_prep_checklist-d97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20am%20preparing%20for%20a%20Claude%20certification%20exam.%20Share%20the%20most%20useful%20preparation%20tips%20and%20common%20mistakes%20for%20these%20exams%2C%20then%20ask%20which%20exam%20I%20am%20taking%20and%20build%20me%20a%20personal%20checklist%20for%20the%20last%20two%20weeks%20before%20exam%20day.)

## Timeline as candidates reported it

| **When** | **What was reported** |
|---|---|
| 2025 (Apr-Sep) | Free Anthropic Academy courses with certificates of completion (MCP, [Claude Code in Action](https://academy.claude.com/courses/claude-code-in-action), [AI Fluency for students](https://academy.claude.com/courses/ai-fluency-for-students) and educators). |
| 14 Jul 2025 | Claude Builder Club and Campus Ambassador student programs (10 weeks, \$1,750 incentive at the time). |
| 12-13 Mar 2026 | Claude Certified Architect - Foundations launches with the Claude Partner Network; viral posts wrongly called it free for everyone (free only for the first 5,000 partner employees). |
| 30 Jun 2026 | Delivery moves from ProctorFree to Pearson VUE. |
| 8-9 Jul 2026 | Partner webinar "certification portfolio" slide: Associate \$99, Developer Foundations \$125, Architect Foundations \$99 to \$125, Architect Professional \$175; three new exams open. |
| ~9-10 Jul 2026 | First Claude Partner Badge: Claude Code earners post their badges. |
| 20 Aug 2026 | "Claude Academy is now live" (academy.claude.com), free for anyone. The most-engaged post in this research: about 38K likes, 46K bookmarks, 10.4M impressions. |
| 2 Sep 2026 | Claude Campus Ambassadors applications open (three tracks). |
| Oct 2026 | Exams available in Japanese. |
| 2 Nov 2026 | Notice: CCAO-F, CCDV-F and CCAR-P change on 7 Dec; new guides on 17 Nov. |
| mid/late Nov 2026 | Developer - Professional (CCDV-P) appears as the fifth exam; first "all five" posts. |
| 8 Dec 2026 | Updated exams confirmed at 70 questions (60 scored). |

## Exam experiences, condensed

| **Exam** | **What candidates said** | **Sources** |
|---|---|---|
| CCAR-F | Harder than expected; long questions where a word or two flips the answer; about half are "keyword hunts" with two plausible options. Candidates used 90-120 minutes even after scoring 90%+ in practice. Punished habits: fixing symptoms downstream instead of root causes, and over-engineering (a single well-tooled agent can beat a multi-agent design). Review the score report for weak objectives. | ,  |
| CCAO-F | Tougher than expected; several defensible answers, pick the best. Study connectors and their limits (they came up and prep covers them lightly). One candidate scored 884 after module quizzes and a domain-weighted mock in a Claude Project. | |
| CCDV-F | One domain (Applications & Integration) is about a third of the old exam, so weight study time. Re-explain unclear course paragraphs with Claude. Some passed in days with prior experience. |  |
| CCAR-P | Several passers rank it easier than CCAR-F despite the "Professional" label. One Pearson session was stopped 8 questions before the end (Sep 2026). |  |
| CCDV-P | Newest exam; candidates advise taking it early. Few public experience reports yet. | |

*Difficulty ranking reported by Japanese passers: CCAO-F (easiest) \< CCDV-F \< CCAR-P \< CCAR-F (hardest). This is opinion, not official.*

## The most repeated prep tips

> **1.** Read the official exam guide cover to cover before anything else; many call it the single most useful resource.
>
> **2.** Build rather than memorise: an agent loop, a coordinator with two subagents, vague then fixed tool descriptions, a CLAUDE.md hierarchy, a CI run with -p.
>
> **3.** Use Claude as a tutor: a Claude Project grounded in your notes and the exam guide, quizzes after each module, then a full timed domain-weighted mock.
>
> **4.** Learn the anti-patterns the exams love (prompt instead of hook, parsing text instead of stop_reason, user-level instead of project-level config).
>
> **5.** Know the small commands and options daily users skip: tool_choice modes, --resume, fork sessions, output format flags.
>
> **6.** Do the official sample questions before checking the key and explain why each distractor is wrong. The old official practice exam was retired.
>
> **7.** Book the exam date early as a forcing function; reported timelines range from 2 intensive weeks to 6-12 weeks.
>
> **8.** If English slows you down, book in Japanese where that applies (one candidate failed in English and passed after Japanese launched).

## Problems candidates reported (and how to avoid them)

| **Problem reported** | **Prevention** |
|---|---|
| Paid but no Pearson login, or Pearson had no record of the purchase | Register through Partner Academy SSO (since 12 Nov 2026) with your company email; keep the receipt; contact the certification support address in the [exam rules](exam-rules.md) page at once. |
| Name mismatch unresolved before the exam | Make your Partner Academy and Pearson profile names match your ID exactly weeks before booking. |
| Exam stopped or a score of 0 after a technical failure | Run the OnVUE system test on the same machine and network; close VPNs and background apps; or choose a test centre. |
| Voucher lost after a failed reschedule | Reschedule well inside the official window (48 h test centre, 1 h OnVUE per FAQ) and screenshot confirmations. |
| Independent developers excluded | The exams require Partner Network membership via a company email. Free Academy badges are open to all. |

## Misleading viral claims to ignore

- "Anthropic is giving away the certification for free" (Mar 2026, millions of views): only the first 5,000 partner employees got free CCAR-F attempts; exams are paid, courses are free.

- "Free until 31 August for everyone" (Jul 2026, Spanish): a 100% discount applied to Global Premier partners only (the FAQ read on 15 Dec 2026 says Global Premier is 100% off until 31 Dec 2026).

- "Valid 6 months": true only before the 30 June 2026 change; now 12 months.

- "Agentic domain is 35%": wrong; it is 27% of CCAR-F.

- Badges from Academy courses called "Claude certifications": they are completion badges, not proctored certifications.

## Programme slides and pages

<p align="center"><img src="assets/img/image48.jpg" width="570"><br><sub>Partner webinar slide: what changed when certification moved to Pearson and Credly.</sub></p>

<p align="center"><img src="assets/img/image49.jpg" width="570"><br><sub>Partner webinar slide: the certification portfolio and launch prices (July 2026).</sub></p>

<p align="center"><img src="assets/img/image64.jpg" width="561"><br><sub>The Architect - Foundations course page in Anthropic Academy (June 2026).</sub></p>

<p align="center"><img src="assets/img/image74.jpg" width="570"><br><sub>The Architect - Foundations page with its guide, security and retakes table.</sub></p>

<p align="center"><img src="assets/img/image112.jpg" width="395"><br><sub>Claude Campus Ambassador programme cards: builders, thinkers and researchers.</sub></p>

---

**[🏠 Home](README.md)** · **[🧭 Start here](start-here.md)** · **[📝 Exams](exams/README.md)** · **[🏅 Badges](badges/README.md)** · **[🎓 Free courses](free-courses.md)** · **[📋 Exam rules](exam-rules.md)** · **[💬 Tips](community-tips.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-certifications?style=for-the-badge&logo=github&label=Star&color=d97757)](https://github.com/RitOnchain/awesome-claude-certifications)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Facts checked 2026-12-15 · **Unofficial guide**, not affiliated with or endorsed by Anthropic · Practice questions are original, never real exam items · [Report a mistake](https://github.com/RitOnchain/awesome-claude-certifications/issues/new/choose)</sub>
