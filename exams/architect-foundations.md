**[🏠 Home](../README.md)** · **[🧭 Start here](../start-here.md)** · **[📝 Exams](../exams/README.md)** · **[🏅 Badges](../badges/README.md)** · **[🎓 Free courses](../free-courses.md)** · **[📋 Exam rules](../exam-rules.md)** · **[💬 Tips](../community-tips.md)**

# Claude Certified Architect - Foundations (CCAR-F)

> For solution architects who design production apps with Claude.

[![Be my tutor](https://img.shields.io/badge/Be_my_tutor-d97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Be%20my%20tutor%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20First%20ask%20me%205%20quick%20questions%20to%20find%20my%20level.%20Then%20teach%20me%20one%20exam%20domain%20at%20a%20time%20in%20simple%20words%20with%20real%20work%20examples%2C%20and%20quiz%20me%20after%20each%20one.%20Do%20not%20use%20real%20exam%20questions%3B%20write%20your%20own%20in%20the%20same%20style.) [![Build my study plan](https://img.shields.io/badge/Build_my_study_plan-d97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Build%20me%20a%20week-by-week%20study%20plan%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Ask%20me%20my%20background%2C%20how%20many%20hours%20per%20week%20I%20have%20and%20my%20exam%20date%20first.%20Then%20give%20a%20plan%20with%20free%20Claude%20Academy%20courses%2C%20hands-on%20practice%20tasks%20and%20a%20checkpoint%20for%20each%20week.) [![Give me a mock test](https://img.shields.io/badge/Give_me_a_mock_test-d97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Give%20me%20a%20timed%20mock%20test%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam%3A%2010%20scenario-based%20multiple-choice%20questions%20weighted%20by%20the%20official%20exam%20domains%2C%20one%20at%20a%20time.%20Do%20not%20reveal%20answers%20until%20I%20finish%2C%20then%20score%20me%20by%20domain%20and%20tell%20me%20what%20to%20study%20next.%20Write%20original%20questions%20only.)

| <img src="../assets/img/image4.png" width="225"> | <img src="../assets/img/image19.png" width="225"> | <img src="../assets/img/image20.jpg" width="225"> |
|---|---|---|
| Credly badge | Architect role artwork | Prep catalogue tile |

<sub>Official visuals for Architect - Foundations, the first Claude certification (launched 12 March 2026).</sub>

## At a glance

| **Exam code** | CCAR-F (often written "CCA-F" in early posts) |
|---|---|
| **Level** | Foundations |
| **Items** | 60 |
| **Structure** | 4 scenarios drawn at random from a bank of 6; each scenario frames a set of questions |
| **Item format** | Multiple choice and multiple response; each item states how many to select |
| **Time** | 120 minutes (2.0 min per item) |
| **Pass mark** | 720 / 1,000 |
| **Fee** | \$125 USD (it was \$99 for registrations before 30 June 2026) |
| **Prerequisites** | None. Ideal candidate: 6+ months [building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api), Agent SDK, Claude Code and MCP. |
| **Validity** | 12 months (certs earned before 30 Jun 2026 under the old 6-month rule were extended to 12 months) |
| **Partner tier** | Counts toward tier eligibility |
| **Exam guide** | [v1.1, effective Nov 2026 (PDF)](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf). Content identical to v1.0 (July 2026) apart from layout; no Dec 7 change for this exam. |
| **Free prep** | [CCAR-F prep courses](https://anthropic-partners.skilljar.com/page/claude-certified-architect-foundations-prep-courses) (7 Claude Academy-style courses) |

## Who it is for

Solution architects who design and implement production applications with Claude and make trade-off decisions: Agent SDK multi-agent orchestration, Claude Code team configuration, MCP tool/resource design, reliable structured output, context management across long documents and handoffs, CI/CD integration, and escalation/reliability design. Questions come from realistic customer use cases. Credly skills: AI System Design, Claude Agent SDK, Claude Code configuration, Context Management, Generative AI Architecture, LLMs, Multi-Agent Orchestration, Production reliability, Prompt Engineering, Structured output, Tool & MCP design.

## Blueprint

| **\#** | **Domain** | **Weight** | **Approx. items (of 60)** |
|---|---|---|---|
| 1 | Agentic Architecture & Orchestration | 27% | 16 |
| 2 | Tool Design & MCP Integration | 18% | 11 |
| 3 | Claude Code Configuration & Workflows | 20% | 12 |
| 4 | Prompt Engineering & Structured Output | 20% | 12 |
| 5 | Context Management & Reliability | 15% | 9 |

## The six exam scenarios (you get four)

| **Scenario** | **Setting** | **Primary domains** | **What to be ready for** |
|---|---|---|---|
| 1\. Customer Support Resolution Agent | Agent SDK agent with MCP tools get_customer, lookup_order, process_refund, escalate_to_human; target 80%+ first-contact resolution while escalating correctly. | Agentic Architecture; Tool Design & MCP; Context & Reliability | Prerequisite gates before refunds; tool description quality; escalation criteria with few-shot examples; structured handoffs; hooks for refund limits. |
| 2\. Code Generation with Claude Code | Team uses Claude Code for generation, refactoring, debugging and docs with custom slash commands, CLAUDE.md and plan mode decisions. | Claude Code Config; Context & Reliability | Where files live (project vs user scope), rules with path globs, Skills frontmatter, plan vs direct execution, Explore subagent. |
| 3\. Multi-Agent Research System | Coordinator delegates to search, document analysis, synthesis and report subagents producing cited reports. | Agentic Architecture; Tool Design; Context & Reliability | Task tool, explicit context passing, parallel spawning, error propagation, provenance and conflict handling. |
| 4\. Developer Productivity with Claude | Agent SDK tool that explores codebases, explains legacy systems, generates boilerplate, using Read/Write/Bash/Grep/Glob and MCP servers. | Tool Design; Claude Code Config; Agentic Architecture | Choosing Grep vs Glob vs Read/Edit, incremental exploration, MCP vs built-in tools, context degradation in long sessions. |
| 5\. Claude Code for Continuous Integration | Claude Code in CI for automated reviews, test generation and PR feedback with few false positives. | Claude Code Config; Prompt Engineering & Structured Output | -p flag, --output-format json + --json-schema, explicit review criteria, independent reviewer instance, not repeating old findings, batch vs sync. |
| 6\. Structured Data Extraction | Extract data from unstructured documents, validate with JSON schemas, handle edge cases, feed downstream systems. | Prompt Engineering & Structured Output; Context & Reliability | tool_use with schemas, nullable fields, enums with other/unclear, retry with validation errors, batch API, confidence-based human review. |

Because only four of six appear, prepare all six. Each scenario is a story you will see for 10-20 questions, so read the scenario framing carefully once and keep its constraints (targets, tools, SLAs) in mind.

## All 30 task statements: key concepts to master

Condensed in this guide's own words from the official knowledge and skills lists. Use it as a checklist: you should be able to explain each line and recognise its anti-pattern in an answer option.

### Domain 1. Agentic Architecture & Orchestration (27%)

| **Task statement** | **What you must know and be able to do** |
|---|---|
| 1.1 Agentic loops | Loop = send request, inspect stop_reason, run the requested tool, append the tool_result, repeat. Continue on "tool_use", stop on "end_turn". Anti-patterns: parsing the model's prose to decide when to stop, arbitrary iteration caps as the main stop rule, treating any assistant text as "done". |
| 1.2 Coordinator-subagent orchestration | Hub-and-spoke: the coordinator routes all communication, handles errors and aggregates. Subagents do not inherit the coordinator's history. Coordinator picks which subagents to call per query, splits scope to avoid duplication, and loops (find gaps, re-delegate, re-synthesise). Watch for decompositions too narrow to cover a broad topic. |
| 1.3 Subagent invocation and context passing | Subagents are spawned with the Task tool; the coordinator's allowedTools must include "Task". Pass everything the subagent needs explicitly in its prompt (prior findings, sources). Use structured formats that keep content and metadata (URL, doc, page) separate. Parallelise by emitting several Task calls in one response. AgentDefinition holds description, system prompt and tool restrictions. fork-based sessions explore alternatives from a shared baseline. Give subagents goals and quality criteria, not step-by-step scripts. |
| 1.4 Enforcement and handoffs | Programmatic enforcement (hooks, prerequisite gates) beats prompt instructions when compliance must be guaranteed (e.g. identity check before a refund). Split multi-issue requests, investigate in parallel, then answer once. Escalation handoffs need a structured summary (customer ID, root cause, amount, recommended action) because the human may not see the transcript. |
| 1.5 Agent SDK hooks | PostToolUse hooks normalise messy tool output (timestamps, status codes) before the model sees it. Pre-call interception blocks policy violations (e.g. refunds above a limit) and redirects to escalation. Hooks = deterministic; prompts = probabilistic. |
| 1.6 Task decomposition | Fixed prompt chains for predictable multi-aspect work (per-file review then cross-file pass); dynamic, adaptive decomposition for open-ended investigation (map the system, find high-impact areas, plan, adapt). |
| 1.7 Sessions: resume and fork | Named resumption with --resume \<name\>; fork_session for parallel branches. When files changed, tell the resumed session what changed. If old tool results are stale, start fresh with a structured summary instead of resuming. |

### Domain 2. Tool Design & MCP Integration (18%)

| **Task statement** | **What you must know and be able to do** |
|---|---|
| 2.1 Tool interfaces | Descriptions are the main signal for tool selection. Include inputs, example queries, edge cases and when NOT to use the tool. Overlapping names/descriptions cause misrouting: rename and split generic tools into purpose-specific ones. Check system prompts for keywords that bias tool choice. |
| 2.2 Structured MCP errors | Use the MCP isError flag. Return errorCategory (transient / validation / business / permission), an isRetryable flag and a readable message. Generic "operation failed" prevents good recovery. Distinguish an access failure from a valid empty result. Recover locally from transient errors; propagate only what you cannot fix, with partial results. |
| 2.3 Tool distribution and tool_choice | Too many tools (e.g. 18 vs 4-5) hurts selection. Give each subagent only role-relevant tools, plus narrowly scoped cross-role tools for frequent needs. tool_choice: "auto" (may answer in text), "any" (must call some tool), forced {"type":"tool","name":...} (must call that tool, e.g. run extract_metadata first). |
| 2.4 MCP servers in Claude Code and agents | Project scope: .mcp.json in the repo (shared). User scope: ~/.claude.json (personal/experimental). Use environment-variable expansion (e.g. \${GITHUB_TOKEN}) instead of committing secrets. All configured servers' tools are available at once. MCP resources expose catalogs (schemas, docs) to cut exploratory calls. Prefer community servers for standard systems (e.g. Jira); build custom ones for team-specific workflows. Improve MCP tool descriptions so the agent does not default to Grep. |
| 2.5 Built-in tools | Grep = search file contents; Glob = find files by name pattern; Read/Write = whole files; Edit = targeted change anchored on unique text (fallback to Read + Write when the anchor is not unique). Build understanding incrementally: Grep for entry points, then Read along imports. |

### Domain 3. Claude Code Configuration & Workflows (20%)

| **Task statement** | **What you must know and be able to do** |
|---|---|
| 3.1 CLAUDE.md hierarchy | User (~/.claude/CLAUDE.md, personal, not shared), project (.claude/CLAUDE.md or root CLAUDE.md, shared via git), directory-level files. @import to pull in topic files; .claude/rules/ for topic rule files. /memory shows which memory files are loaded. Classic bug: team rule placed at user level so new teammates never get it. |
| 3.2 Slash commands and Skills | Project commands in .claude/commands/ (shared); personal in ~/.claude/commands/. Skills live in .claude/skills/\<name\>/SKILL.md with frontmatter: context: fork (run isolated, keep main context clean), allowed-tools (restrict tools), argument-hint (prompt for parameters). Skills = on-demand workflows; CLAUDE.md = always-loaded standards. Personal variants go in ~/.claude/skills/ under a different name. |
| 3.3 Path-specific rules | .claude/rules/ files with YAML frontmatter paths: \["glob/\*\*/\*"\] load only when editing matching files (e.g. \*\*/\*.test.tsx). Better than directory CLAUDE.md for conventions spread across the codebase. |
| 3.4 Plan mode vs direct execution | Plan mode for large, multi-file, architectural or multi-option changes (e.g. migrations touching dozens of files); direct execution for clear, scoped fixes. The Explore subagent isolates verbose discovery. Often: plan first, then execute. |
| 3.5 Iterative refinement | Give 2-3 concrete input/output examples when prose is misread; test-driven iteration (write tests, share failures); the interview pattern (let Claude ask clarifying questions first); bundle interacting issues in one message, fix independent ones sequentially. |
| 3.6 Claude Code in CI/CD | Use -p / --print for non-interactive runs (avoids hangs). --output-format json with --json-schema for machine-parseable findings (e.g. inline PR comments). Put testing standards and fixtures in CLAUDE.md. Review with an independent session, not the one that wrote the code. On re-runs, pass prior findings and report only new or unresolved issues; pass existing tests to avoid duplicates. |

### Domain 4. Prompt Engineering & Structured Output (20%)

| **Task statement** | **What you must know and be able to do** |
|---|---|
| 4.1 Explicit criteria | Specific categorical criteria ("flag only when the comment contradicts the code") beat vague ones ("be conservative", "only high confidence"). High false-positive categories destroy trust: temporarily disable them while you fix the prompt. Define severity levels with code examples. |
| 4.2 Few-shot prompting | The most effective fix for inconsistent format or judgment: 2-4 targeted examples, especially for ambiguous cases, showing why one choice beats alternatives. Helps generalisation and reduces hallucination in extraction from varied documents. |
| 4.3 Structured output via tool_use | Tool use with a JSON schema guarantees syntactically valid output but not semantic correctness (totals that do not add up). tool_choice "any" when several schemas exist; forced tool when one must run first. Make fields optional/nullable when the source may lack them (prevents fabrication). Use enums with "unclear" and "other" + detail string. |
| 4.4 Validation and retry loops | Retry with the specific validation error appended (plus the document and failed extraction). Retries do not help when the information is not in the source. Add fields like detected_pattern for feedback analysis, calculated_total vs stated_total and conflict_detected for self-checks. |
| 4.5 Batch processing | Message Batches API: ~50% cheaper, up to 24-hour window, no latency guarantee, no multi-turn tool calling inside a request, custom_id to match requests and responses. Use for overnight/weekly jobs, not blocking pre-merge checks. Resubmit only failures (by custom_id), chunk oversized docs, refine prompts on a sample before the big run, compute submission cadence from the SLA. |
| 4.6 Multi-instance and multi-pass review | Self-review in the same session is weak (it keeps its own reasoning). Use an independent instance to review. Split big reviews into per-file passes plus a cross-file integration pass. Have findings carry confidence to route human review. |

### Domain 5. Context Management & Reliability (15%)

| **Task statement** | **What you must know and be able to do** |
|---|---|
| 5.1 Preserving critical information | Progressive summarisation loses numbers, dates and promises; "lost in the middle" effect; verbose tool results eat context. Extract key facts into a persistent "case facts" block, trim tool output to relevant fields, put key summaries at the start with clear headers, have subagents return structured data with metadata. |
| 5.2 Escalation and ambiguity | Escalate on explicit requests for a human (immediately), policy gaps or exceptions, or lack of progress; not on sentiment or self-reported confidence. Offer to resolve simple issues while acknowledging frustration. With multiple matching records, ask for another identifier rather than guessing. |
| 5.3 Error propagation in multi-agent systems | Return failure type, attempted query, partial results and alternatives. Distinguish timeouts from genuine empty results. Do not silently return empty success, and do not kill the whole workflow for one failure. Annotate coverage gaps in the final synthesis. |
| 5.4 Large codebase exploration | Long sessions degrade (vague "typical pattern" answers). Use scratchpad files for findings, subagents for focused questions, summaries between phases, manifests for crash recovery, and /compact. |
| 5.5 Human review and confidence calibration | Overall accuracy (e.g. 97%) can hide weak document types or fields. Use stratified random sampling of high-confidence outputs, field-level confidence calibrated on labelled sets, and route low-confidence or contradictory cases to humans. |
| 5.6 Provenance and uncertainty | Keep claim-to-source mappings through every summarisation step. When credible sources conflict, keep both values with attribution. Capture publication dates so time differences are not read as contradictions. Separate well-established from contested findings; render data types appropriately (tables for financials, prose for news). |

## Technologies list and scope (from the guide appendix)

**In scope (tested):** Agent SDK (agent definitions, loops, stop_reason, hooks, Task-tool subagents, allowedTools); MCP (servers, tools, resources, isError, descriptions, .mcp.json, env var expansion); Claude Code (CLAUDE.md hierarchy, .claude/rules with paths, commands, skills frontmatter, plan mode, /memory, /compact, --resume, fork_session, Explore subagent); CLI flags -p, --output-format json, --json-schema; Claude API tool_use, tool_choice, stop reasons, max_tokens, system prompts; Message Batches; JSON Schema; Pydantic validation; built-in tools; few-shot; prompt chaining; context management; session management; confidence calibration.

**Out of scope (will not appear):** fine-tuning; API auth, billing and account management; deep language/framework specifics; hosting MCP servers (infra, networking, containers); Claude internals and training; Constitutional AI/RLHF; embeddings and vector DB internals; computer use; vision; streaming/SSE implementation; rate limits, quotas and pricing calculations; OAuth and key rotation; cloud-provider specifics; benchmarks; prompt caching implementation details beyond knowing it exists; tokenisation specifics.

> [!IMPORTANT]
> **Important nuance**
>
> Some topics that are out of scope for CCAR-F (streaming, caching details, cloud providers, rate limits) ARE tested on Developer - Foundations/Professional and Architect - Professional. Do not carry the CCAR-F out-of-scope list over to the other exams.

## Official prep: the seven recommended free courses

| **Course** | **Why it matters for CCAR-F** |
|---|---|
| [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api) | Tool use, structured output, RAG, agents, MCP, prompt evaluation: the backbone of Domains 1, 2 and 4 |
| [Claude Code in Action](https://academy.claude.com/courses/claude-code-in-action) | Long sessions, permission modes, hooks, headless runs, GitHub Actions: Domain 3 and Scenario 5 |
| [Introduction to Model Context Protocol](https://academy.claude.com/courses/introduction-to-model-context-protocol) | Build servers and clients; tools, resources, prompts: Domain 2 |
| [Claude 101](https://academy.claude.com/courses/claude-101) | Product vocabulary |
| [AI Fluency: Framework & Foundations](https://academy.claude.com/courses/ai-fluency-framework-foundations) | Delegation and diligence judgment behind escalation questions |
| [Claude with Amazon Bedrock](https://academy.claude.com/courses/claude-with-amazon-bedrock) / [Claude on Google Cloud](https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai) | Same API syllabus on cloud platforms; optional for CCAR-F |

> **1. Multi-tool agent with escalation logic**: 3-4 MCP tools (two deliberately similar), a stop_reason-driven loop, structured errors (errorCategory, isRetryable), a hook that blocks over-threshold operations, and multi-concern test messages.
>
> **2. Claude Code team workflow**: project CLAUDE.md, .claude/rules with path globs, a project Skill with context: fork and allowed-tools, .mcp.json with env var expansion plus a personal server in ~/.claude.json, and plan mode vs direct execution trials.
>
> **3. Structured extraction pipeline**: schema with required/optional/nullable fields and enum + "other", validation-retry loop, few-shot examples for varied formats, a 100-document batch with custom_id failure handling, and confidence-based human review.
>
> **4. Multi-agent research pipeline**: coordinator with "Task" in allowedTools, parallel Task calls, structured claim/evidence/source/date outputs, simulated subagent timeout with structured error context, and conflicting-source handling.

## Zero-to-exam plan (6 weeks, ~8-10 hours/week)

- [ ] **Week 1:** Exercise 1 (agent loop + tools + structured errors).
- [ ] **Week 2:** Finish Exercise 1 (hooks, escalation, handoff summary). Start Exercise 4.
- [ ] **Week 3:** Exercise 2 in a real repo, plus a CI job using -p and --json-schema.
- [ ] **Week 4:** Add MCP resources and improved descriptions to Exercises 1 and 2.
- [ ] **Week 5:** Exercise 3 (extraction + batch + human review routing). Finish Exercise 4.
- [ ] **Week 6:** Explain each scenario's likely traps from memory.

## Practice questions (written for this guide; scenario style)

**Q1.** `Scenario 1` Logs show the support agent occasionally issues refunds of \$2,000 although policy caps automatic refunds at \$500 and the system prompt states the cap. What is the most effective change?

- **A.** Restate the cap in capital letters in the system prompt.
- **B.** Add a tool-call interception hook that blocks process_refund above \$500 and routes the case to escalate_to_human with a structured summary.
- **C.** Add few-shot examples of refusing large refunds.
- **D.** Lower the temperature.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Business rules that must hold need deterministic enforcement; prompt wording and examples remain probabilistic.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Logs%20show%20the%20support%20agent%20occasionally%20issues%20refunds%20of%20%242%2C000%20although%20policy%20caps%20automatic%20refunds%20at%20%24500%20and%20the%20system%20prompt%20states%20the%20cap.%20What%20is%20the%20most%20effective%20change%3F%20Options%3A%20A%29%20Restate%20the%20cap%20in%20capital%20letters%20in%20the%20system%20prompt.%20B%29%20Add%20a%20tool-call%20interception%20hook%20that%20blocks%20process_refund%20above%20%24500%20and%20routes%20the%20case%20to%20escalate_to_human%20with%20a%20structured%20summary.%20C%29%20Add%20few-shot%20examples%20of%20refusing%20large%20refunds.%20D%29%20Lower%20the%20temperature.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q2.** `Scenario 1` A customer writes: "I want to speak to a person now." The issue is a simple address change the agent could do. What should the agent do?

- **A.** Do the address change first, then offer a human.
- **B.** Escalate to a human immediately, as requested, with a handoff summary.
- **C.** Ask the customer to rate their frustration first.
- **D.** Explain that the agent can handle it and continue.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Explicit requests for a human are honoured immediately. (Offering to resolve applies when the customer is frustrated but has not demanded a human.)

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20customer%20writes%3A%20%22I%20want%20to%20speak%20to%20a%20person%20now.%22%20The%20issue%20is%20a%20simple%20address%20change%20the%20agent%20could%20do.%20What%20should%20the%20agent%20do%3F%20Options%3A%20A%29%20Do%20the%20address%20change%20first%2C%20then%20offer%20a%20human.%20B%29%20Escalate%20to%20a%20human%20immediately%2C%20as%20requested%2C%20with%20a%20handoff%20summary.%20C%29%20Ask%20the%20customer%20to%20rate%20their%20frustration%20first.%20D%29%20Explain%20that%20the%20agent%20can%20handle%20it%20and%20continue.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q3.** `Scenario 3` The synthesis subagent produces reports that omit sources the web-search subagent found. The coordinator passes only "see previous results" in the synthesis prompt. What is the fix?

- **A.** Give the synthesis subagent web search tools.
- **B.** Pass the complete search and analysis findings, with claim-source mappings, directly in the synthesis subagent's prompt.
- **C.** Let subagents share memory automatically.
- **D.** Increase the synthesis subagent's max_tokens.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Subagents do not inherit context; it must be passed explicitly. Giving synthesis search tools violates role scoping.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20The%20synthesis%20subagent%20produces%20reports%20that%20omit%20sources%20the%20web-search%20subagent%20found.%20The%20coordinator%20passes%20only%20%22see%20previous%20results%22%20in%20the%20synthesis%20prompt.%20What%20is%20the%20fix%3F%20Options%3A%20A%29%20Give%20the%20synthesis%20subagent%20web%20search%20tools.%20B%29%20Pass%20the%20complete%20search%20and%20analysis%20findings%2C%20with%20claim-source%20mappings%2C%20directly%20in%20the%20synthesis%20subagent%27s%20prompt.%20C%29%20Let%20subagents%20share%20memory%20automatically.%20D%29%20Increase%20the%20synthesis%20subagent%27s%20max_tokens.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q4.** `Scenario 3` The document-analysis subagent times out on one source. What should it return to the coordinator?

- **A.** An empty result marked as success.
- **B.** A structured error with failure type, the attempted query, partial results and possible alternatives.
- **C.** Nothing; the coordinator will notice.
- **D.** Abort the whole research job.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Structured error context enables recovery; silent empty success and aborting everything are both anti-patterns.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20The%20document-analysis%20subagent%20times%20out%20on%20one%20source.%20What%20should%20it%20return%20to%20the%20coordinator%3F%20Options%3A%20A%29%20An%20empty%20result%20marked%20as%20success.%20B%29%20A%20structured%20error%20with%20failure%20type%2C%20the%20attempted%20query%2C%20partial%20results%20and%20possible%20alternatives.%20C%29%20Nothing%3B%20the%20coordinator%20will%20notice.%20D%29%20Abort%20the%20whole%20research%20job.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q5.** `Scenario 2` A new hire says Claude Code ignores the team's testing conventions that everyone else gets. The conventions were written in the tech lead's ~/.claude/CLAUDE.md. What is the fix?

- **A.** Ask the new hire to copy the file.
- **B.** Move the conventions into the project-level CLAUDE.md (or .claude/rules/) committed to the repo.
- **C.** Put them in a slash command.
- **D.** Use plan mode.

<details><summary><b>Show answer</b></summary>

**Answer: B.** User-level memory is personal and not shared through version control; team standards belong at project scope.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20new%20hire%20says%20Claude%20Code%20ignores%20the%20team%27s%20testing%20conventions%20that%20everyone%20else%20gets.%20The%20conventions%20were%20written%20in%20the%20tech%20lead%27s%20~%2F.claude%2FCLAUDE.md.%20What%20is%20the%20fix%3F%20Options%3A%20A%29%20Ask%20the%20new%20hire%20to%20copy%20the%20file.%20B%29%20Move%20the%20conventions%20into%20the%20project-level%20CLAUDE.md%20%28or%20.claude%2Frules%2F%29%20committed%20to%20the%20repo.%20C%29%20Put%20them%20in%20a%20slash%20command.%20D%29%20Use%20plan%20mode.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q6.** `Scenario 2` Test-writing conventions must apply to all \*.test.ts files spread across 40 directories, but not load when editing other files. Best mechanism?

- **A.** A CLAUDE.md in each of the 40 directories.
- **B.** A .claude/rules/ file with frontmatter paths: \["\*\*/\*.test.ts"\].
- **C.** A note in the root README.
- **D.** A Skill that developers must remember to call.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Path-scoped rules load only for matching files regardless of directory, saving context.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Test-writing%20conventions%20must%20apply%20to%20all%20.test.ts%20files%20spread%20across%2040%20directories%2C%20but%20not%20load%20when%20editing%20other%20files.%20Best%20mechanism%3F%20Options%3A%20A%29%20A%20CLAUDE.md%20in%20each%20of%20the%2040%20directories.%20B%29%20A%20.claude%2Frules%2F%20file%20with%20frontmatter%20paths%3A%20%5B%22%2F.test.ts%22%5D.%20C%29%20A%20note%20in%20the%20root%20README.%20D%29%20A%20Skill%20that%20developers%20must%20remember%20to%20call.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q7.** `Scenario 5` A CI job running Claude Code hangs indefinitely waiting for input. What is the most likely cause and fix?

- **A.** The model is overloaded; retry.
- **B.** It is running interactively; invoke Claude Code with -p (print/non-interactive) and structured output flags.
- **C.** The CLAUDE.md is too long.
- **D.** Plan mode is enabled.

<details><summary><b>Show answer</b></summary>

**Answer: B.** -p/--print runs Claude Code non-interactively for pipelines.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20CI%20job%20running%20Claude%20Code%20hangs%20indefinitely%20waiting%20for%20input.%20What%20is%20the%20most%20likely%20cause%20and%20fix%3F%20Options%3A%20A%29%20The%20model%20is%20overloaded%3B%20retry.%20B%29%20It%20is%20running%20interactively%3B%20invoke%20Claude%20Code%20with%20-p%20%28print%2Fnon-interactive%29%20and%20structured%20output%20flags.%20C%29%20The%20CLAUDE.md%20is%20too%20long.%20D%29%20Plan%20mode%20is%20enabled.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q8.** `Scenario 5` After each new commit, the review bot re-posts all previous comments, annoying developers. Best fix?

- **A.** Disable the bot.
- **B.** Include prior findings in the context and instruct it to report only new or still-unaddressed issues.
- **C.** Lower the number of files reviewed.
- **D.** Run the review only weekly.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Passing prior findings avoids duplicates while keeping coverage.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20After%20each%20new%20commit%2C%20the%20review%20bot%20re-posts%20all%20previous%20comments%2C%20annoying%20developers.%20Best%20fix%3F%20Options%3A%20A%29%20Disable%20the%20bot.%20B%29%20Include%20prior%20findings%20in%20the%20context%20and%20instruct%20it%20to%20report%20only%20new%20or%20still-unaddressed%20issues.%20C%29%20Lower%20the%20number%20of%20files%20reviewed.%20D%29%20Run%20the%20review%20only%20weekly.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q9.** `Scenario 6` Invoices sometimes lack a PO number, and the extractor invents plausible PO numbers to satisfy the schema. Best fix?

- **A.** Add "do not hallucinate" to the prompt.
- **B.** Make po_number optional/nullable in the tool schema so the model can return null when absent.
- **C.** Retry until a PO appears.
- **D.** Switch to batch processing.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Required fields push models to fabricate; nullable fields allow honest absence. Retries cannot recover missing information.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Invoices%20sometimes%20lack%20a%20PO%20number%2C%20and%20the%20extractor%20invents%20plausible%20PO%20numbers%20to%20satisfy%20the%20schema.%20Best%20fix%3F%20Options%3A%20A%29%20Add%20%22do%20not%20hallucinate%22%20to%20the%20prompt.%20B%29%20Make%20po_number%20optional%2Fnullable%20in%20the%20tool%20schema%20so%20the%20model%20can%20return%20null%20when%20absent.%20C%29%20Retry%20until%20a%20PO%20appears.%20D%29%20Switch%20to%20batch%20processing.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q10.** `Scenario 6` Extraction output always parses as valid JSON, but line items sometimes do not add up to the stated total. What helps most?

- **A.** Use tool_use with a strict schema.
- **B.** Add calculated_total alongside stated_total and a conflict_detected flag, validate, and retry with the specific error when they disagree.
- **C.** Use a bigger model.
- **D.** Use temperature 0.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Schemas eliminate syntax errors, not semantic errors. Self-check fields plus validation and targeted retries address semantics.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Extraction%20output%20always%20parses%20as%20valid%20JSON%2C%20but%20line%20items%20sometimes%20do%20not%20add%20up%20to%20the%20stated%20total.%20What%20helps%20most%3F%20Options%3A%20A%29%20Use%20tool_use%20with%20a%20strict%20schema.%20B%29%20Add%20calculated_total%20alongside%20stated_total%20and%20a%20conflict_detected%20flag%2C%20validate%2C%20and%20retry%20with%20the%20specific%20error%20when%20they%20disagree.%20C%29%20Use%20a%20bigger%20model.%20D%29%20Use%20temperature%200.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q11.** `Scenario 4` You need every file named \*.config.ts in a monorepo. Which built-in tool is the right first choice?

- **A.** Grep
- **B.** Glob
- **C.** Read
- **D.** Bash with cat

<details><summary><b>Show answer</b></summary>

**Answer: B.** Glob matches file paths by pattern; Grep searches file contents.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20You%20need%20every%20file%20named%20.config.ts%20in%20a%20monorepo.%20Which%20built-in%20tool%20is%20the%20right%20first%20choice%3F%20Options%3A%20A%29%20Grep%20B%29%20Glob%20C%29%20Read%20D%29%20Bash%20with%20cat%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q12.** `Domain 4` A nightly audit of 20,000 documents and a blocking pre-merge check both use the synchronous API. Cost is high. What is the best change?

- **A.** Move both to the Batch API.
- **B.** Move the nightly audit to the Message Batches API; keep the pre-merge check synchronous.
- **C.** Move the pre-merge check to batch.
- **D.** Reduce max_tokens on both.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Batch suits latency-tolerant work; blocking checks need predictable latency, which batch does not guarantee.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20nightly%20audit%20of%2020%2C000%20documents%20and%20a%20blocking%20pre-merge%20check%20both%20use%20the%20synchronous%20API.%20Cost%20is%20high.%20What%20is%20the%20best%20change%3F%20Options%3A%20A%29%20Move%20both%20to%20the%20Batch%20API.%20B%29%20Move%20the%20nightly%20audit%20to%20the%20Message%20Batches%20API%3B%20keep%20the%20pre-merge%20check%20synchronous.%20C%29%20Move%20the%20pre-merge%20check%20to%20batch.%20D%29%20Reduce%20max_tokens%20on%20both.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


## More practice questions (set 2)

20 extra questions written for this repo from the public exam objectives. Same style, new scenarios.

**Q13.** `Scenario 1 · Domain 1` The support agent sometimes processes a refund before confirming who the customer is. What is the most reliable fix?

- **A.** Add "always verify identity" to the system prompt in bold.
- **B.** A larger model.
- **C.** A prerequisite gate in code that blocks process_refund until get_customer has succeeded.
- **D.** More few-shot examples.

<details><summary><b>Show answer</b></summary>

**Answer: C.** When a step must always happen first, enforce it in code; prompts are probabilistic.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20The%20support%20agent%20sometimes%20processes%20a%20refund%20before%20confirming%20who%20the%20customer%20is.%20What%20is%20the%20most%20reliable%20fix%3F%20Options%3A%20A%29%20Add%20%22always%20verify%20identity%22%20to%20the%20system%20prompt%20in%20bold.%20B%29%20A%20larger%20model.%20C%29%20A%20prerequisite%20gate%20in%20code%20that%20blocks%20process_refund%20until%20get_customer%20has%20succeeded.%20D%29%20More%20few-shot%20examples.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q14.** `Scenario 1 · Domain 5` Two customers match the name given. What should the agent do?

- **A.** Refund both.
- **B.** Ask for another identifier, such as email or order number.
- **C.** Escalate immediately.
- **D.** Pick the most recent account.

<details><summary><b>Show answer</b></summary>

**Answer: B.** With several matches, ask for more information rather than guessing.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Two%20customers%20match%20the%20name%20given.%20What%20should%20the%20agent%20do%3F%20Options%3A%20A%29%20Refund%20both.%20B%29%20Ask%20for%20another%20identifier%2C%20such%20as%20email%20or%20order%20number.%20C%29%20Escalate%20immediately.%20D%29%20Pick%20the%20most%20recent%20account.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q15.** `Scenario 1 · Domain 5` The agent hands a case to a human with only "customer is upset". What should the handoff include?

- **A.** A sentiment score.
- **B.** A structured summary: customer ID, issue, root cause found, actions taken and the recommended next step.
- **C.** Nothing more.
- **D.** The full raw transcript only.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Escalations need a structured summary so the human does not start again.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20The%20agent%20hands%20a%20case%20to%20a%20human%20with%20only%20%22customer%20is%20upset%22.%20What%20should%20the%20handoff%20include%3F%20Options%3A%20A%29%20A%20sentiment%20score.%20B%29%20A%20structured%20summary%3A%20customer%20ID%2C%20issue%2C%20root%20cause%20found%2C%20actions%20taken%20and%20the%20recommended%20next%20step.%20C%29%20Nothing%20more.%20D%29%20The%20full%20raw%20transcript%20only.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q16.** `Scenario 1 · Domain 2` lookup_order returns "operation failed" for every problem. Why does this hurt the agent?

- **A.** It breaks caching.
- **B.** It uses too many tokens.
- **C.** It is too polite.
- **D.** The agent cannot tell a retryable timeout from a real "order not found".

<details><summary><b>Show answer</b></summary>

**Answer: D.** Structured errors (category, retryable flag, message) let the agent recover correctly.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20lookup_order%20returns%20%22operation%20failed%22%20for%20every%20problem.%20Why%20does%20this%20hurt%20the%20agent%3F%20Options%3A%20A%29%20It%20breaks%20caching.%20B%29%20It%20uses%20too%20many%20tokens.%20C%29%20It%20is%20too%20polite.%20D%29%20The%20agent%20cannot%20tell%20a%20retryable%20timeout%20from%20a%20real%20%22order%20not%20found%22.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q17.** `Scenario 2 · Domain 3` A new team member's Claude Code ignores the team's testing rules. The rules are in the lead's ~/.claude/CLAUDE.md. What is wrong?

- **A.** The model is outdated.
- **B.** Rules need a slash command.
- **C.** The file is too long.
- **D.** The rules are at user level, so they are not shared; move them to the project CLAUDE.md.

<details><summary><b>Show answer</b></summary>

**Answer: D.** User-level memory is personal; project-level files are shared through the repository.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20new%20team%20member%27s%20Claude%20Code%20ignores%20the%20team%27s%20testing%20rules.%20The%20rules%20are%20in%20the%20lead%27s%20~%2F.claude%2FCLAUDE.md.%20What%20is%20wrong%3F%20Options%3A%20A%29%20The%20model%20is%20outdated.%20B%29%20Rules%20need%20a%20slash%20command.%20C%29%20The%20file%20is%20too%20long.%20D%29%20The%20rules%20are%20at%20user%20level%2C%20so%20they%20are%20not%20shared%3B%20move%20them%20to%20the%20project%20CLAUDE.md.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q18.** `Scenario 2 · Domain 3` A migration will touch 40 files and there are two possible designs. How should the work start?

- **A.** Skip it.
- **B.** Ask for all edits in one message with no plan.
- **C.** Direct execution, file by file.
- **D.** Plan mode, to explore and agree the approach before editing.

<details><summary><b>Show answer</b></summary>

**Answer: D.** Large, multi-file or multi-option changes call for plan mode first.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20migration%20will%20touch%2040%20files%20and%20there%20are%20two%20possible%20designs.%20How%20should%20the%20work%20start%3F%20Options%3A%20A%29%20Skip%20it.%20B%29%20Ask%20for%20all%20edits%20in%20one%20message%20with%20no%20plan.%20C%29%20Direct%20execution%2C%20file%20by%20file.%20D%29%20Plan%20mode%2C%20to%20explore%20and%20agree%20the%20approach%20before%20editing.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q19.** `Scenario 2 · Domain 3` A Skill produces long exploration output that clutters the main conversation. Which frontmatter setting helps?

- **A.** argument-hint
- **B.** paths
- **C.** context: fork
- **D.** allowed-tools

<details><summary><b>Show answer</b></summary>

**Answer: C.** context: fork runs the Skill in isolation and keeps the main context clean.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20Skill%20produces%20long%20exploration%20output%20that%20clutters%20the%20main%20conversation.%20Which%20frontmatter%20setting%20helps%3F%20Options%3A%20A%29%20argument-hint%20B%29%20paths%20C%29%20context%3A%20fork%20D%29%20allowed-tools%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q20.** `Scenario 2 · Domain 3` Claude keeps misunderstanding a formatting rule described in prose. What usually works best?

- **A.** Give two or three concrete input and output examples.
- **B.** Remove the rule.
- **C.** Repeat the rule louder.
- **D.** Use a different IDE.

<details><summary><b>Show answer</b></summary>

**Answer: A.** Concrete examples fix cases where prose is misread.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Claude%20keeps%20misunderstanding%20a%20formatting%20rule%20described%20in%20prose.%20What%20usually%20works%20best%3F%20Options%3A%20A%29%20Give%20two%20or%20three%20concrete%20input%20and%20output%20examples.%20B%29%20Remove%20the%20rule.%20C%29%20Repeat%20the%20rule%20louder.%20D%29%20Use%20a%20different%20IDE.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q21.** `Scenario 3 · Domain 1` The synthesis subagent's report has no sources because it never received them. What is the root cause?

- **A.** Subagents do not inherit context; the coordinator must pass findings and sources explicitly.
- **B.** The model forgot.
- **C.** Subagents share the coordinator's history automatically.
- **D.** The Task tool is slow.

<details><summary><b>Show answer</b></summary>

**Answer: A.** Everything a subagent needs must be in its prompt, including source metadata.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20The%20synthesis%20subagent%27s%20report%20has%20no%20sources%20because%20it%20never%20received%20them.%20What%20is%20the%20root%20cause%3F%20Options%3A%20A%29%20Subagents%20do%20not%20inherit%20context%3B%20the%20coordinator%20must%20pass%20findings%20and%20sources%20explicitly.%20B%29%20The%20model%20forgot.%20C%29%20Subagents%20share%20the%20coordinator%27s%20history%20automatically.%20D%29%20The%20Task%20tool%20is%20slow.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q22.** `Scenario 3 · Domain 1` The coordinator cannot spawn subagents at all. What is the likely configuration error?

- **A.** Temperature is too low.
- **B.** "Task" is missing from the coordinator's allowedTools.
- **C.** Batching is off.
- **D.** The subagent has too many tools.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Subagents are spawned with the Task tool, which must be allowed for the coordinator.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20The%20coordinator%20cannot%20spawn%20subagents%20at%20all.%20What%20is%20the%20likely%20configuration%20error%3F%20Options%3A%20A%29%20Temperature%20is%20too%20low.%20B%29%20%22Task%22%20is%20missing%20from%20the%20coordinator%27s%20allowedTools.%20C%29%20Batching%20is%20off.%20D%29%20The%20subagent%20has%20too%20many%20tools.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q23.** `Scenario 3 · Domain 5` A search subagent times out and returns an empty list marked as success. What is the problem?

- **A.** Timeouts should stop the whole workflow.
- **B.** The list should be longer.
- **C.** The coordinator cannot tell a failure from a real empty result; return the failure type and partial results.
- **D.** Nothing; empty is fine.

<details><summary><b>Show answer</b></summary>

**Answer: C.** Do not hide failures as empty success, and do not kill the whole run for one failure.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20search%20subagent%20times%20out%20and%20returns%20an%20empty%20list%20marked%20as%20success.%20What%20is%20the%20problem%3F%20Options%3A%20A%29%20Timeouts%20should%20stop%20the%20whole%20workflow.%20B%29%20The%20list%20should%20be%20longer.%20C%29%20The%20coordinator%20cannot%20tell%20a%20failure%20from%20a%20real%20empty%20result%3B%20return%20the%20failure%20type%20and%20partial%20results.%20D%29%20Nothing%3B%20empty%20is%20fine.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q24.** `Scenario 3 · Domain 5` Two credible sources give different market sizes. What should the report do?

- **A.** Show both values with their sources and dates.
- **B.** Average them without saying so.
- **C.** Pick the larger number.
- **D.** Drop the topic.

<details><summary><b>Show answer</b></summary>

**Answer: A.** Keep conflicting values with attribution, and note dates so time differences are not read as contradictions.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Two%20credible%20sources%20give%20different%20market%20sizes.%20What%20should%20the%20report%20do%3F%20Options%3A%20A%29%20Show%20both%20values%20with%20their%20sources%20and%20dates.%20B%29%20Average%20them%20without%20saying%20so.%20C%29%20Pick%20the%20larger%20number.%20D%29%20Drop%20the%20topic.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q25.** `Scenario 4 · Domain 2` You need to find every file that calls a function named chargeCard. Which built-in tool fits?

- **A.** Write
- **B.** Edit
- **C.** Glob
- **D.** Grep

<details><summary><b>Show answer</b></summary>

**Answer: D.** Grep searches file contents; Glob finds files by name pattern.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20You%20need%20to%20find%20every%20file%20that%20calls%20a%20function%20named%20chargeCard.%20Which%20built-in%20tool%20fits%3F%20Options%3A%20A%29%20Write%20B%29%20Edit%20C%29%20Glob%20D%29%20Grep%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q26.** `Scenario 4 · Domain 2` A team wants to share an MCP server setup for a repository without committing the access token. What is the right setup?

- **A.** Put the token in .mcp.json.
- **B.** Email the token.
- **C.** Each person configures it in ~/.claude.json only.
- **D.** Put the server in the project .mcp.json and reference the token with environment-variable expansion.

<details><summary><b>Show answer</b></summary>

**Answer: D.** Project-scope .mcp.json is shared; secrets come from environment variables.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20team%20wants%20to%20share%20an%20MCP%20server%20setup%20for%20a%20repository%20without%20committing%20the%20access%20token.%20What%20is%20the%20right%20setup%3F%20Options%3A%20A%29%20Put%20the%20token%20in%20.mcp.json.%20B%29%20Email%20the%20token.%20C%29%20Each%20person%20configures%20it%20in%20~%2F.claude.json%20only.%20D%29%20Put%20the%20server%20in%20the%20project%20.mcp.json%20and%20reference%20the%20token%20with%20environment-variable%20expansion.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q27.** `Scenario 4 · Domain 5` After a long exploration session, answers become vague and generic. What helps?

- **A.** Delete the repository.
- **B.** Keep going in the same session.
- **C.** Save findings to a scratchpad file, use /compact or a fresh session with a summary, and use subagents for focused questions.
- **D.** Ask the same question again.

<details><summary><b>Show answer</b></summary>

**Answer: C.** Long sessions degrade; persist findings and manage context.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20After%20a%20long%20exploration%20session%2C%20answers%20become%20vague%20and%20generic.%20What%20helps%3F%20Options%3A%20A%29%20Delete%20the%20repository.%20B%29%20Keep%20going%20in%20the%20same%20session.%20C%29%20Save%20findings%20to%20a%20scratchpad%20file%2C%20use%20%2Fcompact%20or%20a%20fresh%20session%20with%20a%20summary%2C%20and%20use%20subagents%20for%20focused%20questions.%20D%29%20Ask%20the%20same%20question%20again.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q28.** `Scenario 5 · Domain 3` A CI job needs findings it can post as inline pull-request comments. Which flags fit?

- **A.** --resume
- **B.** -p with --output-format json and a JSON schema.
- **C.** Interactive mode with copy and paste.
- **D.** Plan mode.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Headless mode with structured JSON output is machine-readable.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20CI%20job%20needs%20findings%20it%20can%20post%20as%20inline%20pull-request%20comments.%20Which%20flags%20fit%3F%20Options%3A%20A%29%20--resume%20B%29%20-p%20with%20--output-format%20json%20and%20a%20JSON%20schema.%20C%29%20Interactive%20mode%20with%20copy%20and%20paste.%20D%29%20Plan%20mode.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q29.** `Scenario 5 · Domain 4` The reviewer flags too many harmless issues and developers stop reading it. What is the best fix?

- **A.** Lower max_tokens.
- **B.** Give explicit criteria for what to flag, with examples, and switch off the noisy category while you fix it.
- **C.** Tell it to "be more careful".
- **D.** Remove the reviewer.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Specific criteria beat vague instructions; high false-positive categories destroy trust.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20The%20reviewer%20flags%20too%20many%20harmless%20issues%20and%20developers%20stop%20reading%20it.%20What%20is%20the%20best%20fix%3F%20Options%3A%20A%29%20Lower%20max_tokens.%20B%29%20Give%20explicit%20criteria%20for%20what%20to%20flag%2C%20with%20examples%2C%20and%20switch%20off%20the%20noisy%20category%20while%20you%20fix%20it.%20C%29%20Tell%20it%20to%20%22be%20more%20careful%22.%20D%29%20Remove%20the%20reviewer.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q30.** `Scenario 5 · Domain 4` Who should review code that a Claude session just wrote?

- **A.** An independent instance with fresh context.
- **B.** The same session.
- **C.** The same session at higher temperature.
- **D.** Nobody.

<details><summary><b>Show answer</b></summary>

**Answer: A.** Self-review in the same session is weak because it keeps its own reasoning.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Who%20should%20review%20code%20that%20a%20Claude%20session%20just%20wrote%3F%20Options%3A%20A%29%20An%20independent%20instance%20with%20fresh%20context.%20B%29%20The%20same%20session.%20C%29%20The%20same%20session%20at%20higher%20temperature.%20D%29%20Nobody.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q31.** `Scenario 6 · Domain 4` Some invoices have no purchase order number, and the extractor invents one. What schema change helps?

- **A.** Make the field nullable so "not present" is a valid answer.
- **B.** Make the field required.
- **C.** Remove all fields.
- **D.** Add a longer description only.

<details><summary><b>Show answer</b></summary>

**Answer: A.** Optional or nullable fields prevent fabrication when the source lacks the value.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Some%20invoices%20have%20no%20purchase%20order%20number%2C%20and%20the%20extractor%20invents%20one.%20What%20schema%20change%20helps%3F%20Options%3A%20A%29%20Make%20the%20field%20nullable%20so%20%22not%20present%22%20is%20a%20valid%20answer.%20B%29%20Make%20the%20field%20required.%20C%29%20Remove%20all%20fields.%20D%29%20Add%20a%20longer%20description%20only.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q32.** `Scenario 6 · Domain 5` Overall extraction accuracy is 97%, but one document type fails often. How do you find and manage this?

- **A.** Trust the 97%.
- **B.** Retrain the model yourself.
- **C.** Sample by document type and field, calibrate confidence, and route low-confidence cases to people.
- **D.** Stop measuring.

<details><summary><b>Show answer</b></summary>

**Answer: C.** Overall accuracy hides weak segments; stratified sampling and field-level confidence reveal them.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Overall%20extraction%20accuracy%20is%2097%25%2C%20but%20one%20document%20type%20fails%20often.%20How%20do%20you%20find%20and%20manage%20this%3F%20Options%3A%20A%29%20Trust%20the%2097%25.%20B%29%20Retrain%20the%20model%20yourself.%20C%29%20Sample%20by%20document%20type%20and%20field%2C%20calibrate%20confidence%2C%20and%20route%20low-confidence%20cases%20to%20people.%20D%29%20Stop%20measuring.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

## Exam-day tactics

- When two answers both "work", pick the proportionate first step that fixes the root cause (e.g. better tool descriptions before building a routing classifier).

- Deterministic over probabilistic whenever money, identity, safety or compliance is involved.

- Self-reported confidence and sentiment are unreliable escalation signals in this exam's world view.

- Know file locations cold: .claude/commands, .claude/skills/\<name\>/SKILL.md, .claude/rules, .mcp.json, ~/.claude.json, ~/.claude/CLAUDE.md.

- Know tool_choice values and what each guarantees, and Batch API limits (24 h, no multi-turn tool use, custom_id).

After passing: Credly badge "Claude Certified Architect - Foundations". People who passed or attempted before the 30 June 2026 migration had badges re-issued on Credly; failed pre-migration attempts were cleared with no waiting period. Next: Architect - Professional.

[![Quiz me on this domain](https://img.shields.io/badge/Quiz_me_on_this_domain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20preparing%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Quiz%20me%20on%20the%20domain%20%22Agentic%20Architecture%20%26%20Orchestration%20%2827%25%29%0A%0A%7C%20%2A%2ATask%20statement%2A%2A%20%7C%20%2A%2AWhat%20you%20must%20know%20and%20be%20able%20to%20do%2A%2A%20%7C%0A%7C---%7C---%7C%0A%7C%201.1%20Agentic%20loops%20%7C%20Loop%20%3D%20send%20request%2C%20inspect%20stop_reason%2C%20run%20the%20requested%20tool%2C%20append%20the%20tool_result%2C%20repeat.%20Continue%20on%20%22tool_use%22%2C%20stop%20on%20%22end_turn%22.%20Anti-patterns%3A%20parsing%20the%20model%27s%20prose%20to%20decide%20when%20to%20stop%2C%20arbitrary%20iteration%20caps%20as%20the%20main%20stop%20rule%2C%20treating%20any%20assistant%20text%20as%20%22done%22.%20%7C%0A%7C%201.2%20Coordinator-subagent%20orchestration%20%7C%20Hub-and-spoke%3A%20the%20coordinator%20routes%20all%20communication%2C%20handles%20errors%20and%20aggregates.%20Subagents%20do%20not%20inherit%20the%20coordinator%27s%20history.%20Coordinator%20picks%20which%20subagents%20to%20call%20per%20query%2C%20splits%20scope%20to%20avoid%20duplication%2C%20and%20loops%20%28find%20gaps%2C%20re-delegate%2C%20re-synthesise%29.%20Watch%20for%20decompositions%20too%20narrow%20to%20cover%20a%20broad%20topic.%20%7C%0A%7C%201.3%20Subagent%20invocation%20and%20context%20passing%20%7C%20Subagents%20are%20spawned%20with%20the%20Task%20tool%3B%20the%20coordinator%27s%20allowedTools%20must%20include%20%22Task%22.%20Pass%20everything%20the%20subagent%20needs%20explicitly%20in%20its%20prompt%20%28prior%20findings%2C%20sources%29.%20Use%20structured%20formats%20that%20keep%20content%20and%20metadata%20%28URL%2C%20doc%2C%20page%29%20separate.%20Parallelise%20by%20emitting%20several%20Task%20calls%20in%20one%20response.%20AgentDefinition%20holds%20description%2C%20system%20prompt%20and%20tool%20restrictions.%20fork-based%20sessions%20explore%20alternatives%20from%20a%20shared%20baseline.%20Give%20subagents%20goals%20and%20quality%20criteria%2C%20not%20step-by-step%20scripts.%20%7C%0A%7C%201.4%20Enforcement%20and%20handoffs%20%7C%20Programmatic%20enforcement%20%28hooks%2C%20prerequisite%20gates%29%20beats%20prompt%20instructions%20when%20compliance%20must%20be%20guaranteed%20%28e.g.%20identity%20check%20before%20a%20refund%29.%20Split%20multi-issue%20requests%2C%20investigate%20in%20parallel%2C%20then%20answer%20once.%20Escalation%20handoffs%20need%20a%20structured%20summary%20%28customer%20ID%2C%20root%20cause%2C%20amount%2C%20recommended%20action%29%20because%20the%20human%20may%20not%20see%20the%20transcript.%20%7C%0A%7C%201.5%20Agent%20SDK%20hooks%20%7C%20PostToolUse%20hooks%20normalise%20messy%20tool%20output%20%28timestamps%2C%20status%20codes%29%20before%20the%20model%20sees%20it.%20Pre-call%20interception%20blocks%20policy%20violations%20%28e.g.%20refunds%20above%20a%20limit%29%20and%20redirects%20to%20escalation.%20Hooks%20%3D%20deterministic%3B%20prompts%20%3D%20probabilistic.%20%7C%0A%7C%201.6%20Task%20decomposition%20%7C%20Fixed%20prompt%20chains%20for%20predictable%20multi-aspect%20work%20%28per-file%20review%20then%20cross-file%20pass%29%3B%20dynamic%2C%20adaptive%20decomposition%20for%20open-ended%20investigation%20%28map%20the%20system%2C%20find%20high-impact%20areas%2C%20plan%2C%20adapt%29.%20%7C%0A%7C%201.7%20Sessions%3A%20resume%20and%20fork%20%7C%20Named%20resumption%20with%20--resume%20%5C%3Cname%5C%3E%3B%20fork_session%20for%20parallel%20branches.%20When%20files%20changed%2C%20tell%20the%20resumed%20session%20what%20changed.%20If%20old%20tool%20results%20are%20stale%2C%20start%20fresh%20with%20a%20structured%20summary%20instead%20of%20resuming.%20%7C%0A%0A%23%23%23%20Domain%202.%20Tool%20Design%20%26%20MCP%20Integration%20%2818%25%29%0A%0A%7C%20%2A%2ATask%20statement%2A%2A%20%7C%20%2A%2AWhat%20you%20must%20know%20and%20be%20able%20to%20do%2A%2A%20%7C%0A%7C---%7C---%7C%0A%7C%202.1%20Tool%20interfaces%20%7C%20Descriptions%20are%20the%20main%20signal%20for%20tool%20selection.%20Include%20inputs%2C%20example%20queries%2C%20edge%20cases%20and%20when%20NOT%20to%20use%20the%20tool.%20Overlapping%20names%2Fdescriptions%20cause%20misrouting%3A%20rename%20and%20split%20generic%20tools%20into%20purpose-specific%20ones.%20Check%20system%20prompts%20for%20keywords%20that%20bias%20tool%20choice.%20%7C%0A%7C%202.2%20Structured%20MCP%20errors%20%7C%20Use%20the%20MCP%20isError%20flag.%20Return%20errorCategory%20%28transient%20%2F%20validation%20%2F%20business%20%2F%20permission%29%2C%20an%20isRetryable%20flag%20and%20a%20readable%20message.%20Generic%20%22operation%20failed%22%20prevents%20good%20recovery.%20Distinguish%20an%20access%20failure%20from%20a%20valid%20empty%20result.%20Recover%20locally%20from%20transient%20errors%3B%20propagate%20only%20what%20you%20cannot%20fix%2C%20with%20partial%20results.%20%7C%0A%7C%202.3%20Tool%20distribution%20and%20tool_choice%20%7C%20Too%20many%20tools%20%28e.g.%2018%20vs%204-5%29%20hurts%20selection.%20Give%20each%20subagent%20only%20role-relevant%20tools%2C%20plus%20narrowly%20scoped%20cross-role%20tools%20for%20frequent%20needs.%20tool_choice%3A%20%22auto%22%20%28may%20answer%20in%20text%29%2C%20%22any%22%20%28must%20call%20some%20tool%29%2C%20forced%20%7B%22type%22%3A%22tool%22%2C%22name%22%3A...%7D%20%28must%20call%20that%20tool%2C%20e.g.%20run%20extract_metadata%20first%29.%20%7C%0A%7C%202.4%20MCP%20servers%20in%20Claude%20Code%20and%20agents%20%7C%20Project%20scope%3A%20.mcp.json%20in%20the%20repo%20%28shared%29.%20User%20scope%3A%20~%2F.claude.json%20%28personal%2Fexperimental%29.%20Use%20environment-variable%20expansion%20%28e.g.%20%5C%24%7BGITHUB_TOKEN%7D%29%20instead%20of%20committing%20secrets.%20All%20configured%20servers%27%20tools%20are%20available%20at%20once.%20MCP%20resources%20expose%20catalogs%20%28schemas%2C%20docs%29%20to%20cut%20exploratory%20calls.%20Prefer%20community%20servers%20for%20standard%20systems%20%28e.g.%20Jira%29%3B%20build%20custom%20ones%20for%20team-specific%20workflows.%20Improve%20MCP%20tool%20descriptions%20so%20the%20agent%20does%20not%20default%20to%20Grep.%20%7C%0A%7C%202.5%20Built-in%20tools%20%7C%20Grep%20%3D%20search%20file%20contents%3B%20Glob%20%3D%20find%20files%20by%20name%20pattern%3B%20Read%2FWrite%20%3D%20whole%20files%3B%20Edit%20%3D%20targeted%20change%20anchored%20on%20unique%20text%20%28fallback%20to%20Read%20%2B%20Write%20when%20the%20anchor%20is%20not%20unique%29.%20Build%20understanding%20incrementally%3A%20Grep%20for%20entry%20points%2C%20then%20Read%20along%20imports.%20%7C%0A%0A%23%23%23%20Domain%203.%20Claude%20Code%20Configuration%20%26%20Workflows%20%2820%25%29%0A%0A%7C%20%2A%2ATask%20statement%2A%2A%20%7C%20%2A%2AWhat%20you%20must%20know%20and%20be%20able%20to%20do%2A%2A%20%7C%0A%7C---%7C---%7C%0A%7C%203.1%20CLAUDE.md%20hierarchy%20%7C%20User%20%28~%2F.claude%2FCLAUDE.md%2C%20personal%2C%20not%20shared%29%2C%20project%20%28.claude%2FCLAUDE.md%20or%20root%20CLAUDE.md%2C%20shared%20via%20git%29%2C%20directory-level%20files.%20%40import%20to%20pull%20in%20topic%20files%3B%20.claude%2Frules%2F%20for%20topic%20rule%20files.%20%2Fmemory%20shows%20which%20memory%20files%20are%20loaded.%20Classic%20bug%3A%20team%20rule%20placed%20at%20user%20level%20so%20new%20teammates%20never%20get%20it.%20%7C%0A%7C%203.2%20Slash%20commands%20and%20Skills%20%7C%20Project%20commands%20in%20.claude%2Fcommands%2F%20%28shared%29%3B%20personal%20in%20~%2F.claude%2Fcommands%2F.%20Skills%20live%20in%20.claude%2Fskills%2F%5C%3Cname%5C%3E%2FSKILL.md%20with%20frontmatter%3A%20context%3A%20fork%20%28run%20isolated%2C%20keep%20main%20context%20clean%29%2C%20allowed-tools%20%28restrict%20tools%29%2C%20argument-hint%20%28prompt%20for%20parameters%29.%20Skills%20%3D%20on-demand%20workflows%3B%20CLAUDE.md%20%3D%20always-loaded%20standards.%20Personal%20variants%20go%20in%20~%2F.claude%2Fskills%2F%20under%20a%20different%20name.%20%7C%0A%7C%203.3%20Path-specific%20rules%20%7C%20.claude%2Frules%2F%20files%20with%20YAML%20frontmatter%20paths%3A%20%5C%5B%22glob%2F%5C%2A%5C%2A%2F%5C%2A%22%5C%5D%20load%20only%20when%20editing%20matching%20files%20%28e.g.%20%5C%2A%5C%2A%2F%5C%2A.test.tsx%29.%20Better%20than%20directory%20CLAUDE.md%20for%20conventions%20spread%20across%20the%20codebase.%20%7C%0A%7C%203.4%20Plan%20mode%20vs%20direct%20execution%20%7C%20Plan%20mode%20for%20large%2C%20multi-file%2C%20architectural%20or%20multi-option%20changes%20%28e.g.%20migrations%20touching%20dozens%20of%20files%29%3B%20direct%20execution%20for%20clear%2C%20scoped%20fixes.%20The%20Explore%20subagent%20isolates%20verbose%20discovery.%20Often%3A%20plan%20first%2C%20then%20execute.%20%7C%0A%7C%203.5%20Iterative%20refinement%20%7C%20Give%202-3%20concrete%20input%2Foutput%20examples%20when%20prose%20is%20misread%3B%20test-driven%20iteration%20%28write%20tests%2C%20share%20failures%29%3B%20the%20interview%20pattern%20%28let%20Claude%20ask%20clarifying%20questions%20first%29%3B%20bundle%20interacting%20issues%20in%20one%20message%2C%20fix%20independent%20ones%20sequentially.%20%7C%0A%7C%203.6%20Claude%20Code%20in%20CI%2FCD%20%7C%20Use%20-p%20%2F%20--print%20for%20non-interactive%20runs%20%28avoids%20hangs%29.%20--output-format%20json%20with%20--json-schema%20for%20machine-parseable%20findings%20%28e.g.%20inline%20PR%20comments%29.%20Put%20testing%20standards%20and%20fixtures%20in%20CLAUDE.md.%20Review%20with%20an%20independent%20session%2C%20not%20the%20one%20that%20wrote%20the%20code.%20On%20re-runs%2C%20pass%20prior%20findings%20and%20report%20only%20new%20or%20unresolved%20issues%3B%20pass%20existing%20tests%20to%20avoid%20duplicates.%20%7C%0A%0A%23%23%23%20Domain%204.%20Prompt%20Engineering%20%26%20Structured%20Output%20%2820%25%29%0A%0A%7C%20%2A%2ATask%20statement%2A%2A%20%7C%20%2A%2AWhat%20you%20must%20know%20and%20be%20able%20to%20do%2A%2A%20%7C%0A%7C---%7C---%7C%0A%7C%204.1%20Explicit%20criteria%20%7C%20Specific%20categorical%20criteria%20%28%22flag%20only%20when%20the%20comment%20contradicts%20the%20code%22%29%20beat%20vague%20ones%20%28%22be%20conservative%22%2C%20%22only%20high%20confidence%22%29.%20High%20false-positive%20categories%20destroy%20trust%3A%20temporarily%20disable%20them%20while%20you%20fix%20the%20prompt.%20Define%20severity%20levels%20with%20code%20examples.%20%7C%0A%7C%204.2%20Few-shot%20prompting%20%7C%20The%20most%20effective%20fix%20for%20inconsistent%20format%20or%20judgment%3A%202-4%20targeted%20examples%2C%20especially%20for%20ambiguous%20cases%2C%20showing%20why%20one%20choice%20beats%20alternatives.%20Helps%20generalisation%20and%20reduces%20hallucination%20in%20extraction%20from%20varied%20documents.%20%7C%0A%7C%204.3%20Structured%20output%20via%20tool_use%20%7C%20Tool%20use%20with%20a%20JSON%20schema%20guarantees%20syntactically%20valid%20output%20but%20not%20semantic%20correctness%20%28totals%20that%20do%20not%20add%20up%29.%20tool_choice%20%22any%22%20when%20several%20schemas%20exist%3B%20forced%20tool%20when%20one%20must%20run%20first.%20Make%20fields%20optional%2Fnullable%20when%20the%20source%20may%20lack%20them%20%28prevents%20fabrication%29.%20Use%20enums%20with%20%22unclear%22%20and%20%22other%22%20%2B%20detail%20string.%20%7C%0A%7C%204.4%20Validation%20and%20retry%20loops%20%7C%20Retry%20with%20the%20specific%20validation%20error%20appended%20%28plus%20the%20document%20and%20failed%20extraction%29.%20Retries%20do%20not%20help%20when%20the%20information%20is%20not%20in%20the%20source.%20Add%20fields%20like%20detected_pattern%20for%20feedback%20analysis%2C%20calculated_total%20vs%20stated_total%20and%20conflict_detected%20for%20self-checks.%20%7C%0A%7C%204.5%20Batch%20processing%20%7C%20Message%20Batches%20API%3A%20~50%25%20cheaper%2C%20up%20to%2024-hour%20window%2C%20no%20latency%20guarantee%2C%20no%20multi-turn%20tool%20calling%20inside%20a%20request%2C%20custom_id%20to%20match%20requests%20and%20responses.%20Use%20for%20overnight%2Fweekly%20jobs%2C%20not%20blocking%20pre-merge%20checks.%20Resubmit%20only%20failures%20%28by%20custom_id%29%2C%20chunk%20oversized%20docs%2C%20refine%20prompts%20on%20a%20sample%20before%20the%20big%20run%2C%20compute%20submission%20cadence%20from%20the%20SLA.%20%7C%0A%7C%204.6%20Multi-instance%20and%20multi-pass%20review%20%7C%20Self-review%20in%20the%20same%20session%20is%20weak%20%28it%20keeps%20its%20own%20reasoning%29.%20Use%20an%20independent%20instance%20to%20review.%20Split%20big%20reviews%20into%20per-file%20passes%20plus%20a%20cross-file%20integration%20pass.%20Have%20findings%20carry%20confidence%20to%20route%20human%20review.%20%7C%0A%0A%23%23%23%20Domain%205.%20Context%20Management%20%26%20Reliability%20%2815%25%29%0A%0A%7C%20%2A%2ATask%20statement%2A%2A%20%7C%20%2A%2AWhat%20you%20must%20know%20and%20be%20able%20to%20do%2A%2A%20%7C%0A%7C---%7C---%7C%0A%7C%205.1%20Preserving%20critical%20information%20%7C%20Progressive%20summarisation%20loses%20numbers%2C%20dates%20and%20promises%3B%20%22lost%20in%20the%20middle%22%20effect%3B%20verbose%20tool%20results%20eat%20context.%20Extract%20key%20facts%20into%20a%20persistent%20%22case%20facts%22%20block%2C%20trim%20tool%20output%20to%20relevant%20fields%2C%20put%20key%20summaries%20at%20the%20start%20with%20clear%20headers%2C%20have%20subagents%20return%20structured%20data%20with%20metadata.%20%7C%0A%7C%205.2%20Escalation%20and%20ambiguity%20%7C%20Escalate%20on%20explicit%20requests%20for%20a%20human%20%28immediately%29%2C%20policy%20gaps%20or%20exceptions%2C%20or%20lack%20of%20progress%3B%20not%20on%20sentiment%20or%20self-reported%20confidence.%20Offer%20to%20resolve%20simple%20issues%20while%20acknowledging%20frustration.%20With%20multiple%20matching%20records%2C%20ask%20for%20another%20identifier%20rather%20than%20guessing.%20%7C%0A%7C%205.3%20Error%20propagation%20in%20multi-agent%20systems%20%7C%20Return%20failure%20type%2C%20attempted%20query%2C%20partial%20results%20and%20alternatives.%20Distinguish%20timeouts%20from%20genuine%20empty%20results.%20Do%20not%20silently%20return%20empty%20success%2C%20and%20do%20not%20kill%20the%20whole%20workflow%20for%20one%20failure.%20Annotate%20coverage%20gaps%20in%20the%20final%20synthesis.%20%7C%0A%7C%205.4%20Large%20codebase%20exploration%20%7C%20Long%20sessions%20degrade%20%28vague%20%22typical%20pattern%22%20answers%29.%20Use%20scratchpad%20files%20for%20findings%2C%20subagents%20for%20focused%20questions%2C%20summaries%20between%20phases%2C%20manifests%20for%20crash%20recovery%2C%20and%20%2Fcompact.%20%7C%0A%7C%205.5%20Human%20review%20and%20confidence%20calibration%20%7C%20Overall%20accuracy%20%28e.g.%2097%25%29%20can%20hide%20weak%20document%20types%20or%20fields.%20Use%20stratified%20random%20sampling%20of%20high-confidence%20outputs%2C%20field-level%20confidence%20calibrated%20on%20labelled%20sets%2C%20and%20route%20low-confidence%20or%20contradictory%20cases%20to%20humans.%20%7C%0A%7C%205.6%20Provenance%20and%20uncertainty%20%7C%20Keep%20claim-to-source%20mappings%20through%20every%20summarisation%20step.%20When%20credible%20sources%20conflict%2C%20keep%20both%20values%20with%20attribution.%20Capture%20publication%20dates%20so%20time%20differences%20are%20not%20read%20as%20contradictions.%20Separate%20well-established%20from%20contested%20findings%3B%20render%20data%20types%20appropriately%20%28tables%20for%20financials%2C%20prose%20for%20news%29.%20%7C%0A%0A%23%23%20Technologies%20list%20and%20scope%20%28from%20the%20guide%20appendix%29%0A%0A%2A%2AIn%20scope%20%28tested%29%3A%2A%2A%20Agent%20SDK%20%28agent%20definitions%2C%20loops%2C%20stop_reason%2C%20hooks%2C%20Task-tool%20subagents%2C%20allowedTools%29%3B%20MCP%20%28servers%2C%20tools%2C%20resources%2C%20isError%2C%20descriptions%2C%20.mcp.json%2C%20env%20var%20expansion%29%3B%20Claude%20Code%20%28CLAUDE.md%20hierarchy%2C%20.claude%2Frules%20with%20paths%2C%20commands%2C%20skills%20frontmatter%2C%20plan%20mode%2C%20%2Fmemory%2C%20%2Fcompact%2C%20--resume%2C%20fork_session%2C%20Explore%20subagent%29%3B%20CLI%20flags%20-p%2C%20--output-format%20json%2C%20--json-schema%3B%20Claude%20API%20tool_use%2C%20tool_choice%2C%20stop%20reasons%2C%20max_tokens%2C%20system%20prompts%3B%20Message%20Batches%3B%20JSON%20Schema%3B%20Pydantic%20validation%3B%20built-in%20tools%3B%20few-shot%3B%20prompt%20chaining%3B%20context%20management%3B%20session%20management%3B%20confidence%20calibration.%0A%0A%2A%2AOut%20of%20scope%20%28will%20not%20appear%29%3A%2A%2A%20fine-tuning%3B%20API%20auth%2C%20billing%20and%20account%20management%3B%20deep%20language%2Fframework%20specifics%3B%20hosting%20MCP%20servers%20%28infra%2C%20networking%2C%20containers%29%3B%20Claude%20internals%20and%20training%3B%20Constitutional%20AI%2FRLHF%3B%20embeddings%20and%20vector%20DB%20internals%3B%20computer%20use%3B%20vision%3B%20streaming%2FSSE%20implementation%3B%20rate%20limits%2C%20quotas%20and%20pricing%20calculations%3B%20OAuth%20and%20key%20rotation%3B%20cloud-provider%20specifics%3B%20benchmarks%3B%20prompt%20caching%20implementation%20details%20beyond%20knowing%20it%20exists%3B%20tokenisation%20specifics.%0A%0A%3E%20%5B%21IMPORTANT%5D%0A%3E%20%2A%2AImportant%20nuance%2A%2A%0A%3E%0A%3E%20Some%20topics%20that%20are%20out%20of%20scope%20for%20CCAR-F%20%28streaming%2C%20caching%20details%2C%20cloud%20providers%2C%20rate%20limits%29%20ARE%20tested%20on%20Developer%20-%20Foundations%2FProfessional%20and%20Architect%20-%20Professional.%20Do%20not%20carry%20the%20CCAR-F%20out-of-scope%20list%20over%20to%20the%20other%20exams.%0A%0A%23%23%20Official%20prep%3A%20the%20seven%20recommended%20free%20courses%0A%0A%7C%20%2A%2ACourse%2A%2A%20%7C%20%2A%2AWhy%20it%20matters%20for%20CCAR-F%2A%2A%20%7C%0A%7C---%7C---%7C%0A%7C%20Building%20with%20the%20Claude%20API%20%7C%20Tool%20use%2C%20structured%20output%2C%20RAG%2C%20agents%2C%20MCP%2C%20prompt%20evaluation%3A%20the%20backbone%20of%20Domains%201%2C%202%20and%204%20%7C%0A%7C%20Claude%20Code%20in%20Action%20%7C%20Long%20sessions%2C%20permission%20modes%2C%20hooks%2C%20headless%20runs%2C%20GitHub%20Actions%3A%20Domain%203%20and%20Scenario%205%20%7C%0A%7C%20Introduction%20to%20Model%20Context%20Protocol%20%7C%20Build%20servers%20and%20clients%3B%20tools%2C%20resources%2C%20prompts%3A%20Domain%202%20%7C%0A%7C%20Claude%20101%20%7C%20Product%20vocabulary%20%7C%0A%7C%20AI%20Fluency%3A%20Framework%20%26%20Foundations%20%7C%20Delegation%20and%20diligence%20judgment%20behind%20escalation%20questions%20%7C%0A%7C%20Claude%20with%20Amazon%20Bedrock%20%2F%20Claude%20on%20Google%20Cloud%20%7C%20Same%20API%20syllabus%20on%20cloud%20platforms%3B%20optional%20for%20CCAR-F%20%7C%0A%0A%3E%20%2A%2A1.%20Multi-tool%20agent%20with%20escalation%20logic%2A%2A%3A%203-4%20MCP%20tools%20%28two%20deliberately%20similar%29%2C%20a%20stop_reason-driven%20loop%2C%20structured%20errors%20%28errorCategory%2C%20isRetryable%29%2C%20a%20hook%20that%20blocks%20over-threshold%20operations%2C%20and%20multi-concern%20test%20messages.%0A%3E%0A%3E%20%2A%2A2.%20Claude%20Code%20team%20workflow%2A%2A%3A%20project%20CLAUDE.md%2C%20.claude%2Frules%20with%20path%20globs%2C%20a%20project%20Skill%20with%20context%3A%20fork%20and%20allowed-tools%2C%20.mcp.json%20with%20env%20var%20expansion%20plus%20a%20personal%20server%20in%20~%2F.claude.json%2C%20and%20plan%20mode%20vs%20direct%20execution%20trials.%0A%3E%0A%3E%20%2A%2A3.%20Structured%20extraction%20pipeline%2A%2A%3A%20schema%20with%20required%2Foptional%2Fnullable%20fields%20and%20enum%20%2B%20%22other%22%2C%20validation-retry%20loop%2C%20few-shot%20examples%20for%20varied%20formats%2C%20a%20100-document%20batch%20with%20custom_id%20failure%20handling%2C%20and%20confidence-based%20human%20review.%0A%3E%0A%3E%20%2A%2A4.%20Multi-agent%20research%20pipeline%2A%2A%3A%20coordinator%20with%20%22Task%22%20in%20allowedTools%2C%20parallel%20Task%20calls%2C%20structured%20claim%2Fevidence%2Fsource%2Fdate%20outputs%2C%20simulated%20subagent%20timeout%20with%20structured%20error%20context%2C%20and%20conflicting-source%20handling.%0A%0A%23%23%20Zero-to-exam%20plan%20%286%20weeks%2C%20~8-10%20hours%2Fweek%29%0A%0A-%20%5B%20%5D%20%2A%2AWeek%201%3A%2A%2A%20Exercise%201%20%28agent%20loop%20%2B%20tools%20%2B%20structured%20errors%29.%0A-%20%5B%20%5D%20%2A%2AWeek%202%3A%2A%2A%20Finish%20Exercise%201%20%28hooks%2C%20escalation%2C%20handoff%20summary%29.%20Start%20Exercise%204.%0A-%20%5B%20%5D%20%2A%2AWeek%203%3A%2A%2A%20Exercise%202%20in%20a%20real%20repo%2C%20plus%20a%20CI%20job%20using%20-p%20and%20--json-schema.%0A-%20%5B%20%5D%20%2A%2AWeek%204%3A%2A%2A%20Add%20MCP%20resources%20and%20improved%20descriptions%20to%20Exercises%201%20and%202.%0A-%20%5B%20%5D%20%2A%2AWeek%205%3A%2A%2A%20Exercise%203%20%28extraction%20%2B%20batch%20%2B%20human%20review%20routing%29.%20Finish%20Exercise%204.%0A-%20%5B%20%5D%20%2A%2AWeek%206%3A%2A%2A%20Explain%20each%20scenario%27s%20likely%20traps%20from%20memory.%0A%0A%23%23%20Practice%20questions%20%28written%20for%20this%20guide%3B%20scenario%20style%29%0A%0A%2A%2AQ1.%2A%2A%20%60Scenario%201%60%20Logs%20show%20the%20support%20agent%20occasionally%20issues%20refunds%20of%20%5C%242%2C000%20although%20policy%20caps%20automatic%20refunds%20at%20%5C%24500%20and%20the%20system%20prompt%20states%20the%20cap.%20What%20is%20the%20most%20effective%20change%3F%0A%0A-%20%2A%2AA.%2A%2A%20Restate%20the%20cap%20in%20capital%20letters%20in%20the%20system%20prompt.%0A-%20%2A%2AB.%2A%2A%20Add%20a%20tool-call%20interception%20hook%20that%20blocks%20process_refund%20above%20%5C%24500%20and%20routes%20the%20case%20to%20escalate_to_human%20with%20a%20structured%20summary.%0A-%20%2A%2AC.%2A%2A%20Add%20few-shot%20examples%20of%20refusing%20large%20refunds.%0A-%20%2A%2AD.%2A%2A%20Lower%20the%20temperature.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20Business%20rules%20that%20must%20hold%20need%20deterministic%20enforcement%3B%20prompt%20wording%20and%20examples%20remain%20probabilistic.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Architect%2520-%2520Foundations%2520%2528CCAR-F%2529%2520exam.%2520Practice%2520question%253A%2520Logs%2520show%2520the%2520support%2520agent%2520occasionally%2520issues%2520refunds%2520of%2520%25242%252C000%2520although%2520policy%2520caps%2520automatic%2520refunds%2520at%2520%2524500%2520and%2520the%2520system%2520prompt%2520states%2520the%2520cap.%2520What%2520is%2520the%2520most%2520effective%2520change%253F%2520Options%253A%2520A%2529%2520Restate%2520the%2520cap%2520in%2520capital%2520letters%2520in%2520the%2520system%2520prompt.%2520B%2529%2520Add%2520a%2520tool-call%2520interception%2520hook%2520that%2520blocks%2520process_refund%2520above%2520%2524500%2520and%2520routes%2520the%2520case%2520to%2520escalate_to_human%2520with%2520a%2520structured%2520summary.%2520C%2529%2520Add%2520few-shot%2520examples%2520of%2520refusing%2520large%2520refunds.%2520D%2529%2520Lower%2520the%2520temperature.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ2.%2A%2A%20%60Scenario%201%60%20A%20customer%20writes%3A%20%22I%20want%20to%20speak%20to%20a%20person%20now.%22%20The%20issue%20is%20a%20simple%20address%20change%20the%20agent%20could%20do.%20What%20should%20the%20agent%20do%3F%0A%0A-%20%2A%2AA.%2A%2A%20Do%20the%20address%20change%20first%2C%20then%20offer%20a%20human.%0A-%20%2A%2AB.%2A%2A%20Escalate%20to%20a%20human%20immediately%2C%20as%20requested%2C%20with%20a%20handoff%20summary.%0A-%20%2A%2AC.%2A%2A%20Ask%20the%20customer%20to%20rate%20their%20frustration%20first.%0A-%20%2A%2AD.%2A%2A%20Explain%20that%20the%20agent%20can%20handle%20it%20and%20continue.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20Explicit%20requests%20for%20a%20human%20are%20honoured%20immediately.%20%28Offering%20to%20resolve%20applies%20when%20the%20customer%20is%20frustrated%20but%20has%20not%20demanded%20a%20human.%29%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Architect%2520-%2520Foundations%2520%2528CCAR-F%2529%2520exam.%2520Practice%2520question%253A%2520A%2520customer%2520writes%253A%2520%2522I%2520want%2520to%2520speak%2520to%2520a%2520person%2520now.%2522%2520The%2520issue%2520is%2520a%2520simple%2520address%2520change%2520the%2520agent%2520could%2520do.%2520What%2520should%2520the%2520agent%2520do%253F%2520Options%253A%2520A%2529%2520Do%2520the%2520address%2520change%2520first%252C%2520then%2520offer%2520a%2520human.%2520B%2529%2520Escalate%2520to%2520a%2520human%2520immediately%252C%2520as%2520requested%252C%2520with%2520a%2520handoff%2520summary.%2520C%2529%2520Ask%2520the%2520customer%2520to%2520rate%2520their%2520frustration%2520first.%2520D%2529%2520Explain%2520that%2520the%2520agent%2520can%2520handle%2520it%2520and%2520continue.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ3.%2A%2A%20%60Scenario%203%60%20The%20synthesis%20subagent%20produces%20reports%20that%20omit%20sources%20the%20web-search%20subagent%20found.%20The%20coordinator%20passes%20only%20%22see%20previous%20results%22%20in%20the%20synthesis%20prompt.%20What%20is%20the%20fix%3F%0A%0A-%20%2A%2AA.%2A%2A%20Give%20the%20synthesis%20subagent%20web%20search%20tools.%0A-%20%2A%2AB.%2A%2A%20Pass%20the%20complete%20search%20and%20analysis%20findings%2C%20with%20claim-source%20mappings%2C%20directly%20in%20the%20synthesis%20subagent%27s%20prompt.%0A-%20%2A%2AC.%2A%2A%20Let%20subagents%20share%20memory%20automatically.%0A-%20%2A%2AD.%2A%2A%20Increase%20the%20synthesis%20subagent%27s%20max_tokens.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20Subagents%20do%20not%20inherit%20context%3B%20it%20must%20be%20passed%20explicitly.%20Giving%20synthesis%20search%20tools%20violates%20role%20scoping.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Architect%2520-%2520Foundations%2520%2528CCAR-F%2529%2520exam.%2520Practice%2520question%253A%2520The%2520synthesis%2520subagent%2520produces%2520reports%2520that%2520omit%2520sources%2520the%2520web-search%2520subagent%2520found.%2520The%2520coordinator%2520passes%2520only%2520%2522see%2520previous%2520results%2522%2520in%2520the%2520synthesis%2520prompt.%2520What%2520is%2520the%2520fix%253F%2520Options%253A%2520A%2529%2520Give%2520the%2520synthesis%2520subagent%2520web%2520search%2520tools.%2520B%2529%2520Pass%2520the%2520complete%2520search%2520and%2520analysis%2520findings%252C%2520with%2520claim-source%2520mappings%252C%2520directly%2520in%2520the%2520synthesis%2520subagent%2527s%2520prompt.%2520C%2529%2520Let%2520subagents%2520share%2520memory%2520automatically.%2520D%2529%2520Increase%2520the%2520synthesis%2520subagent%2527s%2520max_tokens.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ4.%2A%2A%20%60Scenario%203%60%20The%20document-analysis%20subagent%20times%20out%20on%20one%20source.%20What%20should%20it%20return%20to%20the%20coordinator%3F%0A%0A-%20%2A%2AA.%2A%2A%20An%20empty%20result%20marked%20as%20success.%0A-%20%2A%2AB.%2A%2A%20A%20structured%20error%20with%20failure%20type%2C%20the%20attempted%20query%2C%20partial%20results%20and%20possible%20alternatives.%0A-%20%2A%2AC.%2A%2A%20Nothing%3B%20the%20coordinator%20will%20notice.%0A-%20%2A%2AD.%2A%2A%20Abort%20the%20whole%20research%20job.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20Structured%20error%20context%20enables%20recovery%3B%20silent%20empty%20success%20and%20aborting%20everything%20are%20both%20anti-patterns.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Architect%2520-%2520Foundations%2520%2528CCAR-F%2529%2520exam.%2520Practice%2520question%253A%2520The%2520document-analysis%2520subagent%2520times%2520out%2520on%2520one%2520source.%2520What%2520should%2520it%2520return%2520to%2520the%2520coordinator%253F%2520Options%253A%2520A%2529%2520An%2520empty%2520result%2520marked%2520as%2520success.%2520B%2529%2520A%2520structured%2520error%2520with%2520failure%2520type%252C%2520the%2520attempted%2520query%252C%2520partial%2520results%2520and%2520possible%2520alternatives.%2520C%2529%2520Nothing%253B%2520the%2520coordinator%2520will%2520notice.%2520D%2529%2520Abort%2520the%2520whole%2520research%2520job.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ5.%2A%2A%20%60Scenario%202%60%20A%20new%20hire%20says%20Claude%20Code%20ignores%20the%20team%27s%20testing%20conventions%20that%20everyone%20else%20gets.%20The%20conventions%20were%20written%20in%20the%20tech%20lead%27s%20~%2F.claude%2FCLAUDE.md.%20What%20is%20the%20fix%3F%0A%0A-%20%2A%2AA.%2A%2A%20Ask%20the%20new%20hire%20to%20copy%20the%20file.%0A-%20%2A%2AB.%2A%2A%20Move%20the%20conventions%20into%20the%20project-level%20CLAUDE.md%20%28or%20.claude%2Frules%2F%29%20committed%20to%20the%20repo.%0A-%20%2A%2AC.%2A%2A%20Put%20them%20in%20a%20slash%20command.%0A-%20%2A%2AD.%2A%2A%20Use%20plan%20mode.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20User-level%20memory%20is%20personal%20and%20not%20shared%20through%20version%20control%3B%20team%20standards%20belong%20at%20project%20scope.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Architect%2520-%2520Foundations%2520%2528CCAR-F%2529%2520exam.%2520Practice%2520question%253A%2520A%2520new%2520hire%2520says%2520Claude%2520Code%2520ignores%2520the%2520team%2527s%2520testing%2520conventions%2520that%2520everyone%2520else%2520gets.%2520The%2520conventions%2520were%2520written%2520in%2520the%2520tech%2520lead%2527s%2520~%252F.claude%252FCLAUDE.md.%2520What%2520is%2520the%2520fix%253F%2520Options%253A%2520A%2529%2520Ask%2520the%2520new%2520hire%2520to%2520copy%2520the%2520file.%2520B%2529%2520Move%2520the%2520conventions%2520into%2520the%2520project-level%2520CLAUDE.md%2520%2528or%2520.claude%252Frules%252F%2529%2520committed%2520to%2520the%2520repo.%2520C%2529%2520Put%2520them%2520in%2520a%2520slash%2520command.%2520D%2529%2520Use%2520plan%2520mode.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ6.%2A%2A%20%60Scenario%202%60%20Test-writing%20conventions%20must%20apply%20to%20all%20%5C%2A.test.ts%20files%20spread%20across%2040%20directories%2C%20but%20not%20load%20when%20editing%20other%20files.%20Best%20mechanism%3F%0A%0A-%20%2A%2AA.%2A%2A%20A%20CLAUDE.md%20in%20each%20of%20the%2040%20directories.%0A-%20%2A%2AB.%2A%2A%20A%20.claude%2Frules%2F%20file%20with%20frontmatter%20paths%3A%20%5C%5B%22%5C%2A%5C%2A%2F%5C%2A.test.ts%22%5C%5D.%0A-%20%2A%2AC.%2A%2A%20A%20note%20in%20the%20root%20README.%0A-%20%2A%2AD.%2A%2A%20A%20Skill%20that%20developers%20must%20remember%20to%20call.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20Path-scoped%20rules%20load%20only%20for%20matching%20files%20regardless%20of%20directory%2C%20saving%20context.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Architect%2520-%2520Foundations%2520%2528CCAR-F%2529%2520exam.%2520Practice%2520question%253A%2520Test-writing%2520conventions%2520must%2520apply%2520to%2520all%2520.test.ts%2520files%2520spread%2520across%252040%2520directories%252C%2520but%2520not%2520load%2520when%2520editing%2520other%2520files.%2520Best%2520mechanism%253F%2520Options%253A%2520A%2529%2520A%2520CLAUDE.md%2520in%2520each%2520of%2520the%252040%2520directories.%2520B%2529%2520A%2520.claude%252Frules%252F%2520file%2520with%2520frontmatter%2520paths%253A%2520%255B%2522%252F.test.ts%2522%255D.%2520C%2529%2520A%2520note%2520in%2520the%2520root%2520README.%2520D%2529%2520A%2520Skill%2520that%2520developers%2520must%2520remember%2520to%2520call.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ7.%2A%2A%20%60Scenario%205%60%20A%20CI%20job%20running%20Claude%20Code%20hangs%20indefinitely%20waiting%20for%20input.%20What%20is%20the%20most%20likely%20cause%20and%20fix%3F%0A%0A-%20%2A%2AA.%2A%2A%20The%20model%20is%20overloaded%3B%20retry.%0A-%20%2A%2AB.%2A%2A%20It%20is%20running%20interactively%3B%20invoke%20Claude%20Code%20with%20-p%20%28print%2Fnon-interactive%29%20and%20structured%20output%20flags.%0A-%20%2A%2AC.%2A%2A%20The%20CLAUDE.md%20is%20too%20long.%0A-%20%2A%2AD.%2A%2A%20Plan%20mode%20is%20enabled.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20-p%2F--print%20runs%20Claude%20Code%20non-interactively%20for%20pipelines.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Architect%2520-%2520Foundations%2520%2528CCAR-F%2529%2520exam.%2520Practice%2520question%253A%2520A%2520CI%2520job%2520running%2520Claude%2520Code%2520hangs%2520indefinitely%2520waiting%2520for%2520input.%2520What%2520is%2520the%2520most%2520likely%2520cause%2520and%2520fix%253F%2520Options%253A%2520A%2529%2520The%2520model%2520is%2520overloaded%253B%2520retry.%2520B%2529%2520It%2520is%2520running%2520interactively%253B%2520invoke%2520Claude%2520Code%2520with%2520-p%2520%2528print%252Fnon-interactive%2529%2520and%2520structured%2520output%2520flags.%2520C%2529%2520The%2520CLAUDE.md%2520is%2520too%2520long.%2520D%2529%2520Plan%2520mode%2520is%2520enabled.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ8.%2A%2A%20%60Scenario%205%60%20After%20each%20new%20commit%2C%20the%20review%20bot%20re-posts%20all%20previous%20comments%2C%20annoying%20developers.%20Best%20fix%3F%0A%0A-%20%2A%2AA.%2A%2A%20Disable%20the%20bot.%0A-%20%2A%2AB.%2A%2A%20Include%20prior%20findings%20in%20the%20context%20and%20instruct%20it%20to%20report%20only%20new%20or%20still-unaddressed%20issues.%0A-%20%2A%2AC.%2A%2A%20Lower%20the%20number%20of%20files%20reviewed.%0A-%20%2A%2AD.%2A%2A%20Run%20the%20review%20only%20weekly.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20Passing%20prior%20findings%20avoids%20duplicates%20while%20keeping%20coverage.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Architect%2520-%2520Foundations%2520%2528CCAR-F%2529%2520exam.%2520Practice%2520question%253A%2520After%2520each%2520new%2520commit%252C%2520the%2520review%2520bot%2520re-posts%2520all%2520previous%2520comments%252C%2520annoying%2520developers.%2520Best%2520fix%253F%2520Options%253A%2520A%2529%2520Disable%2520the%2520bot.%2520B%2529%2520Include%2520prior%2520findings%2520in%2520the%2520context%2520and%2520instruct%2520it%2520to%2520report%2520only%2520new%2520or%2520still-unaddressed%2520issues.%2520C%2529%2520Lower%2520the%2520number%2520of%2520files%2520reviewed.%2520D%2529%2520Run%2520the%2520review%2520only%2520weekly.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ9.%2A%2A%20%60Scenario%206%60%20Invoices%20sometimes%20lack%20a%20PO%20number%2C%20and%20the%20extractor%20invents%20plausible%20PO%20numbers%20to%20satisfy%20the%20schema.%20Best%20fix%3F%0A%0A-%20%2A%2AA.%2A%2A%20Add%20%22do%20not%20hallucinate%22%20to%20the%20prompt.%0A-%20%2A%2AB.%2A%2A%20Make%20po_number%20optional%2Fnullable%20in%20the%20tool%20schema%20so%20the%20model%20can%20return%20null%20when%20absent.%0A-%20%2A%2AC.%2A%2A%20Retry%20until%20a%20PO%20appears.%0A-%20%2A%2AD.%2A%2A%20Switch%20to%20batch%20processing.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20Required%20fields%20push%20models%20to%20fabricate%3B%20nullable%20fields%20allow%20honest%20absence.%20Retries%20cannot%20recover%20missing%20information.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Architect%2520-%2520Foundations%2520%2528CCAR-F%2529%2520exam.%2520Practice%2520question%253A%2520Invoices%2520sometimes%2520lack%2520a%2520PO%2520number%252C%2520and%2520the%2520extractor%2520invents%2520plausible%2520PO%2520numbers%2520to%2520satisfy%2520the%2520schema.%2520Best%2520fix%253F%2520Options%253A%2520A%2529%2520Add%2520%2522do%2520not%2520hallucinate%2522%2520to%2520the%2520prompt.%2520B%2529%2520Make%2520po_number%2520optional%252Fnullable%2520in%2520the%2520tool%2520schema%2520so%2520the%2520model%2520can%2520return%2520null%2520when%2520absent.%2520C%2529%2520Retry%2520until%2520a%2520PO%2520appears.%2520D%2529%2520Switch%2520to%2520batch%2520processing.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ10.%2A%2A%20%60Scenario%206%60%20Extraction%20output%20always%20parses%20as%20valid%20JSON%2C%20but%20line%20items%20sometimes%20do%20not%20add%20up%20to%20the%20stated%20total.%20What%20helps%20most%3F%0A%0A-%20%2A%2AA.%2A%2A%20Use%20tool_use%20with%20a%20strict%20schema.%0A-%20%2A%2AB.%2A%2A%20Add%20calculated_total%20alongside%20stated_total%20and%20a%20conflict_detected%20flag%2C%20validate%2C%20and%20retry%20with%20the%20specific%20error%20when%20they%20disagree.%0A-%20%2A%2AC.%2A%2A%20Use%20a%20bigger%20model.%0A-%20%2A%2AD.%2A%2A%20Use%20temperature%200.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20Schemas%20eliminate%20syntax%20errors%2C%20not%20semantic%20errors.%20Self-check%20fields%20plus%20validation%20and%20targeted%20retries%20address%20semantics.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Architect%2520-%2520Foundations%2520%2528CCAR-F%2529%2520exam.%2520Practice%2520question%253A%2520Extraction%2520output%2520always%2520parses%2520as%2520valid%2520JSON%252C%2520but%2520line%2520items%2520sometimes%2520do%2520not%2520add%2520up%2520to%2520the%2520stated%2520total.%2520What%2520helps%2520most%253F%2520Options%253A%2520A%2529%2520Use%2520tool_use%2520with%2520a%2520strict%2520schema.%2520B%2529%2520Add%2520calculated_total%2520alongside%2520stated_total%2520and%2520a%2520conflict_detected%2520flag%252C%2520validate%252C%2520and%2520retry%2520with%2520the%2520specific%2520error%2520when%2520they%2520disagree.%2520C%2529%2520Use%2520a%2520bigger%2520model.%2520D%2529%2520Use%2520temperature%25200.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ11.%2A%2A%20%60Scenario%204%60%20You%20need%20every%20file%20named%20%5C%2A.config.ts%20in%20a%20monorepo.%20Which%20built-in%20tool%20is%20the%20right%20first%20choice%3F%0A%0A-%20%2A%2AA.%2A%2A%20Grep%0A-%20%2A%2AB.%2A%2A%20Glob%0A-%20%2A%2AC.%2A%2A%20Read%0A-%20%2A%2AD.%2A%2A%20Bash%20with%20cat%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20Glob%20matches%20file%20paths%20by%20pattern%3B%20Grep%20searches%20file%20contents.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Architect%2520-%2520Foundations%2520%2528CCAR-F%2529%2520exam.%2520Practice%2520question%253A%2520You%2520need%2520every%2520file%2520named%2520.config.ts%2520in%2520a%2520monorepo.%2520Which%2520built-in%2520tool%2520is%2520the%2520right%2520first%2520choice%253F%2520Options%253A%2520A%2529%2520Grep%2520B%2529%2520Glob%2520C%2529%2520Read%2520D%2529%2520Bash%2520with%2520cat%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ12.%2A%2A%20%60Domain%204%60%20A%20nightly%20audit%20of%2020%2C000%20documents%20and%20a%20blocking%20pre-merge%20check%20both%20use%20the%20synchronous%20API.%20Cost%20is%20high.%20What%20is%20the%20best%20change%3F%0A%0A-%20%2A%2AA.%2A%2A%20Move%20both%20to%20the%20Batch%20API.%0A-%20%2A%2AB.%2A%2A%20Move%20the%20nightly%20audit%20to%20the%20Message%20Batches%20API%3B%20keep%20the%20pre-merge%20check%20synchronous.%0A-%20%2A%2AC.%2A%2A%20Move%20the%20pre-merge%20check%20to%20batch.%0A-%20%2A%2AD.%2A%2A%20Reduce%20max_tokens%20on%20both.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20Batch%20suits%20latency-tolerant%20work%3B%20blocking%20checks%20need%20predictable%20latency%2C%20which%20batch%20does%20not%20guarantee.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Architect%2520-%2520Foundations%2520%2528CCAR-F%2529%2520exam.%2520Practice%2520question%253A%2520A%2520nightly%2520audit%2520of%252020%252C000%2520documents%2520and%2520a%2520blocking%2520pre-merge%2520check%2520both%2520use%2520the%2520synchronous%2520API.%2520Cost%2520is%2520high.%2520What%2520is%2520the%2520best%2520change%253F%2520Options%253A%2520A%2529%2520Move%2520both%2520to%2520the%2520Batch%2520API.%2520B%2529%2520Move%2520the%2520nightly%2520audit%2520to%2520the%2520Message%2520Batches%2520API%253B%2520keep%2520the%2520pre-merge%2520check%2520synchronous.%2520C%2529%2520Move%2520the%2520pre-merge%2520check%2520to%2520batch.%2520D%2529%2520Reduce%2520max_tokens%2520on%2520both.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%23%23%20Exam-day%20tactics%0A%0A-%20When%20two%20answers%20both%20%22work%22%2C%20pick%20the%20proportionate%20first%20step%20that%20fixes%20the%20root%20cause%20%28e.g.%20better%20tool%20descriptions%20before%20building%20a%20routing%20classifier%29.%0A%0A-%20Deterministic%20over%20probabilistic%20whenever%20money%2C%20identity%2C%20safety%20or%20compliance%20is%20involved.%0A%0A-%20Self-reported%20confidence%20and%20sentiment%20are%20unreliable%20escalation%20signals%20in%20this%20exam%27s%20world%20view.%0A%0A-%20Know%20file%20locations%20cold%3A%20.claude%2Fcommands%2C%20.claude%2Fskills%2F%5C%3Cname%5C%3E%2FSKILL.md%2C%20.claude%2Frules%2C%20.mcp.json%2C%20~%2F.claude.json%2C%20~%2F.claude%2FCLAUDE.md.%0A%0A-%20Know%20tool_choice%20values%20and%20what%20each%20guarantees%2C%20and%20Batch%20API%20limits%20%2824%20h%2C%20no%20multi-turn%20tool%20use%2C%20custom_id%29.%22.%20Ask%20one%20scenario-based%20multiple-choice%20question%20at%20a%20time%20in%20the%20style%20of%20the%20real%20exam%2C%20wait%20for%20my%20answer%2C%20then%20explain%20why%20each%20option%20is%20right%20or%20wrong%20in%20simple%20words.%20Keep%20score%20and%20focus%20on%20my%20weak%20spots.)



---

**[🏠 Home](../README.md)** · **[🧭 Start here](../start-here.md)** · **[📝 Exams](../exams/README.md)** · **[🏅 Badges](../badges/README.md)** · **[🎓 Free courses](../free-courses.md)** · **[📋 Exam rules](../exam-rules.md)** · **[💬 Tips](../community-tips.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-certifications?style=for-the-badge&logo=github&label=Star&color=d97757)](https://github.com/RitOnchain/awesome-claude-certifications)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Facts checked 2026-12-15 · **Unofficial guide**, not affiliated with or endorsed by Anthropic · Practice questions are original, never real exam items · [Report a mistake](https://github.com/RitOnchain/awesome-claude-certifications/issues/new/choose)</sub>
