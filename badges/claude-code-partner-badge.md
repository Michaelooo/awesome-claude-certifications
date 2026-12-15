**[🏠 Home](../README.md)** · **[🧭 Start here](../start-here.md)** · **[📝 Exams](../exams/README.md)** · **[🏅 Badges](../badges/README.md)** · **[🎓 Free courses](../free-courses.md)** · **[📋 Exam rules](../exam-rules.md)** · **[💬 Tips](../community-tips.md)**

# Claude Partner Badge: Claude Code

> Free partner learning path with a capstone and a 34-question assessment.

[![Ask Claude about this badge](https://img.shields.io/badge/Ask_Claude_about_this_badge-d97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Explain%20the%20Claude%20Partner%20Badge%3A%20Claude%20Code%20in%20simple%20words%3A%20what%20it%20is%2C%20who%20can%20get%20it%2C%20the%20steps%20to%20earn%20it%20and%20how%20to%20prepare.%20Then%20ask%20about%20my%20role%20and%20tell%20me%20if%20it%20fits%20me%20and%20what%20to%20do%20first.)

| <img src="../assets/img/image6.png" width="270"> | <img src="../assets/img/image17.png" width="270"> |
|---|---|
| Credly badge | Learning path artwork |

<sub>The Claude Partner Badge: Claude Code (official Credly image and Partner Academy path artwork).</sub>
> [!IMPORTANT]
> **What it is (and is not)**
>
> A partner-only, free, self-paced Partner Academy learning path that ends in a capstone and an online assessment. It is NOT a proctored Pearson exam, it has no exam fee, and the Credly entry does not list it as one of the "Claude Certified" credentials.
>
> Earned on Credly from about 9-10 July 2026. The assessment page calls the path "Partner Specialization: Claude Code" in places; same program.

## At a glance

| **Issuer** | Anthropic, via Credly |
|---|---|
| **Who can take it** | Claude Partner Network members (Partner Academy access) |
| **Credly criteria** | Complete the learning path: 8 courses, a capstone project and the assessment |
| **Time** | About 12 hours of course time plus about 10-15 hours of practice exercises and artifacts (official estimate) |
| **Assessment** | 34 scenario-based questions, single- and multi-select, drawn from all eight courses (official assessment page) |
| **Cost / attempts** | Free; up to four attempts a year; no visible countdown timer; pass mark not shown afterwards. |
| **Credly skills** | Claude, Claude Code, Deployment |
| **Links** | [Learning path](https://anthropic-partners.skilljar.com/path/partner-badge-claude-code) \| [Assessment](https://anthropic-partners.skilljar.com/claude-code-delivery-readiness-assessment) \| [Credly badge](https://www.credly.com/org/anthropic/badge/claude-partner-badge-claude-code) |

## The eight courses and the capstone

| **\#** | **Course** | **Lessons** | **What you will be able to do** |
|---|---|---|---|
| 1 | Product Foundations | 3 | Explain Claude Code, choose Haiku/Sonnet/Opus, match one of the four deployment paths to a client's cloud posture |
| 2 | Installation and Environments | 5 | CLI install, VS Code and JetBrains, dev containers, headless CI; what IT must confirm before install day. Artifact: Installation Configuration Pack |
| 3 | Deployment Architecture | 5 | Four paths, feature parity gaps, corporate proxies, LLM gateway pattern, data residency and ZDR eligibility |
| 4 | Configuration and Customization | 5 | Four configuration sources and their precedence, CLAUDE.md scopes, settings.json vs settings.local.json, custom slash commands, output styles |
| 5 | Extensibility | 8 | MCP servers and allowlists, MCP tunnel, Skills, hook lifecycle, subagents, plugin marketplaces and versioning |
| 6 | Security and Governance | 6 | managed-settings.json, permission system, sandboxed bash and filesystem scoping, SSO (SAML/OIDC), SCIM, IP allowlisting, ZDR and retention, SOC 2 Type II and HIPAA mapping |
| 7 | Administration and Measurement | 6 | Seat types and roles, Analytics API, Compliance API, OpenTelemetry pipeline, audit logs, cost attribution and spend controls |
| 8 | Delivery Methodology | 7 | Qualify use cases for ROI, design pilots, capture baselines, phased rollout, champions, failure modes, a 30-day activation timeline |
| C | Capstone | 4 | Four guided exercises: multi-file refactor, test generation and debugging, CI/CD via GitHub Actions, troubleshooting playbook. Submit code, a decision log and a metrics snapshot |

*Lesson counts per course are as reported by people who took the path; course descriptions are from the official path page.*

## What the 34-question assessment draws on

- Model selection and deployment path: right model tier for the task, recommending a path from the client's cloud commitments, and what the client gives up by not going direct.

- Install and environment troubleshooting: hangs, proxy failures and certificate errors.

- Configuration and governance: which scope wins when settings conflict; what belongs in CLAUDE.md versus managed-settings.json; enforcing policy without over-restricting.

- Extensibility decisions: MCP governance, effective Skill descriptions, subagents versus parallel instances.

- Administration, measurement and delivery methodology scenarios.

## Preparation plan (2-3 weeks part-time)

- [ ] **Days 1-3:** Courses 1-3. Build your own deployment decision doc for two imaginary clients (one AWS-committed, one Google Cloud-committed).
- [ ] **Days 4-6:** Course 4. Create a repo with company-wide and repo-level CLAUDE.md, settings.json, settings.local.json and two custom slash commands. Verify which setting wins in a conflict.
- [ ] **Days 7-9:** Course 5. Add one MCP server, one Skill, two hooks (e.g. format-after-edit, block writes to a protected path) and a subagent; package them as a plugin.
- [ ] **Days 10-12:** Courses 6-7. Draft managed-settings.json for a regulated client; sketch the OpenTelemetry pipeline and a per-team cost report.
- [ ] **Days 13-15:** Course 8 and the capstone exercises. Keep a decision log from day one; it is part of the submission.
- [ ] **Days 16:** Assessment. Read each scenario for the client constraint that decides the answer.

## Practice questions (written for this guide)

**Q1.** `Configuration` A bank wants to guarantee that no developer can connect Claude Code to unapproved MCP servers, regardless of their personal settings. Where does that control belong?

- **A.** Each repo's CLAUDE.md
- **B.** Organisation-managed settings (managed-settings.json) with an MCP allow/deny list
- **C.** Each developer's settings.local.json
- **D.** A slash command

<details><summary><b>Show answer</b></summary>

**Answer: B.** Managed settings sit at the top of the precedence order and are meant for enforced policy; CLAUDE.md is guidance, not enforcement.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Partner%20Badge%3A%20Claude%20Code.%20Practice%20question%3A%20A%20bank%20wants%20to%20guarantee%20that%20no%20developer%20can%20connect%20Claude%20Code%20to%20unapproved%20MCP%20servers%2C%20regardless%20of%20their%20personal%20settings.%20Where%20does%20that%20control%20belong%3F%20Options%3A%20A%29%20Each%20repo%27s%20CLAUDE.md%20B%29%20Organisation-managed%20settings%20%28managed-settings.json%29%20with%20an%20MCP%20allow%2Fdeny%20list%20C%29%20Each%20developer%27s%20settings.local.json%20D%29%20A%20slash%20command%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q2.** `Deployment` A client has a large committed spend with its cloud provider and strict data-residency rules. What do you check before recommending a cloud-provider path over going direct?

- **A.** Only the per-token price
- **B.** Feature parity gaps between paths, residency options, and auth/billing implications, because the choice is hard to reverse after rollout
- **C.** Whether developers prefer VS Code
- **D.** Nothing; all paths are identical

<details><summary><b>Show answer</b></summary>

**Answer: B.** The path shapes billing, auth, compliance and feature availability.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Partner%20Badge%3A%20Claude%20Code.%20Practice%20question%3A%20A%20client%20has%20a%20large%20committed%20spend%20with%20its%20cloud%20provider%20and%20strict%20data-residency%20rules.%20What%20do%20you%20check%20before%20recommending%20a%20cloud-provider%20path%20over%20going%20direct%3F%20Options%3A%20A%29%20Only%20the%20per-token%20price%20B%29%20Feature%20parity%20gaps%20between%20paths%2C%20residency%20options%2C%20and%20auth%2Fbilling%20implications%2C%20because%20the%20choice%20is%20hard%20to%20reverse%20after%20rollout%20C%29%20Whether%20developers%20prefer%20VS%20Code%20D%29%20Nothing%3B%20all%20paths%20are%20identical%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q3.** `Delivery` Two weeks into a pilot, usage drops after initial excitement. What does the delivery methodology suggest first?

- **A.** Expand the rollout to more teams
- **B.** Revisit the success baseline, re-engage the chosen champions and target concrete workflows with measurable outcomes
- **C.** Switch to a bigger model
- **D.** End the pilot

<details><summary><b>Show answer</b></summary>

**Answer: B.** Adoption is managed through champions, baselines and scoped use cases; widening a stalling pilot usually makes it worse.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Partner%20Badge%3A%20Claude%20Code.%20Practice%20question%3A%20Two%20weeks%20into%20a%20pilot%2C%20usage%20drops%20after%20initial%20excitement.%20What%20does%20the%20delivery%20methodology%20suggest%20first%3F%20Options%3A%20A%29%20Expand%20the%20rollout%20to%20more%20teams%20B%29%20Revisit%20the%20success%20baseline%2C%20re-engage%20the%20chosen%20champions%20and%20target%20concrete%20workflows%20with%20measurable%20outcomes%20C%29%20Switch%20to%20a%20bigger%20model%20D%29%20End%20the%20pilot%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


Why bother: the badge shows delivery readiness for Claude Code rollouts and is publicly verifiable on Credly. Partner firms post it as a company milestone (see the [candidate tips](../community-tips.md) page). Whether and how it counts toward partner tier is not stated on the official pages we read.

---

**[🏠 Home](../README.md)** · **[🧭 Start here](../start-here.md)** · **[📝 Exams](../exams/README.md)** · **[🏅 Badges](../badges/README.md)** · **[🎓 Free courses](../free-courses.md)** · **[📋 Exam rules](../exam-rules.md)** · **[💬 Tips](../community-tips.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-certifications?style=for-the-badge&logo=github&label=Star&color=d97757)](https://github.com/RitOnchain/awesome-claude-certifications)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Facts checked 2026-12-15 · **Unofficial guide**, not affiliated with or endorsed by Anthropic · Practice questions are original, never real exam items · [Report a mistake](https://github.com/RitOnchain/awesome-claude-certifications/issues/new/choose)</sub>
