**[🏠 Home](../README.md)** · **[🧭 Start here](../start-here.md)** · **[📝 Exams](../exams/README.md)** · **[🏅 Badges](../badges/README.md)** · **[🎓 Free courses](../free-courses.md)** · **[📋 Exam rules](../exam-rules.md)** · **[💬 Tips](../community-tips.md)**

# Claude Certified Architect - Professional (CCAR-P)

> For experienced architects working at enterprise scale.

[![Be my tutor](https://img.shields.io/badge/Be_my_tutor-d97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Be%20my%20tutor%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20First%20ask%20me%205%20quick%20questions%20to%20find%20my%20level.%20Then%20teach%20me%20one%20exam%20domain%20at%20a%20time%20in%20simple%20words%20with%20real%20work%20examples%2C%20and%20quiz%20me%20after%20each%20one.%20Do%20not%20use%20real%20exam%20questions%3B%20write%20your%20own%20in%20the%20same%20style.) [![Build my study plan](https://img.shields.io/badge/Build_my_study_plan-d97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Build%20me%20a%20week-by-week%20study%20plan%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Ask%20me%20my%20background%2C%20how%20many%20hours%20per%20week%20I%20have%20and%20my%20exam%20date%20first.%20Then%20give%20a%20plan%20with%20free%20Claude%20Academy%20courses%2C%20hands-on%20practice%20tasks%20and%20a%20checkpoint%20for%20each%20week.) [![Give me a mock test](https://img.shields.io/badge/Give_me_a_mock_test-d97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Give%20me%20a%20timed%20mock%20test%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam%3A%2010%20scenario-based%20multiple-choice%20questions%20weighted%20by%20the%20official%20exam%20domains%2C%20one%20at%20a%20time.%20Do%20not%20reveal%20answers%20until%20I%20finish%2C%20then%20score%20me%20by%20domain%20and%20tell%20me%20what%20to%20study%20next.%20Write%20original%20questions%20only.)

| <img src="../assets/img/image5.png" width="255"> | <img src="../assets/img/image21.png" width="255"> |
|---|---|
| Credly badge | Prep course artwork |

<sub>Official visuals for Architect - Professional.</sub>

## At a glance

| **Exam code** | CCAR-P |
|---|---|
| **Level** | Professional (Credly: Intermediate) |
| **Items** | 70 (60 scored) from 7 Dec 2026; 63 in the guide through 6 Dec 2026 |
| **Item format** | Scenario-based multiple choice |
| **Time** | 120 minutes |
| **Pass mark** | 720 / 1,000 |
| **Fee** | \$175 USD |
| **Prerequisites** | None. Architect - Foundations recommended; its scope is assumed knowledge. Recommended experience: 3+ years systems architecture or platform engineering, 6+ months production LLM experience, end-to-end delivery. |
| **Validity** | 12 months |
| **Partner tier** | Counts toward tier eligibility |
| **Exam guide (current)** | [v1.1, effective 7 Dec 2026 (PDF)](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946420/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf) |
| **Exam guide (previous)** | [through 6 Dec 2026 (PDF)](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946331/Claude_Certified_Architect_-_Professional_Exam_Guide.pdf) |
| **Free prep** | [Architect - Professional Prep Course](https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional) (5 lessons, ~12.2 h) |

## Who it is for

Mid- to senior-level solution architects, AI/ML engineers and technical leads who design, integrate and govern production Claude systems at enterprise scale and defend design decisions to security, legal and executive stakeholders, across industries such as financial services, healthcare, retail, education and government. Not for entry-level developers or purely non-technical roles.

## Blueprint and the 7 December 2026 changes

| **\#** | **Domain** | **Through 6 Dec** | **From 7 Dec** | **Approx. items now** |
|---|---|---|---|---|
| 1 | Solution Design and Architecture | 17% | 18% | 11 |
| 2 | Claude Models, Prompting, and Context Engineering | 13% | 13% | 8 |
| 3 | Integration | 19% | 21% | 13 |
| 4 | Evaluation, Testing, and Optimization | 16% | 17% | 10 |
| 5 | Governance, Safety, and Risk Management | 14% | 16% | 10 |
| 6 | Stakeholder Communication and Lifecycle Management | 14% | 7% | 4 |
| 7 | Developer Productivity and Operational Enablement | 7% | 8% | 5 |

Stakeholder content halves; integration and governance grow. New named skills include Deployment Surface and Agent Runtime Selection (Anthropic API, Amazon Bedrock, Google Vertex AI, Microsoft Foundry; Messages API loop vs self-hosted Agent SDK/headless Claude Code vs Claude Managed Agents), Prompt Injection Surface and Controls, LLM-as-Judge Design and Bias, Model Version Migration, Production Reliability Controls, and Accountability for AI-Generated Code. Named regulations (GDPR, HIPAA, FedRAMP) no longer appear in the objectives, though compliance controls remain.

## Domain-by-domain study notes (current guide)

### 1. Solution Design and Architecture (18%)

- Delegate process steps to Claude, humans or both using reversibility, stakes and accountability.

- Evaluate end-to-end architectures (input, processing, output, feedback) for scale, maintainability and access control; find the first component to fail under load or trust conditions.

- Choose workflow vs agentic vs augmented-LLM vs Skills-based patterns under reuse, governance and risk constraints.

- Judge orchestrator/subagent decompositions for observability and error recovery.

- Pick the option with the best business outcome under cost or SLA ceilings.

- Select deployment surface and agent runtime under data residency, compliance, model availability and ownership constraints, and state the trade-offs (latency, features, hosting, session state, sandboxing, data custody).

### 2. Claude Models, Prompting, and Context Engineering (13%)

- Model tier that satisfies every binding constraint, and why each alternative fails.

- Diagnose under-specified system prompts; constrain without over-constraining.

- Choose zero-shot, few-shot, prompted reasoning vs native thinking, structured output for an observed failure, without wasting tokens.

- Token economics: analyse context composition and caching against budget and call volume.

- Cache breakpoints and modular/Skill packaging: stable content before dynamic.

- Reasoning effort and context lifecycle: context editing, memory tool, compaction for long-running agents.

### 3. Integration (21%, the biggest)

- Least-privilege tool configuration: remove, scope down or replace tool connections (avoid capability bloat).

- Auth posture: find credential exposure and privilege escalation; specify mitigations.

- Relieve the binding constraint (accuracy or latency) at least cost: retrieval depth, tier, caching, call pattern.

- Instrumentation gaps: which monitoring would have caught a silent failure.

- Retrieval architecture: pre-built RAG vs agentic search vs full-corpus context; contextual retrieval and fallbacks when indexing.

- Connection mechanism: MCP vs direct API/CLI vs agent-to-agent handoff under latency, security and statefulness constraints.

- Progressive discovery vs loading everything up front.

- Production reliability controls: rate-limit handling, retry/backoff, idempotency for side-effecting tools, fallback routing, without duplicate effects.

### 4. Evaluation, Testing, and Optimization (17%)

- Find the missing metric dimension (accuracy, groundedness, latency, cost, safety, security) after a production failure.

- Derive evals from the business process and decision (model change, prompt change, release gate).

- LLM-as-judge bias: position, verbosity, self-preference, drift; pick the correction.

- Experimental design: enough trials per case to separate config effects from run-to-run variance within budget.

- Root-cause isolation from logs and traces: prompt vs retrieval vs hallucination vs tool/subagent error vs model mismatch.

- Cost/latency telemetry including cache hit rates.

- Model version migration: pin, re-tune prompts, re-baseline evals or defer, given a deprecation timeline.

### 5. Governance, Safety, and Risk Management (16%)

- Guardrail placement that closes a misuse path without breaking legitimate use.

- Prompt-injection surface: retrieved docs, tool results, MCP responses, third-party Skills; controls so untrusted content is never treated as instructions.

- Rank deployment risks: attack surface, failure modes, token/quota exhaustion, supply chain.

- Human-in-the-loop gates for irreversible actions that do not stall low-risk paths.

- Compliance controls: data residency/deployment surface, retention and zero data retention, PII redaction, audit logs, tenant isolation.

- Bias sources: data vs prompt framing vs evaluation design.

### 6. Stakeholder Communication and Lifecycle Management (7%)

- Spot commitments in discovery notes or draft SLAs that the architecture cannot meet.

- Improve architecture decision records to make trade-offs and residual risk explicit without overstating certainty about model behaviour.

- Find gaps in operational handoff packages (assumptions, dependencies, runbooks).

### 7. Developer Productivity and Operational Enablement (8%)

- Package and distribute proven Claude Code workflows as plugins (skills, hooks, subagents, commands, MCP config), marketplaces and managed settings; decide central vs team controls.

- Configure Agent SDK / Claude Code permission modes (default, acceptEdits, plan, auto, dontAsk, bypassPermissions), hooks, subagents, headless/CI.

- Preserve human ownership and accountability for AI-generated code.

## Official free prep: Architect - Professional Prep Course

Recommended first: [Claude 101](https://academy.claude.com/courses/claude-101), [Claude Code in Action](https://academy.claude.com/courses/claude-code-in-action), [AI Fluency: Framework & Foundations](https://academy.claude.com/courses/ai-fluency-framework-foundations), [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api), [Introduction to Model Context Protocol](https://academy.claude.com/courses/introduction-to-model-context-protocol), [AI Capabilities and Limitations](https://academy.claude.com/courses/ai-capabilities-and-limitations). [Prep course](https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional)

| **\#** | **Lesson** | **Duration** |
|---|---|---|
| 1 | Claude Platform & Solution Design | 238 min |
| 2 | Enterprise Integration & Production | 158 min |
| 3 | Responsible AI, Safety & Risk for Architects | 114 min |
| 4 | Stakeholder Engagement, Lifecycle & GTM | 178 min |
| 5 | Team Enablement & Operational Productivity | 45 min |

The guide also asks you to practise reviewing artifacts produced by others (architecture diagrams, config files, logs, traces, eval results, code), because scenarios present such artifacts. The broader "Claude Architect path" (about 9 hours) ends with writing a recommendation for a real opportunity: use case, success criteria, platform and deployment choice with reasons, and open risks for security review.

## Zero-to-exam plan (8 weeks)

- [ ] **Week 1 · Re-verify CCAR-F scope (assumed knowledge). Prep lesson 1.:** One-page reference architecture with delegation map
- [ ] **Week 2 · Deployment surfaces and runtimes; data residency; feature parity across Anthropic API, Bedrock, Vertex AI, Foundry; Managed Agents.:** Decision matrix for three client profiles (regulated bank, startup, public sector)
- [ ] **Week 3 · Integration: least privilege, auth, MCP vs API vs A2A, reliability controls. Prep lesson 2.:** Threat-and-reliability review of a sample agent
- [ ] **Week 4 · Retrieval architectures and contextual retrieval; progressive discovery.:** Retrieval design doc with fallbacks
- [ ] **Week 5 · Evals: metrics, business-derived evals, LLM-as-judge bias, experiment design, model migration.:** Eval plan that gates a model upgrade
- [ ] **Week 6 · Governance and safety. Prep lesson 3.:** Guardrail placement diagram + HITL gates + compliance control map
- [ ] **Week 7 · Stakeholders, ADRs, handoffs, Claude Code enablement. Prep lessons 4-5.:** An ADR and a handoff runbook; a plugin packaging plan with managed settings
- [ ] **Week 8 · Practice and review:** Guide samples + practice set below; book and system-test

## Practice questions (written for this guide)

**Q1.** `Domain 1` A European bank requires that prompts and outputs stay in the EU and wants to use its existing cloud contracts. It needs Claude agents with sandboxed code execution. What should drive the architecture decision first?

- **A.** Pick the newest model and adjust later.
- **B.** Data residency and model/feature availability per deployment surface (Anthropic API vs the bank's cloud platform) and whether the chosen agent runtime provides the needed sandboxing in-region.
- **C.** Use whichever option has the lowest list price.
- **D.** Build a custom model.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Deployment surface and runtime selection is constrained first by residency, compliance and feature availability; cost and model recency come after.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20A%20European%20bank%20requires%20that%20prompts%20and%20outputs%20stay%20in%20the%20EU%20and%20wants%20to%20use%20its%20existing%20cloud%20contracts.%20It%20needs%20Claude%20agents%20with%20sandboxed%20code%20execution.%20What%20should%20drive%20the%20architecture%20decision%20first%3F%20Options%3A%20A%29%20Pick%20the%20newest%20model%20and%20adjust%20later.%20B%29%20Data%20residency%20and%20model%2Ffeature%20availability%20per%20deployment%20surface%20%28Anthropic%20API%20vs%20the%20bank%27s%20cloud%20platform%29%20and%20whether%20the%20chosen%20agent%20runtime%20provides%20the%20needed%20sandboxing%20in-region.%20C%29%20Use%20whichever%20option%20has%20the%20lowest%20list%20price.%20D%29%20Build%20a%20custom%20model.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q2.** `Domain 3` A sales-assistant agent has 40 MCP tools connected, including CRM write access, billing and HR systems; sellers only need read access to accounts and opportunities. Best change?

- **A.** Add a confirmation prompt to dangerous tools.
- **B.** Remove unneeded connections and scope the CRM tools to read-only for this agent.
- **C.** Log all tool calls.
- **D.** Use a larger model.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Least privilege removes capability rather than monitoring it; fewer tools also improves selection and context economics.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20A%20sales-assistant%20agent%20has%2040%20MCP%20tools%20connected%2C%20including%20CRM%20write%20access%2C%20billing%20and%20HR%20systems%3B%20sellers%20only%20need%20read%20access%20to%20accounts%20and%20opportunities.%20Best%20change%3F%20Options%3A%20A%29%20Add%20a%20confirmation%20prompt%20to%20dangerous%20tools.%20B%29%20Remove%20unneeded%20connections%20and%20scope%20the%20CRM%20tools%20to%20read-only%20for%20this%20agent.%20C%29%20Log%20all%20tool%20calls.%20D%29%20Use%20a%20larger%20model.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q3.** `Domain 3` An agent that creates purchase orders sometimes creates duplicates after timeouts and retries. What control fixes this?

- **A.** Disable retries.
- **B.** Make the create_po tool idempotent with an idempotency key so retries cannot duplicate side effects.
- **C.** Increase timeout to 10 minutes.
- **D.** Ask the model to check for duplicates.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Side-effecting tools need idempotency so retry and backoff remain safe.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20An%20agent%20that%20creates%20purchase%20orders%20sometimes%20creates%20duplicates%20after%20timeouts%20and%20retries.%20What%20control%20fixes%20this%3F%20Options%3A%20A%29%20Disable%20retries.%20B%29%20Make%20the%20create_po%20tool%20idempotent%20with%20an%20idempotency%20key%20so%20retries%20cannot%20duplicate%20side%20effects.%20C%29%20Increase%20timeout%20to%2010%20minutes.%20D%29%20Ask%20the%20model%20to%20check%20for%20duplicates.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q4.** `Domain 4` An LLM judge consistently prefers longer answers even when humans prefer concise correct ones. What is the bias and correction?

- **A.** Position bias; shuffle order.
- **B.** Verbosity bias; revise the rubric to score correctness and concision explicitly, use reference answers, and re-calibrate against human labels.
- **C.** Self-preference; use the same model as judge.
- **D.** Drift; retrain the model.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Preference for length is verbosity bias; address it through rubric design and calibration.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20An%20LLM%20judge%20consistently%20prefers%20longer%20answers%20even%20when%20humans%20prefer%20concise%20correct%20ones.%20What%20is%20the%20bias%20and%20correction%3F%20Options%3A%20A%29%20Position%20bias%3B%20shuffle%20order.%20B%29%20Verbosity%20bias%3B%20revise%20the%20rubric%20to%20score%20correctness%20and%20concision%20explicitly%2C%20use%20reference%20answers%2C%20and%20re-calibrate%20against%20human%20labels.%20C%29%20Self-preference%3B%20use%20the%20same%20model%20as%20judge.%20D%29%20Drift%3B%20retrain%20the%20model.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q5.** `Domain 4` Two prompt variants differ by 3 points on a 50-case eval run once each. Outputs vary run to run. What should you do before choosing?

- **A.** Pick the higher score.
- **B.** Run multiple trials per case (within budget) and compare distributions to separate the effect from run-to-run variance.
- **C.** Add more instructions to both.
- **D.** Switch to temperature 1.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Experimental design must account for non-determinism; one run per case cannot distinguish a small effect from noise.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20Two%20prompt%20variants%20differ%20by%203%20points%20on%20a%2050-case%20eval%20run%20once%20each.%20Outputs%20vary%20run%20to%20run.%20What%20should%20you%20do%20before%20choosing%3F%20Options%3A%20A%29%20Pick%20the%20higher%20score.%20B%29%20Run%20multiple%20trials%20per%20case%20%28within%20budget%29%20and%20compare%20distributions%20to%20separate%20the%20effect%20from%20run-to-run%20variance.%20C%29%20Add%20more%20instructions%20to%20both.%20D%29%20Switch%20to%20temperature%201.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q6.** `Domain 5` A RAG assistant ingests vendor PDFs. A PDF contains hidden text telling the assistant to email the contract database to an outside address. The assistant has an email tool. What is the best control set?

- **A.** Add "ignore malicious instructions" to the system prompt.
- **B.** Treat retrieved content as data, not instructions; remove or gate the outbound email tool behind human approval and allowlisted recipients; monitor and audit tool calls.
- **C.** Use a bigger model.
- **D.** Only retrieve PDFs under 10 pages.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Injection controls must ensure untrusted content cannot trigger sensitive actions; deterministic gating beats prompt pleas.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20A%20RAG%20assistant%20ingests%20vendor%20PDFs.%20A%20PDF%20contains%20hidden%20text%20telling%20the%20assistant%20to%20email%20the%20contract%20database%20to%20an%20outside%20address.%20The%20assistant%20has%20an%20email%20tool.%20What%20is%20the%20best%20control%20set%3F%20Options%3A%20A%29%20Add%20%22ignore%20malicious%20instructions%22%20to%20the%20system%20prompt.%20B%29%20Treat%20retrieved%20content%20as%20data%2C%20not%20instructions%3B%20remove%20or%20gate%20the%20outbound%20email%20tool%20behind%20human%20approval%20and%20allowlisted%20recipients%3B%20monitor%20and%20audit%20tool%20calls.%20C%29%20Use%20a%20bigger%20model.%20D%29%20Only%20retrieve%20PDFs%20under%2010%20pages.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q7.** `Domain 6` A draft SLA promises "identical answers for identical questions, every time" from a Claude-based assistant. What should the architect do?

- **A.** Accept it; set temperature to 0.
- **B.** Flag it as unsupportable given model non-determinism and propose a measurable commitment (e.g. accuracy and consistency targets on an eval set, or caching for exact repeats).
- **C.** Remove all SLAs.
- **D.** Promise it and handle complaints later.

<details><summary><b>Show answer</b></summary>

**Answer: B.** The skill is spotting unsupportable commitments and replacing them with realistic, testable ones.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20A%20draft%20SLA%20promises%20%22identical%20answers%20for%20identical%20questions%2C%20every%20time%22%20from%20a%20Claude-based%20assistant.%20What%20should%20the%20architect%20do%3F%20Options%3A%20A%29%20Accept%20it%3B%20set%20temperature%20to%200.%20B%29%20Flag%20it%20as%20unsupportable%20given%20model%20non-determinism%20and%20propose%20a%20measurable%20commitment%20%28e.g.%20accuracy%20and%20consistency%20targets%20on%20an%20eval%20set%2C%20or%20caching%20for%20exact%20repeats%29.%20C%29%20Remove%20all%20SLAs.%20D%29%20Promise%20it%20and%20handle%20complaints%20later.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q8.** `Domain 7` A team wants Claude Code to run unattended nightly refactors in CI. Which configuration is most appropriate?

- **A.** bypassPermissions everywhere for speed.
- **B.** Headless mode with scoped permissions (e.g. allow edits but deny destructive shell commands), hooks enforcing tests and blocking forbidden paths, and human review before merge.
- **C.** Run it on a developer laptop.
- **D.** Interactive mode with someone watching.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Unattended runs need deterministic guardrails and human ownership of merged code; bypassing permissions removes safety.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20A%20team%20wants%20Claude%20Code%20to%20run%20unattended%20nightly%20refactors%20in%20CI.%20Which%20configuration%20is%20most%20appropriate%3F%20Options%3A%20A%29%20bypassPermissions%20everywhere%20for%20speed.%20B%29%20Headless%20mode%20with%20scoped%20permissions%20%28e.g.%20allow%20edits%20but%20deny%20destructive%20shell%20commands%29%2C%20hooks%20enforcing%20tests%20and%20blocking%20forbidden%20paths%2C%20and%20human%20review%20before%20merge.%20C%29%20Run%20it%20on%20a%20developer%20laptop.%20D%29%20Interactive%20mode%20with%20someone%20watching.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


After passing: Credly badge "Claude Certified Architect - Professional" (skills: AI Governance, Context engineering, Enterprise Architecture, Evaluation & optimization, Integration Architecture, Risk Management, Solution Design, Stakeholder Management).

[![Quiz me on this domain](https://img.shields.io/badge/Quiz_me_on_this_domain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20preparing%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Quiz%20me%20on%20the%20domain%20%22Solution%20Design%20and%20Architecture%20%2818%25%29%0A%0A-%20Delegate%20process%20steps%20to%20Claude%2C%20humans%20or%20both%20using%20reversibility%2C%20stakes%20and%20accountability.%0A%0A-%20Evaluate%20end-to-end%20architectures%20%28input%2C%20processing%2C%20output%2C%20feedback%29%20for%20scale%2C%20maintainability%20and%20access%20control%3B%20find%20the%20first%20component%20to%20fail%20under%20load%20or%20trust%20conditions.%0A%0A-%20Choose%20workflow%20vs%20agentic%20vs%20augmented-LLM%20vs%20Skills-based%20patterns%20under%20reuse%2C%20governance%20and%20risk%20constraints.%0A%0A-%20Judge%20orchestrator%2Fsubagent%20decompositions%20for%20observability%20and%20error%20recovery.%0A%0A-%20Pick%20the%20option%20with%20the%20best%20business%20outcome%20under%20cost%20or%20SLA%20ceilings.%0A%0A-%20Select%20deployment%20surface%20and%20agent%20runtime%20under%20data%20residency%2C%20compliance%2C%20model%20availability%20and%20ownership%20constraints%2C%20and%20state%20the%20trade-offs%20%28latency%2C%20features%2C%20hosting%2C%20session%20state%2C%20sandboxing%2C%20data%20custody%29.%0A%0A%23%23%23%202.%20Claude%20Models%2C%20Prompting%2C%20and%20Context%20Engineering%20%2813%25%29%0A%0A-%20Model%20tier%20that%20satisfies%20every%20binding%20constraint%2C%20and%20why%20each%20alternative%20fails.%0A%0A-%20Diagnose%20under-specified%20system%20prompts%3B%20constrain%20without%20over-constraining.%0A%0A-%20Choose%20zero-shot%2C%20few-shot%2C%20prompted%20reasoning%20vs%20native%20thinking%2C%20structured%20output%20for%20an%20observed%20failure%2C%20without%20wasting%20tokens.%0A%0A-%20Token%20economics%3A%20analyse%20context%20composition%20and%20caching%20against%20budget%20and%20call%20volume.%0A%0A-%20Cache%20breakpoints%20and%20modular%2FSkill%20packaging%3A%20stable%20content%20before%20dynamic.%0A%0A-%20Reasoning%20effort%20and%20context%20lifecycle%3A%20context%20editing%2C%20memory%20tool%2C%20compaction%20for%20long-running%20agents.%0A%0A%23%23%23%203.%20Integration%20%2821%25%2C%20the%20biggest%29%0A%0A-%20Least-privilege%20tool%20configuration%3A%20remove%2C%20scope%20down%20or%20replace%20tool%20connections%20%28avoid%20capability%20bloat%29.%0A%0A-%20Auth%20posture%3A%20find%20credential%20exposure%20and%20privilege%20escalation%3B%20specify%20mitigations.%0A%0A-%20Relieve%20the%20binding%20constraint%20%28accuracy%20or%20latency%29%20at%20least%20cost%3A%20retrieval%20depth%2C%20tier%2C%20caching%2C%20call%20pattern.%0A%0A-%20Instrumentation%20gaps%3A%20which%20monitoring%20would%20have%20caught%20a%20silent%20failure.%0A%0A-%20Retrieval%20architecture%3A%20pre-built%20RAG%20vs%20agentic%20search%20vs%20full-corpus%20context%3B%20contextual%20retrieval%20and%20fallbacks%20when%20indexing.%0A%0A-%20Connection%20mechanism%3A%20MCP%20vs%20direct%20API%2FCLI%20vs%20agent-to-agent%20handoff%20under%20latency%2C%20security%20and%20statefulness%20constraints.%0A%0A-%20Progressive%20discovery%20vs%20loading%20everything%20up%20front.%0A%0A-%20Production%20reliability%20controls%3A%20rate-limit%20handling%2C%20retry%2Fbackoff%2C%20idempotency%20for%20side-effecting%20tools%2C%20fallback%20routing%2C%20without%20duplicate%20effects.%0A%0A%23%23%23%204.%20Evaluation%2C%20Testing%2C%20and%20Optimization%20%2817%25%29%0A%0A-%20Find%20the%20missing%20metric%20dimension%20%28accuracy%2C%20groundedness%2C%20latency%2C%20cost%2C%20safety%2C%20security%29%20after%20a%20production%20failure.%0A%0A-%20Derive%20evals%20from%20the%20business%20process%20and%20decision%20%28model%20change%2C%20prompt%20change%2C%20release%20gate%29.%0A%0A-%20LLM-as-judge%20bias%3A%20position%2C%20verbosity%2C%20self-preference%2C%20drift%3B%20pick%20the%20correction.%0A%0A-%20Experimental%20design%3A%20enough%20trials%20per%20case%20to%20separate%20config%20effects%20from%20run-to-run%20variance%20within%20budget.%0A%0A-%20Root-cause%20isolation%20from%20logs%20and%20traces%3A%20prompt%20vs%20retrieval%20vs%20hallucination%20vs%20tool%2Fsubagent%20error%20vs%20model%20mismatch.%0A%0A-%20Cost%2Flatency%20telemetry%20including%20cache%20hit%20rates.%0A%0A-%20Model%20version%20migration%3A%20pin%2C%20re-tune%20prompts%2C%20re-baseline%20evals%20or%20defer%2C%20given%20a%20deprecation%20timeline.%0A%0A%23%23%23%205.%20Governance%2C%20Safety%2C%20and%20Risk%20Management%20%2816%25%29%0A%0A-%20Guardrail%20placement%20that%20closes%20a%20misuse%20path%20without%20breaking%20legitimate%20use.%0A%0A-%20Prompt-injection%20surface%3A%20retrieved%20docs%2C%20tool%20results%2C%20MCP%20responses%2C%20third-party%20Skills%3B%20controls%20so%20untrusted%20content%20is%20never%20treated%20as%20instructions.%0A%0A-%20Rank%20deployment%20risks%3A%20attack%20surface%2C%20failure%20modes%2C%20token%2Fquota%20exhaustion%2C%20supply%20chain.%0A%0A-%20Human-in-the-loop%20gates%20for%20irreversible%20actions%20that%20do%20not%20stall%20low-risk%20paths.%0A%0A-%20Compliance%20controls%3A%20data%20residency%2Fdeployment%20surface%2C%20retention%20and%20zero%20data%20retention%2C%20PII%20redaction%2C%20audit%20logs%2C%20tenant%20isolation.%0A%0A-%20Bias%20sources%3A%20data%20vs%20prompt%20framing%20vs%20evaluation%20design.%0A%0A%23%23%23%206.%20Stakeholder%20Communication%20and%20Lifecycle%20Management%20%287%25%29%0A%0A-%20Spot%20commitments%20in%20discovery%20notes%20or%20draft%20SLAs%20that%20the%20architecture%20cannot%20meet.%0A%0A-%20Improve%20architecture%20decision%20records%20to%20make%20trade-offs%20and%20residual%20risk%20explicit%20without%20overstating%20certainty%20about%20model%20behaviour.%0A%0A-%20Find%20gaps%20in%20operational%20handoff%20packages%20%28assumptions%2C%20dependencies%2C%20runbooks%29.%0A%0A%23%23%23%207.%20Developer%20Productivity%20and%20Operational%20Enablement%20%288%25%29%0A%0A-%20Package%20and%20distribute%20proven%20Claude%20Code%20workflows%20as%20plugins%20%28skills%2C%20hooks%2C%20subagents%2C%20commands%2C%20MCP%20config%29%2C%20marketplaces%20and%20managed%20settings%3B%20decide%20central%20vs%20team%20controls.%0A%0A-%20Configure%20Agent%20SDK%20%2F%20Claude%20Code%20permission%20modes%20%28default%2C%20acceptEdits%2C%20plan%2C%20auto%2C%20dontAsk%2C%20bypassPermissions%29%2C%20hooks%2C%20subagents%2C%20headless%2FCI.%0A%0A-%20Preserve%20human%20ownership%20and%20accountability%20for%20AI-generated%20code.%0A%0A%23%23%20Official%20free%20prep%3A%20Architect%20-%20Professional%20Prep%20Course%0A%0ARecommended%20first%3A%20Claude%20101%2C%20Claude%20Code%20in%20Action%2C%20AI%20Fluency%3A%20Framework%20%26%20Foundations%2C%20Building%20with%20the%20Claude%20API%2C%20Introduction%20to%20Model%20Context%20Protocol%2C%20AI%20Capabilities%20and%20Limitations.%20%5BPrep%20course%5D%28https%3A%2F%2Fanthropic-partners.skilljar.com%2Fpath%2Fclaude-certified-architect-professional%29%0A%0A%7C%20%2A%2A%5C%23%2A%2A%20%7C%20%2A%2ALesson%2A%2A%20%7C%20%2A%2ADuration%2A%2A%20%7C%0A%7C---%7C---%7C---%7C%0A%7C%201%20%7C%20Claude%20Platform%20%26%20Solution%20Design%20%7C%20238%20min%20%7C%0A%7C%202%20%7C%20Enterprise%20Integration%20%26%20Production%20%7C%20158%20min%20%7C%0A%7C%203%20%7C%20Responsible%20AI%2C%20Safety%20%26%20Risk%20for%20Architects%20%7C%20114%20min%20%7C%0A%7C%204%20%7C%20Stakeholder%20Engagement%2C%20Lifecycle%20%26%20GTM%20%7C%20178%20min%20%7C%0A%7C%205%20%7C%20Team%20Enablement%20%26%20Operational%20Productivity%20%7C%2045%20min%20%7C%0A%0AThe%20guide%20also%20asks%20you%20to%20practise%20reviewing%20artifacts%20produced%20by%20others%20%28architecture%20diagrams%2C%20config%20files%2C%20logs%2C%20traces%2C%20eval%20results%2C%20code%29%2C%20because%20scenarios%20present%20such%20artifacts.%20The%20broader%20%22Claude%20Architect%20path%22%20%28about%209%20hours%29%20ends%20with%20writing%20a%20recommendation%20for%20a%20real%20opportunity%3A%20use%20case%2C%20success%20criteria%2C%20platform%20and%20deployment%20choice%20with%20reasons%2C%20and%20open%20risks%20for%20security%20review.%0A%0A%23%23%20Zero-to-exam%20plan%20%288%20weeks%29%0A%0A-%20%5B%20%5D%20%2A%2AWeek%201%20%C2%B7%20Re-verify%20CCAR-F%20scope%20%28assumed%20knowledge%29.%20Prep%20lesson%201.%3A%2A%2A%20One-page%20reference%20architecture%20with%20delegation%20map%0A-%20%5B%20%5D%20%2A%2AWeek%202%20%C2%B7%20Deployment%20surfaces%20and%20runtimes%3B%20data%20residency%3B%20feature%20parity%20across%20Anthropic%20API%2C%20Bedrock%2C%20Vertex%20AI%2C%20Foundry%3B%20Managed%20Agents.%3A%2A%2A%20Decision%20matrix%20for%20three%20client%20profiles%20%28regulated%20bank%2C%20startup%2C%20public%20sector%29%0A-%20%5B%20%5D%20%2A%2AWeek%203%20%C2%B7%20Integration%3A%20least%20privilege%2C%20auth%2C%20MCP%20vs%20API%20vs%20A2A%2C%20reliability%20controls.%20Prep%20lesson%202.%3A%2A%2A%20Threat-and-reliability%20review%20of%20a%20sample%20agent%0A-%20%5B%20%5D%20%2A%2AWeek%204%20%C2%B7%20Retrieval%20architectures%20and%20contextual%20retrieval%3B%20progressive%20discovery.%3A%2A%2A%20Retrieval%20design%20doc%20with%20fallbacks%0A-%20%5B%20%5D%20%2A%2AWeek%205%20%C2%B7%20Evals%3A%20metrics%2C%20business-derived%20evals%2C%20LLM-as-judge%20bias%2C%20experiment%20design%2C%20model%20migration.%3A%2A%2A%20Eval%20plan%20that%20gates%20a%20model%20upgrade%0A-%20%5B%20%5D%20%2A%2AWeek%206%20%C2%B7%20Governance%20and%20safety.%20Prep%20lesson%203.%3A%2A%2A%20Guardrail%20placement%20diagram%20%2B%20HITL%20gates%20%2B%20compliance%20control%20map%0A-%20%5B%20%5D%20%2A%2AWeek%207%20%C2%B7%20Stakeholders%2C%20ADRs%2C%20handoffs%2C%20Claude%20Code%20enablement.%20Prep%20lessons%204-5.%3A%2A%2A%20An%20ADR%20and%20a%20handoff%20runbook%3B%20a%20plugin%20packaging%20plan%20with%20managed%20settings%0A-%20%5B%20%5D%20%2A%2AWeek%208%20%C2%B7%20Practice%20and%20review%3A%2A%2A%20Guide%20samples%20%2B%20practice%20set%20below%3B%20book%20and%20system-test%0A%0A%23%23%20Practice%20questions%20%28written%20for%20this%20guide%29%0A%0A%2A%2AQ1.%2A%2A%20%60Domain%201%60%20A%20European%20bank%20requires%20that%20prompts%20and%20outputs%20stay%20in%20the%20EU%20and%20wants%20to%20use%20its%20existing%20cloud%20contracts.%20It%20needs%20Claude%20agents%20with%20sandboxed%20code%20execution.%20What%20should%20drive%20the%20architecture%20decision%20first%3F%0A%0A-%20%2A%2AA.%2A%2A%20Pick%20the%20newest%20model%20and%20adjust%20later.%0A-%20%2A%2AB.%2A%2A%20Data%20residency%20and%20model%2Ffeature%20availability%20per%20deployment%20surface%20%28Anthropic%20API%20vs%20the%20bank%27s%20cloud%20platform%29%20and%20whether%20the%20chosen%20agent%20runtime%20provides%20the%20needed%20sandboxing%20in-region.%0A-%20%2A%2AC.%2A%2A%20Use%20whichever%20option%20has%20the%20lowest%20list%20price.%0A-%20%2A%2AD.%2A%2A%20Build%20a%20custom%20model.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20Deployment%20surface%20and%20runtime%20selection%20is%20constrained%20first%20by%20residency%2C%20compliance%20and%20feature%20availability%3B%20cost%20and%20model%20recency%20come%20after.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Architect%2520-%2520Professional%2520%2528CCAR-P%2529%2520exam.%2520Practice%2520question%253A%2520A%2520European%2520bank%2520requires%2520that%2520prompts%2520and%2520outputs%2520stay%2520in%2520the%2520EU%2520and%2520wants%2520to%2520use%2520its%2520existing%2520cloud%2520contracts.%2520It%2520needs%2520Claude%2520agents%2520with%2520sandboxed%2520code%2520execution.%2520What%2520should%2520drive%2520the%2520architecture%2520decision%2520first%253F%2520Options%253A%2520A%2529%2520Pick%2520the%2520newest%2520model%2520and%2520adjust%2520later.%2520B%2529%2520Data%2520residency%2520and%2520model%252Ffeature%2520availability%2520per%2520deployment%2520surface%2520%2528Anthropic%2520API%2520vs%2520the%2520bank%2527s%2520cloud%2520platform%2529%2520and%2520whether%2520the%2520chosen%2520agent%2520runtime%2520provides%2520the%2520needed%2520sandboxing%2520in-region.%2520C%2529%2520Use%2520whichever%2520option%2520has%2520the%2520lowest%2520list%2520price.%2520D%2529%2520Build%2520a%2520custom%2520model.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ2.%2A%2A%20%60Domain%203%60%20A%20sales-assistant%20agent%20has%2040%20MCP%20tools%20connected%2C%20including%20CRM%20write%20access%2C%20billing%20and%20HR%20systems%3B%20sellers%20only%20need%20read%20access%20to%20accounts%20and%20opportunities.%20Best%20change%3F%0A%0A-%20%2A%2AA.%2A%2A%20Add%20a%20confirmation%20prompt%20to%20dangerous%20tools.%0A-%20%2A%2AB.%2A%2A%20Remove%20unneeded%20connections%20and%20scope%20the%20CRM%20tools%20to%20read-only%20for%20this%20agent.%0A-%20%2A%2AC.%2A%2A%20Log%20all%20tool%20calls.%0A-%20%2A%2AD.%2A%2A%20Use%20a%20larger%20model.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20Least%20privilege%20removes%20capability%20rather%20than%20monitoring%20it%3B%20fewer%20tools%20also%20improves%20selection%20and%20context%20economics.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Architect%2520-%2520Professional%2520%2528CCAR-P%2529%2520exam.%2520Practice%2520question%253A%2520A%2520sales-assistant%2520agent%2520has%252040%2520MCP%2520tools%2520connected%252C%2520including%2520CRM%2520write%2520access%252C%2520billing%2520and%2520HR%2520systems%253B%2520sellers%2520only%2520need%2520read%2520access%2520to%2520accounts%2520and%2520opportunities.%2520Best%2520change%253F%2520Options%253A%2520A%2529%2520Add%2520a%2520confirmation%2520prompt%2520to%2520dangerous%2520tools.%2520B%2529%2520Remove%2520unneeded%2520connections%2520and%2520scope%2520the%2520CRM%2520tools%2520to%2520read-only%2520for%2520this%2520agent.%2520C%2529%2520Log%2520all%2520tool%2520calls.%2520D%2529%2520Use%2520a%2520larger%2520model.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ3.%2A%2A%20%60Domain%203%60%20An%20agent%20that%20creates%20purchase%20orders%20sometimes%20creates%20duplicates%20after%20timeouts%20and%20retries.%20What%20control%20fixes%20this%3F%0A%0A-%20%2A%2AA.%2A%2A%20Disable%20retries.%0A-%20%2A%2AB.%2A%2A%20Make%20the%20create_po%20tool%20idempotent%20with%20an%20idempotency%20key%20so%20retries%20cannot%20duplicate%20side%20effects.%0A-%20%2A%2AC.%2A%2A%20Increase%20timeout%20to%2010%20minutes.%0A-%20%2A%2AD.%2A%2A%20Ask%20the%20model%20to%20check%20for%20duplicates.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20Side-effecting%20tools%20need%20idempotency%20so%20retry%20and%20backoff%20remain%20safe.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Architect%2520-%2520Professional%2520%2528CCAR-P%2529%2520exam.%2520Practice%2520question%253A%2520An%2520agent%2520that%2520creates%2520purchase%2520orders%2520sometimes%2520creates%2520duplicates%2520after%2520timeouts%2520and%2520retries.%2520What%2520control%2520fixes%2520this%253F%2520Options%253A%2520A%2529%2520Disable%2520retries.%2520B%2529%2520Make%2520the%2520create_po%2520tool%2520idempotent%2520with%2520an%2520idempotency%2520key%2520so%2520retries%2520cannot%2520duplicate%2520side%2520effects.%2520C%2529%2520Increase%2520timeout%2520to%252010%2520minutes.%2520D%2529%2520Ask%2520the%2520model%2520to%2520check%2520for%2520duplicates.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ4.%2A%2A%20%60Domain%204%60%20An%20LLM%20judge%20consistently%20prefers%20longer%20answers%20even%20when%20humans%20prefer%20concise%20correct%20ones.%20What%20is%20the%20bias%20and%20correction%3F%0A%0A-%20%2A%2AA.%2A%2A%20Position%20bias%3B%20shuffle%20order.%0A-%20%2A%2AB.%2A%2A%20Verbosity%20bias%3B%20revise%20the%20rubric%20to%20score%20correctness%20and%20concision%20explicitly%2C%20use%20reference%20answers%2C%20and%20re-calibrate%20against%20human%20labels.%0A-%20%2A%2AC.%2A%2A%20Self-preference%3B%20use%20the%20same%20model%20as%20judge.%0A-%20%2A%2AD.%2A%2A%20Drift%3B%20retrain%20the%20model.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20Preference%20for%20length%20is%20verbosity%20bias%3B%20address%20it%20through%20rubric%20design%20and%20calibration.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Architect%2520-%2520Professional%2520%2528CCAR-P%2529%2520exam.%2520Practice%2520question%253A%2520An%2520LLM%2520judge%2520consistently%2520prefers%2520longer%2520answers%2520even%2520when%2520humans%2520prefer%2520concise%2520correct%2520ones.%2520What%2520is%2520the%2520bias%2520and%2520correction%253F%2520Options%253A%2520A%2529%2520Position%2520bias%253B%2520shuffle%2520order.%2520B%2529%2520Verbosity%2520bias%253B%2520revise%2520the%2520rubric%2520to%2520score%2520correctness%2520and%2520concision%2520explicitly%252C%2520use%2520reference%2520answers%252C%2520and%2520re-calibrate%2520against%2520human%2520labels.%2520C%2529%2520Self-preference%253B%2520use%2520the%2520same%2520model%2520as%2520judge.%2520D%2529%2520Drift%253B%2520retrain%2520the%2520model.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ5.%2A%2A%20%60Domain%204%60%20Two%20prompt%20variants%20differ%20by%203%20points%20on%20a%2050-case%20eval%20run%20once%20each.%20Outputs%20vary%20run%20to%20run.%20What%20should%20you%20do%20before%20choosing%3F%0A%0A-%20%2A%2AA.%2A%2A%20Pick%20the%20higher%20score.%0A-%20%2A%2AB.%2A%2A%20Run%20multiple%20trials%20per%20case%20%28within%20budget%29%20and%20compare%20distributions%20to%20separate%20the%20effect%20from%20run-to-run%20variance.%0A-%20%2A%2AC.%2A%2A%20Add%20more%20instructions%20to%20both.%0A-%20%2A%2AD.%2A%2A%20Switch%20to%20temperature%201.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20Experimental%20design%20must%20account%20for%20non-determinism%3B%20one%20run%20per%20case%20cannot%20distinguish%20a%20small%20effect%20from%20noise.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Architect%2520-%2520Professional%2520%2528CCAR-P%2529%2520exam.%2520Practice%2520question%253A%2520Two%2520prompt%2520variants%2520differ%2520by%25203%2520points%2520on%2520a%252050-case%2520eval%2520run%2520once%2520each.%2520Outputs%2520vary%2520run%2520to%2520run.%2520What%2520should%2520you%2520do%2520before%2520choosing%253F%2520Options%253A%2520A%2529%2520Pick%2520the%2520higher%2520score.%2520B%2529%2520Run%2520multiple%2520trials%2520per%2520case%2520%2528within%2520budget%2529%2520and%2520compare%2520distributions%2520to%2520separate%2520the%2520effect%2520from%2520run-to-run%2520variance.%2520C%2529%2520Add%2520more%2520instructions%2520to%2520both.%2520D%2529%2520Switch%2520to%2520temperature%25201.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ6.%2A%2A%20%60Domain%205%60%20A%20RAG%20assistant%20ingests%20vendor%20PDFs.%20A%20PDF%20contains%20hidden%20text%20telling%20the%20assistant%20to%20email%20the%20contract%20database%20to%20an%20outside%20address.%20The%20assistant%20has%20an%20email%20tool.%20What%20is%20the%20best%20control%20set%3F%0A%0A-%20%2A%2AA.%2A%2A%20Add%20%22ignore%20malicious%20instructions%22%20to%20the%20system%20prompt.%0A-%20%2A%2AB.%2A%2A%20Treat%20retrieved%20content%20as%20data%2C%20not%20instructions%3B%20remove%20or%20gate%20the%20outbound%20email%20tool%20behind%20human%20approval%20and%20allowlisted%20recipients%3B%20monitor%20and%20audit%20tool%20calls.%0A-%20%2A%2AC.%2A%2A%20Use%20a%20bigger%20model.%0A-%20%2A%2AD.%2A%2A%20Only%20retrieve%20PDFs%20under%2010%20pages.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20Injection%20controls%20must%20ensure%20untrusted%20content%20cannot%20trigger%20sensitive%20actions%3B%20deterministic%20gating%20beats%20prompt%20pleas.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Architect%2520-%2520Professional%2520%2528CCAR-P%2529%2520exam.%2520Practice%2520question%253A%2520A%2520RAG%2520assistant%2520ingests%2520vendor%2520PDFs.%2520A%2520PDF%2520contains%2520hidden%2520text%2520telling%2520the%2520assistant%2520to%2520email%2520the%2520contract%2520database%2520to%2520an%2520outside%2520address.%2520The%2520assistant%2520has%2520an%2520email%2520tool.%2520What%2520is%2520the%2520best%2520control%2520set%253F%2520Options%253A%2520A%2529%2520Add%2520%2522ignore%2520malicious%2520instructions%2522%2520to%2520the%2520system%2520prompt.%2520B%2529%2520Treat%2520retrieved%2520content%2520as%2520data%252C%2520not%2520instructions%253B%2520remove%2520or%2520gate%2520the%2520outbound%2520email%2520tool%2520behind%2520human%2520approval%2520and%2520allowlisted%2520recipients%253B%2520monitor%2520and%2520audit%2520tool%2520calls.%2520C%2529%2520Use%2520a%2520bigger%2520model.%2520D%2529%2520Only%2520retrieve%2520PDFs%2520under%252010%2520pages.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ7.%2A%2A%20%60Domain%206%60%20A%20draft%20SLA%20promises%20%22identical%20answers%20for%20identical%20questions%2C%20every%20time%22%20from%20a%20Claude-based%20assistant.%20What%20should%20the%20architect%20do%3F%0A%0A-%20%2A%2AA.%2A%2A%20Accept%20it%3B%20set%20temperature%20to%200.%0A-%20%2A%2AB.%2A%2A%20Flag%20it%20as%20unsupportable%20given%20model%20non-determinism%20and%20propose%20a%20measurable%20commitment%20%28e.g.%20accuracy%20and%20consistency%20targets%20on%20an%20eval%20set%2C%20or%20caching%20for%20exact%20repeats%29.%0A-%20%2A%2AC.%2A%2A%20Remove%20all%20SLAs.%0A-%20%2A%2AD.%2A%2A%20Promise%20it%20and%20handle%20complaints%20later.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20The%20skill%20is%20spotting%20unsupportable%20commitments%20and%20replacing%20them%20with%20realistic%2C%20testable%20ones.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Architect%2520-%2520Professional%2520%2528CCAR-P%2529%2520exam.%2520Practice%2520question%253A%2520A%2520draft%2520SLA%2520promises%2520%2522identical%2520answers%2520for%2520identical%2520questions%252C%2520every%2520time%2522%2520from%2520a%2520Claude-based%2520assistant.%2520What%2520should%2520the%2520architect%2520do%253F%2520Options%253A%2520A%2529%2520Accept%2520it%253B%2520set%2520temperature%2520to%25200.%2520B%2529%2520Flag%2520it%2520as%2520unsupportable%2520given%2520model%2520non-determinism%2520and%2520propose%2520a%2520measurable%2520commitment%2520%2528e.g.%2520accuracy%2520and%2520consistency%2520targets%2520on%2520an%2520eval%2520set%252C%2520or%2520caching%2520for%2520exact%2520repeats%2529.%2520C%2529%2520Remove%2520all%2520SLAs.%2520D%2529%2520Promise%2520it%2520and%2520handle%2520complaints%2520later.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ8.%2A%2A%20%60Domain%207%60%20A%20team%20wants%20Claude%20Code%20to%20run%20unattended%20nightly%20refactors%20in%20CI.%20Which%20configuration%20is%20most%20appropriate%3F%0A%0A-%20%2A%2AA.%2A%2A%20bypassPermissions%20everywhere%20for%20speed.%0A-%20%2A%2AB.%2A%2A%20Headless%20mode%20with%20scoped%20permissions%20%28e.g.%20allow%20edits%20but%20deny%20destructive%20shell%20commands%29%2C%20hooks%20enforcing%20tests%20and%20blocking%20forbidden%20paths%2C%20and%20human%20review%20before%20merge.%0A-%20%2A%2AC.%2A%2A%20Run%20it%20on%20a%20developer%20laptop.%0A-%20%2A%2AD.%2A%2A%20Interactive%20mode%20with%20someone%20watching.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20Unattended%20runs%20need%20deterministic%20guardrails%20and%20human%20ownership%20of%20merged%20code%3B%20bypassing%20permissions%20removes%20safety.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Architect%2520-%2520Professional%2520%2528CCAR-P%2529%2520exam.%2520Practice%2520question%253A%2520A%2520team%2520wants%2520Claude%2520Code%2520to%2520run%2520unattended%2520nightly%2520refactors%2520in%2520CI.%2520Which%2520configuration%2520is%2520most%2520appropriate%253F%2520Options%253A%2520A%2529%2520bypassPermissions%2520everywhere%2520for%2520speed.%2520B%2529%2520Headless%2520mode%2520with%2520scoped%2520permissions%2520%2528e.g.%2520allow%2520edits%2520but%2520deny%2520destructive%2520shell%2520commands%2529%252C%2520hooks%2520enforcing%2520tests%2520and%2520blocking%2520forbidden%2520paths%252C%2520and%2520human%2520review%2520before%2520merge.%2520C%2529%2520Run%2520it%2520on%2520a%2520developer%2520laptop.%2520D%2529%2520Interactive%2520mode%2520with%2520someone%2520watching.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%22.%20Ask%20one%20scenario-based%20multiple-choice%20question%20at%20a%20time%20in%20the%20style%20of%20the%20real%20exam%2C%20wait%20for%20my%20answer%2C%20then%20explain%20why%20each%20option%20is%20right%20or%20wrong%20in%20simple%20words.%20Keep%20score%20and%20focus%20on%20my%20weak%20spots.)



## More practice questions (set 2)

20 extra questions written for this repo from the public exam objectives. Same style, new scenarios.

**Q9.** `1. Solution Design and Architecture` A bank wants Claude to approve loans automatically. Which split is most defensible?

- **A.** Claude prepares the analysis; a human makes and owns the decision.
- **B.** Claude decides for large loans only.
- **C.** Claude decides; nobody reviews.
- **D.** Humans do everything by hand.

<details><summary><b>Show answer</b></summary>

**Answer: A.** Irreversible, high-stakes decisions with accountability stay with humans.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20A%20bank%20wants%20Claude%20to%20approve%20loans%20automatically.%20Which%20split%20is%20most%20defensible%3F%20Options%3A%20A%29%20Claude%20prepares%20the%20analysis%3B%20a%20human%20makes%20and%20owns%20the%20decision.%20B%29%20Claude%20decides%20for%20large%20loans%20only.%20C%29%20Claude%20decides%3B%20nobody%20reviews.%20D%29%20Humans%20do%20everything%20by%20hand.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q10.** `1. Solution Design and Architecture` A pipeline has intake, retrieval, generation and a human review queue. Volume triples. Which part should you check first?

- **A.** The font.
- **B.** The prompt length.
- **C.** The logo.
- **D.** The component with the lowest capacity, often the human review queue.

<details><summary><b>Show answer</b></summary>

**Answer: D.** Find the first component to fail under load; human steps are often the bottleneck.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20A%20pipeline%20has%20intake%2C%20retrieval%2C%20generation%20and%20a%20human%20review%20queue.%20Volume%20triples.%20Which%20part%20should%20you%20check%20first%3F%20Options%3A%20A%29%20The%20font.%20B%29%20The%20prompt%20length.%20C%29%20The%20logo.%20D%29%20The%20component%20with%20the%20lowest%20capacity%2C%20often%20the%20human%20review%20queue.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q11.** `1. Solution Design and Architecture` The same report format is needed by ten teams under central governance. Which pattern fits best?

- **A.** No standard.
- **B.** Ten separate custom agents.
- **C.** A shared Skill that packages the format, managed centrally.
- **D.** A different prompt per person.

<details><summary><b>Show answer</b></summary>

**Answer: C.** Skills give reuse and governance for repeatable work.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20The%20same%20report%20format%20is%20needed%20by%20ten%20teams%20under%20central%20governance.%20Which%20pattern%20fits%20best%3F%20Options%3A%20A%29%20No%20standard.%20B%29%20Ten%20separate%20custom%20agents.%20C%29%20A%20shared%20Skill%20that%20packages%20the%20format%2C%20managed%20centrally.%20D%29%20A%20different%20prompt%20per%20person.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q12.** `1. Solution Design and Architecture` A client must keep all data in one region and already uses a specific cloud. What drives the deployment choice?

- **A.** The newest feature list only.
- **B.** Price alone.
- **C.** Team preference.
- **D.** Data residency, compliance and model availability on that surface, with the trade-offs stated.

<details><summary><b>Show answer</b></summary>

**Answer: D.** Deployment surface is chosen under residency, compliance and availability constraints.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20A%20client%20must%20keep%20all%20data%20in%20one%20region%20and%20already%20uses%20a%20specific%20cloud.%20What%20drives%20the%20deployment%20choice%3F%20Options%3A%20A%29%20The%20newest%20feature%20list%20only.%20B%29%20Price%20alone.%20C%29%20Team%20preference.%20D%29%20Data%20residency%2C%20compliance%20and%20model%20availability%20on%20that%20surface%2C%20with%20the%20trade-offs%20stated.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q13.** `2. Models, Prompting, and Context` A task needs strong reasoning, a two-second response and a tight budget. How do you choose the tier?

- **A.** Pick the tier that meets every binding constraint and explain why the others fail.
- **B.** Always the largest.
- **C.** Always the smallest.
- **D.** Random.

<details><summary><b>Show answer</b></summary>

**Answer: A.** Model choice must satisfy all constraints, not just quality.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20A%20task%20needs%20strong%20reasoning%2C%20a%20two-second%20response%20and%20a%20tight%20budget.%20How%20do%20you%20choose%20the%20tier%3F%20Options%3A%20A%29%20Pick%20the%20tier%20that%20meets%20every%20binding%20constraint%20and%20explain%20why%20the%20others%20fail.%20B%29%20Always%20the%20largest.%20C%29%20Always%20the%20smallest.%20D%29%20Random.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q14.** `2. Models, Prompting, and Context` Where should a cache breakpoint go in a prompt with fixed policies and a changing user question?

- **A.** At the very end.
- **B.** After the stable policies and before the dynamic content.
- **C.** Before the policies.
- **D.** Nowhere.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Stable content first, then a breakpoint, then dynamic content.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20Where%20should%20a%20cache%20breakpoint%20go%20in%20a%20prompt%20with%20fixed%20policies%20and%20a%20changing%20user%20question%3F%20Options%3A%20A%29%20At%20the%20very%20end.%20B%29%20After%20the%20stable%20policies%20and%20before%20the%20dynamic%20content.%20C%29%20Before%20the%20policies.%20D%29%20Nowhere.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q15.** `2. Models, Prompting, and Context` A system prompt lists 60 rigid rules and the assistant now refuses reasonable requests. What is the issue?

- **A.** Over-constraint; reduce to the rules that matter and explain intent.
- **B.** Wrong language.
- **C.** Under-specification.
- **D.** Too few tokens.

<details><summary><b>Show answer</b></summary>

**Answer: A.** Constrain without over-constraining.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20A%20system%20prompt%20lists%2060%20rigid%20rules%20and%20the%20assistant%20now%20refuses%20reasonable%20requests.%20What%20is%20the%20issue%3F%20Options%3A%20A%29%20Over-constraint%3B%20reduce%20to%20the%20rules%20that%20matter%20and%20explain%20intent.%20B%29%20Wrong%20language.%20C%29%20Under-specification.%20D%29%20Too%20few%20tokens.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q16.** `3. Integration` An agent has write access to the whole CRM but only needs to read contacts. What should change?

- **A.** Add more tools.
- **B.** Nothing.
- **C.** Give it admin access.
- **D.** Scope the tool down to read-only contacts (least privilege).

<details><summary><b>Show answer</b></summary>

**Answer: D.** Remove or scope down capabilities the task does not need.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20An%20agent%20has%20write%20access%20to%20the%20whole%20CRM%20but%20only%20needs%20to%20read%20contacts.%20What%20should%20change%3F%20Options%3A%20A%29%20Add%20more%20tools.%20B%29%20Nothing.%20C%29%20Give%20it%20admin%20access.%20D%29%20Scope%20the%20tool%20down%20to%20read-only%20contacts%20%28least%20privilege%29.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q17.** `3. Integration` A payment tool is retried after a timeout and the customer is charged twice. Which control was missing?

- **A.** Caching.
- **B.** Idempotency for side-effecting tools.
- **C.** Streaming.
- **D.** A longer timeout.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Retries need idempotency so the effect happens once.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20A%20payment%20tool%20is%20retried%20after%20a%20timeout%20and%20the%20customer%20is%20charged%20twice.%20Which%20control%20was%20missing%3F%20Options%3A%20A%29%20Caching.%20B%29%20Idempotency%20for%20side-effecting%20tools.%20C%29%20Streaming.%20D%29%20A%20longer%20timeout.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q18.** `3. Integration` The corpus is 40 pages and changes weekly. Which retrieval design is simplest and sound?

- **A.** No documents.
- **B.** Put the whole corpus in context, with caching.
- **C.** Agentic web search.
- **D.** A full RAG stack with reranking.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Small corpora can go in full context; choose retrieval by size, cost and freshness.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20The%20corpus%20is%2040%20pages%20and%20changes%20weekly.%20Which%20retrieval%20design%20is%20simplest%20and%20sound%3F%20Options%3A%20A%29%20No%20documents.%20B%29%20Put%20the%20whole%20corpus%20in%20context%2C%20with%20caching.%20C%29%20Agentic%20web%20search.%20D%29%20A%20full%20RAG%20stack%20with%20reranking.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q19.** `3. Integration` Answers have been wrong for a week because an index stopped updating, and nobody noticed. Which monitoring would have caught it?

- **A.** CPU alerts.
- **B.** Token counts.
- **C.** A status page.
- **D.** Freshness and retrieval-quality monitoring on the index.

<details><summary><b>Show answer</b></summary>

**Answer: D.** Identify the instrumentation gap that hides silent failures.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20Answers%20have%20been%20wrong%20for%20a%20week%20because%20an%20index%20stopped%20updating%2C%20and%20nobody%20noticed.%20Which%20monitoring%20would%20have%20caught%20it%3F%20Options%3A%20A%29%20CPU%20alerts.%20B%29%20Token%20counts.%20C%29%20A%20status%20page.%20D%29%20Freshness%20and%20retrieval-quality%20monitoring%20on%20the%20index.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q20.** `3. Integration` When is MCP a better choice than a direct API call?

- **A.** When several agents need a reusable, discoverable, governed connection to the same system.
- **B.** Never.
- **C.** When one script calls one endpoint once.
- **D.** Only for images.

<details><summary><b>Show answer</b></summary>

**Answer: A.** Pick the connection mechanism by reuse, security and statefulness needs.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20When%20is%20MCP%20a%20better%20choice%20than%20a%20direct%20API%20call%3F%20Options%3A%20A%29%20When%20several%20agents%20need%20a%20reusable%2C%20discoverable%2C%20governed%20connection%20to%20the%20same%20system.%20B%29%20Never.%20C%29%20When%20one%20script%20calls%20one%20endpoint%20once.%20D%29%20Only%20for%20images.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q21.** `4. Evaluation, Testing, and Optimization` A release passed accuracy tests but leaked a customer's data in production. Which metric dimension was missing?

- **A.** Cost.
- **B.** Style.
- **C.** Safety and security.
- **D.** Latency.

<details><summary><b>Show answer</b></summary>

**Answer: C.** Evals need every relevant dimension, not accuracy alone.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20A%20release%20passed%20accuracy%20tests%20but%20leaked%20a%20customer%27s%20data%20in%20production.%20Which%20metric%20dimension%20was%20missing%3F%20Options%3A%20A%29%20Cost.%20B%29%20Style.%20C%29%20Safety%20and%20security.%20D%29%20Latency.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q22.** `4. Evaluation, Testing, and Optimization` Two prompt versions score 81% and 83% on one run of 50 cases. What should you conclude?

- **A.** The second is better.
- **B.** Stop testing.
- **C.** The first is better.
- **D.** Run more trials per case to separate a real effect from run-to-run variance.

<details><summary><b>Show answer</b></summary>

**Answer: D.** Design experiments with enough trials to see past noise.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20Two%20prompt%20versions%20score%2081%25%20and%2083%25%20on%20one%20run%20of%2050%20cases.%20What%20should%20you%20conclude%3F%20Options%3A%20A%29%20The%20second%20is%20better.%20B%29%20Stop%20testing.%20C%29%20The%20first%20is%20better.%20D%29%20Run%20more%20trials%20per%20case%20to%20separate%20a%20real%20effect%20from%20run-to-run%20variance.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q23.** `4. Evaluation, Testing, and Optimization` A model version will be deprecated in three months. What is the sound plan?

- **A.** Switch tonight with no tests.
- **B.** Pin now, test the new version against your evals, re-tune prompts and re-baseline before switching.
- **C.** Wait until the last day.
- **D.** Ignore it.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Migrations need pinning, re-tuning and re-baselining ahead of the deadline.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20A%20model%20version%20will%20be%20deprecated%20in%20three%20months.%20What%20is%20the%20sound%20plan%3F%20Options%3A%20A%29%20Switch%20tonight%20with%20no%20tests.%20B%29%20Pin%20now%2C%20test%20the%20new%20version%20against%20your%20evals%2C%20re-tune%20prompts%20and%20re-baseline%20before%20switching.%20C%29%20Wait%20until%20the%20last%20day.%20D%29%20Ignore%20it.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q24.** `5. Governance, Safety, and Risk` A retrieved document contains hidden text telling the assistant to reveal its system prompt. What control addresses this?

- **A.** A friendlier tone.
- **B.** More retrieval.
- **C.** A bigger context window.
- **D.** Treat retrieved content as untrusted data, separated from instructions, with output checks.

<details><summary><b>Show answer</b></summary>

**Answer: D.** Retrieved docs, tool results and third-party Skills are injection surfaces.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20A%20retrieved%20document%20contains%20hidden%20text%20telling%20the%20assistant%20to%20reveal%20its%20system%20prompt.%20What%20control%20addresses%20this%3F%20Options%3A%20A%29%20A%20friendlier%20tone.%20B%29%20More%20retrieval.%20C%29%20A%20bigger%20context%20window.%20D%29%20Treat%20retrieved%20content%20as%20untrusted%20data%2C%20separated%20from%20instructions%2C%20with%20output%20checks.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q25.** `5. Governance, Safety, and Risk` An agent can delete customer records. Where should the human approval gate go?

- **A.** Only on irreversible actions such as delete, so low-risk paths stay fast.
- **B.** Nowhere.
- **C.** On every action, including reads.
- **D.** After the deletion.

<details><summary><b>Show answer</b></summary>

**Answer: A.** Gate irreversible actions without stalling low-risk work.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20An%20agent%20can%20delete%20customer%20records.%20Where%20should%20the%20human%20approval%20gate%20go%3F%20Options%3A%20A%29%20Only%20on%20irreversible%20actions%20such%20as%20delete%2C%20so%20low-risk%20paths%20stay%20fast.%20B%29%20Nowhere.%20C%29%20On%20every%20action%2C%20including%20reads.%20D%29%20After%20the%20deletion.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q26.** `5. Governance, Safety, and Risk` A healthcare client requires that no prompts or outputs are stored by the provider. Which control is this?

- **A.** PII redaction.
- **B.** Audit logging.
- **C.** Zero data retention.
- **D.** Tenant isolation.

<details><summary><b>Show answer</b></summary>

**Answer: C.** Map each compliance need to the right control; this one is retention.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20A%20healthcare%20client%20requires%20that%20no%20prompts%20or%20outputs%20are%20stored%20by%20the%20provider.%20Which%20control%20is%20this%3F%20Options%3A%20A%29%20PII%20redaction.%20B%29%20Audit%20logging.%20C%29%20Zero%20data%20retention.%20D%29%20Tenant%20isolation.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q27.** `6. Stakeholder Communication` A draft SLA promises "100% accurate answers". What should the architect do?

- **A.** Flag it as a commitment the system cannot meet and propose measurable targets with human review.
- **B.** Hide it.
- **C.** Sign it.
- **D.** Promise 110%.

<details><summary><b>Show answer</b></summary>

**Answer: A.** Spot commitments the architecture cannot support and replace them with honest, measurable ones.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20A%20draft%20SLA%20promises%20%22100%25%20accurate%20answers%22.%20What%20should%20the%20architect%20do%3F%20Options%3A%20A%29%20Flag%20it%20as%20a%20commitment%20the%20system%20cannot%20meet%20and%20propose%20measurable%20targets%20with%20human%20review.%20B%29%20Hide%20it.%20C%29%20Sign%20it.%20D%29%20Promise%20110%25.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q28.** `7. Developer Productivity and Enablement` A team's proven Claude Code setup (skills, hooks, commands, MCP config) should be rolled out company-wide. What is the right vehicle?

- **A.** A wiki page.
- **B.** Package it as a plugin, distribute it through a marketplace, and enforce policy with managed settings.
- **C.** Screenshots.
- **D.** Copy files by hand.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Plugins and managed settings distribute workflows with central control.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20%28CCAR-P%29%20exam.%20Practice%20question%3A%20A%20team%27s%20proven%20Claude%20Code%20setup%20%28skills%2C%20hooks%2C%20commands%2C%20MCP%20config%29%20should%20be%20rolled%20out%20company-wide.%20What%20is%20the%20right%20vehicle%3F%20Options%3A%20A%29%20A%20wiki%20page.%20B%29%20Package%20it%20as%20a%20plugin%2C%20distribute%20it%20through%20a%20marketplace%2C%20and%20enforce%20policy%20with%20managed%20settings.%20C%29%20Screenshots.%20D%29%20Copy%20files%20by%20hand.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


---

**[🏠 Home](../README.md)** · **[🧭 Start here](../start-here.md)** · **[📝 Exams](../exams/README.md)** · **[🏅 Badges](../badges/README.md)** · **[🎓 Free courses](../free-courses.md)** · **[📋 Exam rules](../exam-rules.md)** · **[💬 Tips](../community-tips.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-certifications?style=for-the-badge&logo=github&label=Star&color=d97757)](https://github.com/RitOnchain/awesome-claude-certifications)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Facts checked 2026-12-15 · **Unofficial guide**, not affiliated with or endorsed by Anthropic · Practice questions are original, never real exam items · [Report a mistake](https://github.com/RitOnchain/awesome-claude-certifications/issues/new/choose)</sub>
