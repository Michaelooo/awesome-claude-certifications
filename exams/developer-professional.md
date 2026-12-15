**[🏠 Home](../README.md)** · **[🧭 Start here](../start-here.md)** · **[📝 Exams](../exams/README.md)** · **[🏅 Badges](../badges/README.md)** · **[🎓 Free courses](../free-courses.md)** · **[📋 Exam rules](../exam-rules.md)** · **[💬 Tips](../community-tips.md)**

# Claude Certified Developer - Professional (CCDV-P)

> For senior engineers and SREs who run Claude in production.

[![Be my tutor](https://img.shields.io/badge/Be_my_tutor-d97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Be%20my%20tutor%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20First%20ask%20me%205%20quick%20questions%20to%20find%20my%20level.%20Then%20teach%20me%20one%20exam%20domain%20at%20a%20time%20in%20simple%20words%20with%20real%20work%20examples%2C%20and%20quiz%20me%20after%20each%20one.%20Do%20not%20use%20real%20exam%20questions%3B%20write%20your%20own%20in%20the%20same%20style.) [![Build my study plan](https://img.shields.io/badge/Build_my_study_plan-d97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Build%20me%20a%20week-by-week%20study%20plan%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Ask%20me%20my%20background%2C%20how%20many%20hours%20per%20week%20I%20have%20and%20my%20exam%20date%20first.%20Then%20give%20a%20plan%20with%20free%20Claude%20Academy%20courses%2C%20hands-on%20practice%20tasks%20and%20a%20checkpoint%20for%20each%20week.) [![Give me a mock test](https://img.shields.io/badge/Give_me_a_mock_test-d97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Give%20me%20a%20timed%20mock%20test%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam%3A%2010%20scenario-based%20multiple-choice%20questions%20weighted%20by%20the%20official%20exam%20domains%2C%20one%20at%20a%20time.%20Do%20not%20reveal%20answers%20until%20I%20finish%2C%20then%20score%20me%20by%20domain%20and%20tell%20me%20what%20to%20study%20next.%20Write%20original%20questions%20only.)

| <img src="../assets/img/image3.png" width="255"> | <img src="../assets/img/image18.png" width="255"> |
|---|---|
| Credly badge | Prep path artwork |

<sub>Official visuals for the Developer - Professional certification (the newest of the five, guide v1.0 effective November 2026).</sub>

## At a glance

| **Exam code** | CCDV-P |
|---|---|
| **Level** | Professional (Credly: Intermediate) |
| **Items** | 70 (60 scored, 10 unscored) |
| **Item format** | Scenario-based multiple choice and multiple response |
| **Time** | 120 minutes |
| **Pass mark** | 720 / 1,000 |
| **Fee** | \$175 USD |
| **Prerequisites** | None. Developer - Foundations recommended (its scope is assumed knowledge). |
| **Validity** | 12 months |
| **Partner tier** | Counts toward tier eligibility |
| **Exam guide** | [v1.0, effective Nov 2026 (PDF)](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794947325/Claude_Certified_Developer-Professional_Exam_Guide.pdf) |
| **Free prep** | [Developer - Professional Prep Courses](https://anthropic-partners.skilljar.com/path/claude-certified-developer-professional) (8 domain courses) |
| **Launch date** | Not published by Anthropic. Guide dated Nov 2026; Pearson's page listed it from its 24 Nov 2026 update; candidates reported booking it in November 2026 (third-party report). |

## Who it is for

Engineers who **operate** Claude systems in production and are accountable for uptime and quality SLOs, incidents, spend across apps and tenants, adversarial hardening, and increasingly fleets of coding agents: senior and staff engineers, platform engineers and SREs, solutions engineers. The guide expects you to have deployed at least one tool-using agent in production (not just a chatbot), to work daily with the Messages API, Agent SDK, Claude Managed Agents, Claude Code and MCP, and to know observability stacks, CI/CD eval gates and multi-tenant quota/isolation.

## Blueprint

| **\#** | **Domain** | **Weight** | **Approx. items** |
|---|---|---|---|
| 1 | Advanced Agent Architecture and Orchestration | 17% | 10 |
| 2 | Production Integration, Reliability, and Knowledge Grounding | 20% | 12 |
| 3 | Observability and Production Monitoring | 12% | 7 |
| 4 | Advanced Debugging and Incident Response | 10% | 6 |
| 5 | Evaluation Engineering and Quality Assurance | 12% | 7 |
| 6 | Cost and Latency Optimization at Scale | 8% | 5 |
| 7 | Runtime Guardrails and Production Security | 11% | 7 |
| 8 | Agent Fleet Operations for Software Delivery | 10% | 6 |

## Domain-by-domain study notes

### 1. Advanced Agent Architecture and Orchestration (17%)

- Supervisor/worker hierarchies, parallel subagent dispatch, delegation and context-isolation boundaries, inter-agent communication, approval flows.

- Durable execution: session persistence, checkpointing, resumability, memory architecture that survives restarts and model upgrades.

- Evolving architecture from production evidence (workflow \<-\> agent), choosing harness/framework standards.

- Context policy near limits: compaction and context editing, persistent memory, cache-safe mid-conversation instruction changes, keeping big tool catalogs out of context (tool search / progressive discovery).

### 2. Production Integration, Reliability, and Knowledge Grounding (20%)

- Retry/backoff, circuit breakers, graceful degradation, cross-model/region/platform fallback that distinguishes rate limits vs safety refusals vs context-window stops, respecting per-platform feature parity.

- Rate-limit strategy, queueing and backpressure, batch pipelines, multi-tenant quotas and isolation, capacity planning; identify the binding constraint.

- Production MCP: remote deployment and auth, tool/schema versioning, model migrations tested for breaking behaviour, gateway routing, prompt versioning, progressive rollout and rollback.

- Retrieval at scale: agentic search vs RAG, chunking, embeddings, hybrid search, reranking, contextual retrieval; citations, uncertainty and confidence signals; diagnose retrieval failures by stage.

### 3. Observability and Production Monitoring (12%)

- Distributed traces of agent loops and tool calls (OpenTelemetry), token and cost metrics, cache diagnostics, structured logs, content capture under privacy limits such as zero data retention.

- SLIs/SLOs, alerting and dashboards, quality drift and regressions after model updates, anomalous usage.

- Trace analysis at scale: sampling, aggregation, failure-cohort analysis.

### 4. Advanced Debugging and Incident Response (10%)

- Isolate the origin among model output, harness, tools and data in multi-turn, multi-agent, non-deterministic failures; refusals as a failure class; retrieval-grounding failures.

- Incident triage, mitigation, rollback, communication; turn incidents into regression evals, monitors and postmortems.

### 5. Evaluation Engineering and QA (12%)

- Offline eval systems: golden sets, regression suites, behavioural checks, CI/CD gates, groundedness and retrieval precision, release criteria; guard against contamination, saturation and coverage gaps.

- LLM-as-judge engineering: calibration vs human labels, rubrics, position/verbosity bias, inter-rater reliability, judge drift.

- Online quality: live-traffic sampling, A/B tests, feedback loops, task-matched metrics.

### 6. Cost and Latency Optimization at Scale (8%)

- Fleet cost modelling and forecasting, model routing and cascades, caching strategy and diagnostics, batch vs realtime economics, per-tenant budgets.

- Latency: time-to-first-token vs total latency; streaming, parallel tool calls, cache checkpointing, effort tuning.

### 7. Runtime Guardrails and Production Security (11%)

- Layered guardrails: input/output filters, PII redaction, hook-based policy, destructive-action prevention, sandboxing, approval gates, refusal handling, FP/FN tuning.

- Threat defence: prompt injection, tool and memory poisoning, exfiltration paths, the dangerous combination of private data + untrusted input + external communication; red-teaming; secure MCP config; OWASP Top 10 for LLM Applications and NIST AI RMF (and its Generative AI Profile).

- Identity and secrets: agent identity, workload identity federation instead of static keys, least-privilege tools, audit logs.

### 8. Agent Fleet Operations for Software Delivery (10%)

- Parallel agents on isolated git worktrees, task decomposition, merge/conflict strategy, fleet telemetry.

- AI code review introduced in shadow mode, calibrated against human review before it gates merges.

- Unattended agents: goal-, schedule- or event-driven (e.g. CI incident first responder) with checkpoints, notifications and escalation.

- Org-wide config: managed settings, MCP allowlists, telemetry, gateway routing, governance for sharing prompts, Skills and MCP servers.

## Official free prep: the Developer - Professional prep path

The prep page lists eight domain courses and, for each exam domain, a curated set of Anthropic docs, engineering articles, cookbook notebooks and lessons. [Prep path](https://anthropic-partners.skilljar.com/path/claude-certified-developer-professional)

| **Prep course** | **Duration** |
|---|---|
| Production Integration, Reliability, and Knowledge Grounding | 13 min |
| Advanced Agent Architecture and Orchestration | 109 min |
| Observability and Production Monitoring | 29 min |
| Evaluation Engineering and Quality Assurance | 14 min |
| Runtime Guardrails and Production Security | 79 min |
| Advanced Debugging and Incident Response | 40 min |
| Agent Fleet Operations for Software Delivery | 52 min |
| Cost and Latency Optimization at Scale | (shown on page; not captured) |

Curated reading highlighted on the prep page (search these titles on anthropic.com, claude.com/blog, docs and the Claude Cookbook):

- Reliability: docs on Rate limits, API errors, Streaming messages; Contextual retrieval (Anthropic) and the Claude Cookbook RAG notebooks; docs on Search results, Citations, Reduce hallucinations.

- Architecture: "How we built our multi-agent research system"; Multiagent orchestration docs; "Effective harnesses for long-running agents"; Cookbook "Context engineering: memory, compaction, and tool clearing"; Claude Managed Agents lessons and blog; "Equipping agents with Agent Skills".

- Observability: OpenTelemetry tracing for the Claude API (docs + cookbook); Monitoring Claude Code docs; Agent SDK observability.

- Evals: "Demystifying evals for AI agents"; "Infrastructure noise in agentic coding evals"; Cookbook tool evaluation; "Writing effective tools for AI agents".

- Security: "Securely deploying AI agents" and "Hosting the Agent SDK" docs; "How we contain Claude across products"; "Mitigate jailbreaks and prompt injections"; "CISO's guide to agentic AI"; lessons on hooks as approval gates and permission modes.

- Incidents: "A postmortem of three recent issues"; "An update on Claude Code quality reports"; Troubleshooting tool use docs.

- Fleet ops: Run agents in parallel docs; Cookbook "Orchestrate subagents at scale"; lessons on CI/CD, GitHub Actions and code review, scheduled/headless tasks.

- Cost/latency: Prompt caching docs; "Lessons from building Claude Code: Prompt caching is everything"; Batch processing docs; cost optimisation cookbook; choosing model and effort level.

## Zero-to-exam plan (10 weeks for an engineer who already passed or could pass CCDV-F)

- [ ] **Weeks 1-2 · Architecture + durable state:** Long-running agent with checkpoints, resumable sessions, compaction policy, subagent fan-out
- [ ] **Weeks 3 · Reliability + scale:** Load test with backoff, circuit breaker, fallback model/region; per-tenant quotas and a queue with backpressure
- [ ] **Weeks 4 · Retrieval:** Contextual retrieval + hybrid search + reranking; stage-by-stage retrieval metrics; citations
- [ ] **Weeks 5 · Observability:** OpenTelemetry traces for agent loops and tools; token/cost dashboards; SLOs and alerts; drift check after a model change
- [ ] **Weeks 6 · Evals:** CI eval gate with golden set; calibrated LLM-as-judge; online sampling and an A/B test plan
- [ ] **Weeks 7 · Security:** Threat model a tool-using agent (OWASP LLM Top 10); injection/poisoning red-team cases; workload identity; audit logs
- [ ] **Weeks 8 · Fleet ops:** Parallel coding agents on worktrees; AI code review in shadow mode; scheduled headless agent with escalation; managed settings + MCP allowlist
- [ ] **Weeks 9 · Incidents + cost:** Write a postmortem from a simulated outage and convert it into evals and monitors; model routing/cascade cost model
- [ ] **Weeks 10 · Practice + review:** Guide sample items, practice set below, re-read every skill; book and system-test

## Practice questions (written for this guide)

**Q1.** `Reliability` During a regional capacity event your app sees overloaded errors from the primary deployment. Some requests also end with a safety refusal, and a few hit the context-window limit. Which fallback design is correct?

- **A.** Retry every failure on a different region and model.
- **B.** Back off and fail over overloaded/rate-limited requests to a secondary region or platform with feature parity checks; do not "retry around" refusals; handle context-window stops by trimming or compacting input.
- **C.** Return cached answers for all failures.
- **D.** Increase max_tokens.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Fallback must distinguish failure classes. Refusals are not capacity problems and shouldn't be routed elsewhere to get a different answer; context-limit stops need input changes.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20During%20a%20regional%20capacity%20event%20your%20app%20sees%20overloaded%20errors%20from%20the%20primary%20deployment.%20Some%20requests%20also%20end%20with%20a%20safety%20refusal%2C%20and%20a%20few%20hit%20the%20context-window%20limit.%20Which%20fallback%20design%20is%20correct%3F%20Options%3A%20A%29%20Retry%20every%20failure%20on%20a%20different%20region%20and%20model.%20B%29%20Back%20off%20and%20fail%20over%20overloaded%2Frate-limited%20requests%20to%20a%20secondary%20region%20or%20platform%20with%20feature%20parity%20checks%3B%20do%20not%20%22retry%20around%22%20refusals%3B%20handle%20context-window%20stops%20by%20trimming%20or%20compacting%20input.%20C%29%20Return%20cached%20answers%20for%20all%20failures.%20D%29%20Increase%20max_tokens.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q2.** `Observability` A model upgrade shipped last week. Error rates are flat, but customer complaints about answer quality rose. Which instrumentation gap most likely let this through?

- **A.** Missing CPU metrics.
- **B.** No quality SLI or drift monitoring (e.g. sampled online evals or judge scores) tied to model version.
- **C.** No uptime alert.
- **D.** No log rotation.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Quality regressions are invisible to error-rate metrics. You need quality SLIs and drift monitoring segmented by model version.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20A%20model%20upgrade%20shipped%20last%20week.%20Error%20rates%20are%20flat%2C%20but%20customer%20complaints%20about%20answer%20quality%20rose.%20Which%20instrumentation%20gap%20most%20likely%20let%20this%20through%3F%20Options%3A%20A%29%20Missing%20CPU%20metrics.%20B%29%20No%20quality%20SLI%20or%20drift%20monitoring%20%28e.g.%20sampled%20online%20evals%20or%20judge%20scores%29%20tied%20to%20model%20version.%20C%29%20No%20uptime%20alert.%20D%29%20No%20log%20rotation.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q3.** `Evals` Your CI eval suite has passed 100% for three months while production issues continue. What is the most likely problem?

- **A.** The model is perfect.
- **B.** The suite is saturated or no longer representative (coverage gaps, contamination); refresh it from production failures and add harder cases.
- **C.** CI is too slow.
- **D.** The judge model is too large.

<details><summary><b>Show answer</b></summary>

**Answer: B.** A suite that always passes stops discriminating. Keep it valid by adding cases from incidents and live traffic.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Your%20CI%20eval%20suite%20has%20passed%20100%25%20for%20three%20months%20while%20production%20issues%20continue.%20What%20is%20the%20most%20likely%20problem%3F%20Options%3A%20A%29%20The%20model%20is%20perfect.%20B%29%20The%20suite%20is%20saturated%20or%20no%20longer%20representative%20%28coverage%20gaps%2C%20contamination%29%3B%20refresh%20it%20from%20production%20failures%20and%20add%20harder%20cases.%20C%29%20CI%20is%20too%20slow.%20D%29%20The%20judge%20model%20is%20too%20large.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q4.** `Security` An email-triage agent can read the company inbox, browse links in emails and send replies. Which risk does this combination create, and what is the strongest mitigation?

- **A.** Latency; add caching.
- **B.** Exfiltration via injected instructions (private data + untrusted input + external communication); remove or gate the outbound capability with human approval and restrict link fetching.
- **C.** Cost; use Haiku.
- **D.** Hallucination; add citations.

<details><summary><b>Show answer</b></summary>

**Answer: B.** The trio of private data, untrusted content and an outbound channel is the classic exfiltration path. Break the chain deterministically.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20An%20email-triage%20agent%20can%20read%20the%20company%20inbox%2C%20browse%20links%20in%20emails%20and%20send%20replies.%20Which%20risk%20does%20this%20combination%20create%2C%20and%20what%20is%20the%20strongest%20mitigation%3F%20Options%3A%20A%29%20Latency%3B%20add%20caching.%20B%29%20Exfiltration%20via%20injected%20instructions%20%28private%20data%20%2B%20untrusted%20input%20%2B%20external%20communication%29%3B%20remove%20or%20gate%20the%20outbound%20capability%20with%20human%20approval%20and%20restrict%20link%20fetching.%20C%29%20Cost%3B%20use%20Haiku.%20D%29%20Hallucination%3B%20add%20citations.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q5.** `Fleet ops` Your team wants AI code review to block merges. What rollout is recommended?

- **A.** Turn on blocking immediately for all repos.
- **B.** Run it in shadow mode, compare its findings with human reviewers, calibrate criteria, then gate merges once agreement is acceptable.
- **C.** Let developers choose to ignore it.
- **D.** Only use it on weekends.

<details><summary><b>Show answer</b></summary>

**Answer: B.** The blueprint names shadow mode and calibration against human review before merge gating.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Your%20team%20wants%20AI%20code%20review%20to%20block%20merges.%20What%20rollout%20is%20recommended%3F%20Options%3A%20A%29%20Turn%20on%20blocking%20immediately%20for%20all%20repos.%20B%29%20Run%20it%20in%20shadow%20mode%2C%20compare%20its%20findings%20with%20human%20reviewers%2C%20calibrate%20criteria%2C%20then%20gate%20merges%20once%20agreement%20is%20acceptable.%20C%29%20Let%20developers%20choose%20to%20ignore%20it.%20D%29%20Only%20use%20it%20on%20weekends.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q6.** `Cost` Analysis shows 70% of spend comes from a few long agent sessions with cache hit rates under 10%. What should you check first?

- **A.** Switch every request to the cheapest model.
- **B.** Whether something early in the prompt (timestamps, reordered tools, changing instructions) is invalidating the cache prefix; restructure so stable content precedes dynamic content.
- **C.** Raise rate limits.
- **D.** Turn off streaming.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Low cache hits on long sessions usually mean a prefix that changes every turn. Fix the ordering before downgrading models.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Analysis%20shows%2070%25%20of%20spend%20comes%20from%20a%20few%20long%20agent%20sessions%20with%20cache%20hit%20rates%20under%2010%25.%20What%20should%20you%20check%20first%3F%20Options%3A%20A%29%20Switch%20every%20request%20to%20the%20cheapest%20model.%20B%29%20Whether%20something%20early%20in%20the%20prompt%20%28timestamps%2C%20reordered%20tools%2C%20changing%20instructions%29%20is%20invalidating%20the%20cache%20prefix%3B%20restructure%20so%20stable%20content%20precedes%20dynamic%20content.%20C%29%20Raise%20rate%20limits.%20D%29%20Turn%20off%20streaming.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q7.** `Incidents` After rolling back a bad prompt version that caused wrong refunds, what is the most valuable follow-up?

- **A.** Close the ticket.
- **B.** Write a blameless postmortem and add the failing cases to the regression suite and a monitor so the same failure is caught pre-release next time.
- **C.** Ban prompt changes.
- **D.** Switch providers.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Incident learning loops convert failures into evals and monitoring coverage.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20After%20rolling%20back%20a%20bad%20prompt%20version%20that%20caused%20wrong%20refunds%2C%20what%20is%20the%20most%20valuable%20follow-up%3F%20Options%3A%20A%29%20Close%20the%20ticket.%20B%29%20Write%20a%20blameless%20postmortem%20and%20add%20the%20failing%20cases%20to%20the%20regression%20suite%20and%20a%20monitor%20so%20the%20same%20failure%20is%20caught%20pre-release%20next%20time.%20C%29%20Ban%20prompt%20changes.%20D%29%20Switch%20providers.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q8.** `Architecture` A research agent must run for hours and survive pod restarts. What is essential?

- **A.** A bigger context window.
- **B.** Checkpointing of agent state and tool progress to durable storage with resumable sessions and idempotent tools.
- **C.** More subagents.
- **D.** A higher temperature.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Durable execution needs checkpoints, resumability and idempotency so restarts do not repeat side effects.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20A%20research%20agent%20must%20run%20for%20hours%20and%20survive%20pod%20restarts.%20What%20is%20essential%3F%20Options%3A%20A%29%20A%20bigger%20context%20window.%20B%29%20Checkpointing%20of%20agent%20state%20and%20tool%20progress%20to%20durable%20storage%20with%20resumable%20sessions%20and%20idempotent%20tools.%20C%29%20More%20subagents.%20D%29%20A%20higher%20temperature.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


After passing: Credly badge "Claude Certified Developer - Professional" (skills listed include AI Agent Security, AI Incident Response, Agent Fleet Operations, Claude Reliability, Cost and Latency, LLM Evaluation, LLM Observability, Multi-Agent Orchestration).

[![Quiz me on this domain](https://img.shields.io/badge/Quiz_me_on_this_domain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20preparing%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Quiz%20me%20on%20the%20domain%20%22Advanced%20Agent%20Architecture%20and%20Orchestration%20%2817%25%29%0A%0A-%20Supervisor%2Fworker%20hierarchies%2C%20parallel%20subagent%20dispatch%2C%20delegation%20and%20context-isolation%20boundaries%2C%20inter-agent%20communication%2C%20approval%20flows.%0A%0A-%20Durable%20execution%3A%20session%20persistence%2C%20checkpointing%2C%20resumability%2C%20memory%20architecture%20that%20survives%20restarts%20and%20model%20upgrades.%0A%0A-%20Evolving%20architecture%20from%20production%20evidence%20%28workflow%20%5C%3C-%5C%3E%20agent%29%2C%20choosing%20harness%2Fframework%20standards.%0A%0A-%20Context%20policy%20near%20limits%3A%20compaction%20and%20context%20editing%2C%20persistent%20memory%2C%20cache-safe%20mid-conversation%20instruction%20changes%2C%20keeping%20big%20tool%20catalogs%20out%20of%20context%20%28tool%20search%20%2F%20progressive%20discovery%29.%0A%0A%23%23%23%202.%20Production%20Integration%2C%20Reliability%2C%20and%20Knowledge%20Grounding%20%2820%25%29%0A%0A-%20Retry%2Fbackoff%2C%20circuit%20breakers%2C%20graceful%20degradation%2C%20cross-model%2Fregion%2Fplatform%20fallback%20that%20distinguishes%20rate%20limits%20vs%20safety%20refusals%20vs%20context-window%20stops%2C%20respecting%20per-platform%20feature%20parity.%0A%0A-%20Rate-limit%20strategy%2C%20queueing%20and%20backpressure%2C%20batch%20pipelines%2C%20multi-tenant%20quotas%20and%20isolation%2C%20capacity%20planning%3B%20identify%20the%20binding%20constraint.%0A%0A-%20Production%20MCP%3A%20remote%20deployment%20and%20auth%2C%20tool%2Fschema%20versioning%2C%20model%20migrations%20tested%20for%20breaking%20behaviour%2C%20gateway%20routing%2C%20prompt%20versioning%2C%20progressive%20rollout%20and%20rollback.%0A%0A-%20Retrieval%20at%20scale%3A%20agentic%20search%20vs%20RAG%2C%20chunking%2C%20embeddings%2C%20hybrid%20search%2C%20reranking%2C%20contextual%20retrieval%3B%20citations%2C%20uncertainty%20and%20confidence%20signals%3B%20diagnose%20retrieval%20failures%20by%20stage.%0A%0A%23%23%23%203.%20Observability%20and%20Production%20Monitoring%20%2812%25%29%0A%0A-%20Distributed%20traces%20of%20agent%20loops%20and%20tool%20calls%20%28OpenTelemetry%29%2C%20token%20and%20cost%20metrics%2C%20cache%20diagnostics%2C%20structured%20logs%2C%20content%20capture%20under%20privacy%20limits%20such%20as%20zero%20data%20retention.%0A%0A-%20SLIs%2FSLOs%2C%20alerting%20and%20dashboards%2C%20quality%20drift%20and%20regressions%20after%20model%20updates%2C%20anomalous%20usage.%0A%0A-%20Trace%20analysis%20at%20scale%3A%20sampling%2C%20aggregation%2C%20failure-cohort%20analysis.%0A%0A%23%23%23%204.%20Advanced%20Debugging%20and%20Incident%20Response%20%2810%25%29%0A%0A-%20Isolate%20the%20origin%20among%20model%20output%2C%20harness%2C%20tools%20and%20data%20in%20multi-turn%2C%20multi-agent%2C%20non-deterministic%20failures%3B%20refusals%20as%20a%20failure%20class%3B%20retrieval-grounding%20failures.%0A%0A-%20Incident%20triage%2C%20mitigation%2C%20rollback%2C%20communication%3B%20turn%20incidents%20into%20regression%20evals%2C%20monitors%20and%20postmortems.%0A%0A%23%23%23%205.%20Evaluation%20Engineering%20and%20QA%20%2812%25%29%0A%0A-%20Offline%20eval%20systems%3A%20golden%20sets%2C%20regression%20suites%2C%20behavioural%20checks%2C%20CI%2FCD%20gates%2C%20groundedness%20and%20retrieval%20precision%2C%20release%20criteria%3B%20guard%20against%20contamination%2C%20saturation%20and%20coverage%20gaps.%0A%0A-%20LLM-as-judge%20engineering%3A%20calibration%20vs%20human%20labels%2C%20rubrics%2C%20position%2Fverbosity%20bias%2C%20inter-rater%20reliability%2C%20judge%20drift.%0A%0A-%20Online%20quality%3A%20live-traffic%20sampling%2C%20A%2FB%20tests%2C%20feedback%20loops%2C%20task-matched%20metrics.%0A%0A%23%23%23%206.%20Cost%20and%20Latency%20Optimization%20at%20Scale%20%288%25%29%0A%0A-%20Fleet%20cost%20modelling%20and%20forecasting%2C%20model%20routing%20and%20cascades%2C%20caching%20strategy%20and%20diagnostics%2C%20batch%20vs%20realtime%20economics%2C%20per-tenant%20budgets.%0A%0A-%20Latency%3A%20time-to-first-token%20vs%20total%20latency%3B%20streaming%2C%20parallel%20tool%20calls%2C%20cache%20checkpointing%2C%20effort%20tuning.%0A%0A%23%23%23%207.%20Runtime%20Guardrails%20and%20Production%20Security%20%2811%25%29%0A%0A-%20Layered%20guardrails%3A%20input%2Foutput%20filters%2C%20PII%20redaction%2C%20hook-based%20policy%2C%20destructive-action%20prevention%2C%20sandboxing%2C%20approval%20gates%2C%20refusal%20handling%2C%20FP%2FFN%20tuning.%0A%0A-%20Threat%20defence%3A%20prompt%20injection%2C%20tool%20and%20memory%20poisoning%2C%20exfiltration%20paths%2C%20the%20dangerous%20combination%20of%20private%20data%20%2B%20untrusted%20input%20%2B%20external%20communication%3B%20red-teaming%3B%20secure%20MCP%20config%3B%20OWASP%20Top%2010%20for%20LLM%20Applications%20and%20NIST%20AI%20RMF%20%28and%20its%20Generative%20AI%20Profile%29.%0A%0A-%20Identity%20and%20secrets%3A%20agent%20identity%2C%20workload%20identity%20federation%20instead%20of%20static%20keys%2C%20least-privilege%20tools%2C%20audit%20logs.%0A%0A%23%23%23%208.%20Agent%20Fleet%20Operations%20for%20Software%20Delivery%20%2810%25%29%0A%0A-%20Parallel%20agents%20on%20isolated%20git%20worktrees%2C%20task%20decomposition%2C%20merge%2Fconflict%20strategy%2C%20fleet%20telemetry.%0A%0A-%20AI%20code%20review%20introduced%20in%20shadow%20mode%2C%20calibrated%20against%20human%20review%20before%20it%20gates%20merges.%0A%0A-%20Unattended%20agents%3A%20goal-%2C%20schedule-%20or%20event-driven%20%28e.g.%20CI%20incident%20first%20responder%29%20with%20checkpoints%2C%20notifications%20and%20escalation.%0A%0A-%20Org-wide%20config%3A%20managed%20settings%2C%20MCP%20allowlists%2C%20telemetry%2C%20gateway%20routing%2C%20governance%20for%20sharing%20prompts%2C%20Skills%20and%20MCP%20servers.%0A%0A%23%23%20Official%20free%20prep%3A%20the%20Developer%20-%20Professional%20prep%20path%0A%0AThe%20prep%20page%20lists%20eight%20domain%20courses%20and%2C%20for%20each%20exam%20domain%2C%20a%20curated%20set%20of%20Anthropic%20docs%2C%20engineering%20articles%2C%20cookbook%20notebooks%20and%20lessons.%20%5BPrep%20path%5D%28https%3A%2F%2Fanthropic-partners.skilljar.com%2Fpath%2Fclaude-certified-developer-professional%29%0A%0A%7C%20%2A%2APrep%20course%2A%2A%20%7C%20%2A%2ADuration%2A%2A%20%7C%0A%7C---%7C---%7C%0A%7C%20Production%20Integration%2C%20Reliability%2C%20and%20Knowledge%20Grounding%20%7C%2013%20min%20%7C%0A%7C%20Advanced%20Agent%20Architecture%20and%20Orchestration%20%7C%20109%20min%20%7C%0A%7C%20Observability%20and%20Production%20Monitoring%20%7C%2029%20min%20%7C%0A%7C%20Evaluation%20Engineering%20and%20Quality%20Assurance%20%7C%2014%20min%20%7C%0A%7C%20Runtime%20Guardrails%20and%20Production%20Security%20%7C%2079%20min%20%7C%0A%7C%20Advanced%20Debugging%20and%20Incident%20Response%20%7C%2040%20min%20%7C%0A%7C%20Agent%20Fleet%20Operations%20for%20Software%20Delivery%20%7C%2052%20min%20%7C%0A%7C%20Cost%20and%20Latency%20Optimization%20at%20Scale%20%7C%20%28shown%20on%20page%3B%20not%20captured%29%20%7C%0A%0ACurated%20reading%20highlighted%20on%20the%20prep%20page%20%28search%20these%20titles%20on%20anthropic.com%2C%20claude.com%2Fblog%2C%20docs%20and%20the%20Claude%20Cookbook%29%3A%0A%0A-%20Reliability%3A%20docs%20on%20Rate%20limits%2C%20API%20errors%2C%20Streaming%20messages%3B%20Contextual%20retrieval%20%28Anthropic%29%20and%20the%20Claude%20Cookbook%20RAG%20notebooks%3B%20docs%20on%20Search%20results%2C%20Citations%2C%20Reduce%20hallucinations.%0A%0A-%20Architecture%3A%20%22How%20we%20built%20our%20multi-agent%20research%20system%22%3B%20Multiagent%20orchestration%20docs%3B%20%22Effective%20harnesses%20for%20long-running%20agents%22%3B%20Cookbook%20%22Context%20engineering%3A%20memory%2C%20compaction%2C%20and%20tool%20clearing%22%3B%20Claude%20Managed%20Agents%20lessons%20and%20blog%3B%20%22Equipping%20agents%20with%20Agent%20Skills%22.%0A%0A-%20Observability%3A%20OpenTelemetry%20tracing%20for%20the%20Claude%20API%20%28docs%20%2B%20cookbook%29%3B%20Monitoring%20Claude%20Code%20docs%3B%20Agent%20SDK%20observability.%0A%0A-%20Evals%3A%20%22Demystifying%20evals%20for%20AI%20agents%22%3B%20%22Infrastructure%20noise%20in%20agentic%20coding%20evals%22%3B%20Cookbook%20tool%20evaluation%3B%20%22Writing%20effective%20tools%20for%20AI%20agents%22.%0A%0A-%20Security%3A%20%22Securely%20deploying%20AI%20agents%22%20and%20%22Hosting%20the%20Agent%20SDK%22%20docs%3B%20%22How%20we%20contain%20Claude%20across%20products%22%3B%20%22Mitigate%20jailbreaks%20and%20prompt%20injections%22%3B%20%22CISO%27s%20guide%20to%20agentic%20AI%22%3B%20lessons%20on%20hooks%20as%20approval%20gates%20and%20permission%20modes.%0A%0A-%20Incidents%3A%20%22A%20postmortem%20of%20three%20recent%20issues%22%3B%20%22An%20update%20on%20Claude%20Code%20quality%20reports%22%3B%20Troubleshooting%20tool%20use%20docs.%0A%0A-%20Fleet%20ops%3A%20Run%20agents%20in%20parallel%20docs%3B%20Cookbook%20%22Orchestrate%20subagents%20at%20scale%22%3B%20lessons%20on%20CI%2FCD%2C%20GitHub%20Actions%20and%20code%20review%2C%20scheduled%2Fheadless%20tasks.%0A%0A-%20Cost%2Flatency%3A%20Prompt%20caching%20docs%3B%20%22Lessons%20from%20building%20Claude%20Code%3A%20Prompt%20caching%20is%20everything%22%3B%20Batch%20processing%20docs%3B%20cost%20optimisation%20cookbook%3B%20choosing%20model%20and%20effort%20level.%0A%0A%23%23%20Zero-to-exam%20plan%20%2810%20weeks%20for%20an%20engineer%20who%20already%20passed%20or%20could%20pass%20CCDV-F%29%0A%0A-%20%5B%20%5D%20%2A%2AWeeks%201-2%20%C2%B7%20Architecture%20%2B%20durable%20state%3A%2A%2A%20Long-running%20agent%20with%20checkpoints%2C%20resumable%20sessions%2C%20compaction%20policy%2C%20subagent%20fan-out%0A-%20%5B%20%5D%20%2A%2AWeeks%203%20%C2%B7%20Reliability%20%2B%20scale%3A%2A%2A%20Load%20test%20with%20backoff%2C%20circuit%20breaker%2C%20fallback%20model%2Fregion%3B%20per-tenant%20quotas%20and%20a%20queue%20with%20backpressure%0A-%20%5B%20%5D%20%2A%2AWeeks%204%20%C2%B7%20Retrieval%3A%2A%2A%20Contextual%20retrieval%20%2B%20hybrid%20search%20%2B%20reranking%3B%20stage-by-stage%20retrieval%20metrics%3B%20citations%0A-%20%5B%20%5D%20%2A%2AWeeks%205%20%C2%B7%20Observability%3A%2A%2A%20OpenTelemetry%20traces%20for%20agent%20loops%20and%20tools%3B%20token%2Fcost%20dashboards%3B%20SLOs%20and%20alerts%3B%20drift%20check%20after%20a%20model%20change%0A-%20%5B%20%5D%20%2A%2AWeeks%206%20%C2%B7%20Evals%3A%2A%2A%20CI%20eval%20gate%20with%20golden%20set%3B%20calibrated%20LLM-as-judge%3B%20online%20sampling%20and%20an%20A%2FB%20test%20plan%0A-%20%5B%20%5D%20%2A%2AWeeks%207%20%C2%B7%20Security%3A%2A%2A%20Threat%20model%20a%20tool-using%20agent%20%28OWASP%20LLM%20Top%2010%29%3B%20injection%2Fpoisoning%20red-team%20cases%3B%20workload%20identity%3B%20audit%20logs%0A-%20%5B%20%5D%20%2A%2AWeeks%208%20%C2%B7%20Fleet%20ops%3A%2A%2A%20Parallel%20coding%20agents%20on%20worktrees%3B%20AI%20code%20review%20in%20shadow%20mode%3B%20scheduled%20headless%20agent%20with%20escalation%3B%20managed%20settings%20%2B%20MCP%20allowlist%0A-%20%5B%20%5D%20%2A%2AWeeks%209%20%C2%B7%20Incidents%20%2B%20cost%3A%2A%2A%20Write%20a%20postmortem%20from%20a%20simulated%20outage%20and%20convert%20it%20into%20evals%20and%20monitors%3B%20model%20routing%2Fcascade%20cost%20model%0A-%20%5B%20%5D%20%2A%2AWeeks%2010%20%C2%B7%20Practice%20%2B%20review%3A%2A%2A%20Guide%20sample%20items%2C%20practice%20set%20below%2C%20re-read%20every%20skill%3B%20book%20and%20system-test%0A%0A%23%23%20Practice%20questions%20%28written%20for%20this%20guide%29%0A%0A%2A%2AQ1.%2A%2A%20%60Reliability%60%20During%20a%20regional%20capacity%20event%20your%20app%20sees%20overloaded%20errors%20from%20the%20primary%20deployment.%20Some%20requests%20also%20end%20with%20a%20safety%20refusal%2C%20and%20a%20few%20hit%20the%20context-window%20limit.%20Which%20fallback%20design%20is%20correct%3F%0A%0A-%20%2A%2AA.%2A%2A%20Retry%20every%20failure%20on%20a%20different%20region%20and%20model.%0A-%20%2A%2AB.%2A%2A%20Back%20off%20and%20fail%20over%20overloaded%2Frate-limited%20requests%20to%20a%20secondary%20region%20or%20platform%20with%20feature%20parity%20checks%3B%20do%20not%20%22retry%20around%22%20refusals%3B%20handle%20context-window%20stops%20by%20trimming%20or%20compacting%20input.%0A-%20%2A%2AC.%2A%2A%20Return%20cached%20answers%20for%20all%20failures.%0A-%20%2A%2AD.%2A%2A%20Increase%20max_tokens.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20Fallback%20must%20distinguish%20failure%20classes.%20Refusals%20are%20not%20capacity%20problems%20and%20shouldn%27t%20be%20routed%20elsewhere%20to%20get%20a%20different%20answer%3B%20context-limit%20stops%20need%20input%20changes.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Developer%2520-%2520Professional%2520%2528CCDV-P%2529%2520exam.%2520Practice%2520question%253A%2520During%2520a%2520regional%2520capacity%2520event%2520your%2520app%2520sees%2520overloaded%2520errors%2520from%2520the%2520primary%2520deployment.%2520Some%2520requests%2520also%2520end%2520with%2520a%2520safety%2520refusal%252C%2520and%2520a%2520few%2520hit%2520the%2520context-window%2520limit.%2520Which%2520fallback%2520design%2520is%2520correct%253F%2520Options%253A%2520A%2529%2520Retry%2520every%2520failure%2520on%2520a%2520different%2520region%2520and%2520model.%2520B%2529%2520Back%2520off%2520and%2520fail%2520over%2520overloaded%252Frate-limited%2520requests%2520to%2520a%2520secondary%2520region%2520or%2520platform%2520with%2520feature%2520parity%2520checks%253B%2520do%2520not%2520%2522retry%2520around%2522%2520refusals%253B%2520handle%2520context-window%2520stops%2520by%2520trimming%2520or%2520compacting%2520input.%2520C%2529%2520Return%2520cached%2520answers%2520for%2520all%2520failures.%2520D%2529%2520Increase%2520max_tokens.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ2.%2A%2A%20%60Observability%60%20A%20model%20upgrade%20shipped%20last%20week.%20Error%20rates%20are%20flat%2C%20but%20customer%20complaints%20about%20answer%20quality%20rose.%20Which%20instrumentation%20gap%20most%20likely%20let%20this%20through%3F%0A%0A-%20%2A%2AA.%2A%2A%20Missing%20CPU%20metrics.%0A-%20%2A%2AB.%2A%2A%20No%20quality%20SLI%20or%20drift%20monitoring%20%28e.g.%20sampled%20online%20evals%20or%20judge%20scores%29%20tied%20to%20model%20version.%0A-%20%2A%2AC.%2A%2A%20No%20uptime%20alert.%0A-%20%2A%2AD.%2A%2A%20No%20log%20rotation.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20Quality%20regressions%20are%20invisible%20to%20error-rate%20metrics.%20You%20need%20quality%20SLIs%20and%20drift%20monitoring%20segmented%20by%20model%20version.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Developer%2520-%2520Professional%2520%2528CCDV-P%2529%2520exam.%2520Practice%2520question%253A%2520A%2520model%2520upgrade%2520shipped%2520last%2520week.%2520Error%2520rates%2520are%2520flat%252C%2520but%2520customer%2520complaints%2520about%2520answer%2520quality%2520rose.%2520Which%2520instrumentation%2520gap%2520most%2520likely%2520let%2520this%2520through%253F%2520Options%253A%2520A%2529%2520Missing%2520CPU%2520metrics.%2520B%2529%2520No%2520quality%2520SLI%2520or%2520drift%2520monitoring%2520%2528e.g.%2520sampled%2520online%2520evals%2520or%2520judge%2520scores%2529%2520tied%2520to%2520model%2520version.%2520C%2529%2520No%2520uptime%2520alert.%2520D%2529%2520No%2520log%2520rotation.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ3.%2A%2A%20%60Evals%60%20Your%20CI%20eval%20suite%20has%20passed%20100%25%20for%20three%20months%20while%20production%20issues%20continue.%20What%20is%20the%20most%20likely%20problem%3F%0A%0A-%20%2A%2AA.%2A%2A%20The%20model%20is%20perfect.%0A-%20%2A%2AB.%2A%2A%20The%20suite%20is%20saturated%20or%20no%20longer%20representative%20%28coverage%20gaps%2C%20contamination%29%3B%20refresh%20it%20from%20production%20failures%20and%20add%20harder%20cases.%0A-%20%2A%2AC.%2A%2A%20CI%20is%20too%20slow.%0A-%20%2A%2AD.%2A%2A%20The%20judge%20model%20is%20too%20large.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20A%20suite%20that%20always%20passes%20stops%20discriminating.%20Keep%20it%20valid%20by%20adding%20cases%20from%20incidents%20and%20live%20traffic.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Developer%2520-%2520Professional%2520%2528CCDV-P%2529%2520exam.%2520Practice%2520question%253A%2520Your%2520CI%2520eval%2520suite%2520has%2520passed%2520100%2525%2520for%2520three%2520months%2520while%2520production%2520issues%2520continue.%2520What%2520is%2520the%2520most%2520likely%2520problem%253F%2520Options%253A%2520A%2529%2520The%2520model%2520is%2520perfect.%2520B%2529%2520The%2520suite%2520is%2520saturated%2520or%2520no%2520longer%2520representative%2520%2528coverage%2520gaps%252C%2520contamination%2529%253B%2520refresh%2520it%2520from%2520production%2520failures%2520and%2520add%2520harder%2520cases.%2520C%2529%2520CI%2520is%2520too%2520slow.%2520D%2529%2520The%2520judge%2520model%2520is%2520too%2520large.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ4.%2A%2A%20%60Security%60%20An%20email-triage%20agent%20can%20read%20the%20company%20inbox%2C%20browse%20links%20in%20emails%20and%20send%20replies.%20Which%20risk%20does%20this%20combination%20create%2C%20and%20what%20is%20the%20strongest%20mitigation%3F%0A%0A-%20%2A%2AA.%2A%2A%20Latency%3B%20add%20caching.%0A-%20%2A%2AB.%2A%2A%20Exfiltration%20via%20injected%20instructions%20%28private%20data%20%2B%20untrusted%20input%20%2B%20external%20communication%29%3B%20remove%20or%20gate%20the%20outbound%20capability%20with%20human%20approval%20and%20restrict%20link%20fetching.%0A-%20%2A%2AC.%2A%2A%20Cost%3B%20use%20Haiku.%0A-%20%2A%2AD.%2A%2A%20Hallucination%3B%20add%20citations.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20The%20trio%20of%20private%20data%2C%20untrusted%20content%20and%20an%20outbound%20channel%20is%20the%20classic%20exfiltration%20path.%20Break%20the%20chain%20deterministically.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Developer%2520-%2520Professional%2520%2528CCDV-P%2529%2520exam.%2520Practice%2520question%253A%2520An%2520email-triage%2520agent%2520can%2520read%2520the%2520company%2520inbox%252C%2520browse%2520links%2520in%2520emails%2520and%2520send%2520replies.%2520Which%2520risk%2520does%2520this%2520combination%2520create%252C%2520and%2520what%2520is%2520the%2520strongest%2520mitigation%253F%2520Options%253A%2520A%2529%2520Latency%253B%2520add%2520caching.%2520B%2529%2520Exfiltration%2520via%2520injected%2520instructions%2520%2528private%2520data%2520%252B%2520untrusted%2520input%2520%252B%2520external%2520communication%2529%253B%2520remove%2520or%2520gate%2520the%2520outbound%2520capability%2520with%2520human%2520approval%2520and%2520restrict%2520link%2520fetching.%2520C%2529%2520Cost%253B%2520use%2520Haiku.%2520D%2529%2520Hallucination%253B%2520add%2520citations.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ5.%2A%2A%20%60Fleet%20ops%60%20Your%20team%20wants%20AI%20code%20review%20to%20block%20merges.%20What%20rollout%20is%20recommended%3F%0A%0A-%20%2A%2AA.%2A%2A%20Turn%20on%20blocking%20immediately%20for%20all%20repos.%0A-%20%2A%2AB.%2A%2A%20Run%20it%20in%20shadow%20mode%2C%20compare%20its%20findings%20with%20human%20reviewers%2C%20calibrate%20criteria%2C%20then%20gate%20merges%20once%20agreement%20is%20acceptable.%0A-%20%2A%2AC.%2A%2A%20Let%20developers%20choose%20to%20ignore%20it.%0A-%20%2A%2AD.%2A%2A%20Only%20use%20it%20on%20weekends.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20The%20blueprint%20names%20shadow%20mode%20and%20calibration%20against%20human%20review%20before%20merge%20gating.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Developer%2520-%2520Professional%2520%2528CCDV-P%2529%2520exam.%2520Practice%2520question%253A%2520Your%2520team%2520wants%2520AI%2520code%2520review%2520to%2520block%2520merges.%2520What%2520rollout%2520is%2520recommended%253F%2520Options%253A%2520A%2529%2520Turn%2520on%2520blocking%2520immediately%2520for%2520all%2520repos.%2520B%2529%2520Run%2520it%2520in%2520shadow%2520mode%252C%2520compare%2520its%2520findings%2520with%2520human%2520reviewers%252C%2520calibrate%2520criteria%252C%2520then%2520gate%2520merges%2520once%2520agreement%2520is%2520acceptable.%2520C%2529%2520Let%2520developers%2520choose%2520to%2520ignore%2520it.%2520D%2529%2520Only%2520use%2520it%2520on%2520weekends.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ6.%2A%2A%20%60Cost%60%20Analysis%20shows%2070%25%20of%20spend%20comes%20from%20a%20few%20long%20agent%20sessions%20with%20cache%20hit%20rates%20under%2010%25.%20What%20should%20you%20check%20first%3F%0A%0A-%20%2A%2AA.%2A%2A%20Switch%20every%20request%20to%20the%20cheapest%20model.%0A-%20%2A%2AB.%2A%2A%20Whether%20something%20early%20in%20the%20prompt%20%28timestamps%2C%20reordered%20tools%2C%20changing%20instructions%29%20is%20invalidating%20the%20cache%20prefix%3B%20restructure%20so%20stable%20content%20precedes%20dynamic%20content.%0A-%20%2A%2AC.%2A%2A%20Raise%20rate%20limits.%0A-%20%2A%2AD.%2A%2A%20Turn%20off%20streaming.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20Low%20cache%20hits%20on%20long%20sessions%20usually%20mean%20a%20prefix%20that%20changes%20every%20turn.%20Fix%20the%20ordering%20before%20downgrading%20models.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Developer%2520-%2520Professional%2520%2528CCDV-P%2529%2520exam.%2520Practice%2520question%253A%2520Analysis%2520shows%252070%2525%2520of%2520spend%2520comes%2520from%2520a%2520few%2520long%2520agent%2520sessions%2520with%2520cache%2520hit%2520rates%2520under%252010%2525.%2520What%2520should%2520you%2520check%2520first%253F%2520Options%253A%2520A%2529%2520Switch%2520every%2520request%2520to%2520the%2520cheapest%2520model.%2520B%2529%2520Whether%2520something%2520early%2520in%2520the%2520prompt%2520%2528timestamps%252C%2520reordered%2520tools%252C%2520changing%2520instructions%2529%2520is%2520invalidating%2520the%2520cache%2520prefix%253B%2520restructure%2520so%2520stable%2520content%2520precedes%2520dynamic%2520content.%2520C%2529%2520Raise%2520rate%2520limits.%2520D%2529%2520Turn%2520off%2520streaming.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ7.%2A%2A%20%60Incidents%60%20After%20rolling%20back%20a%20bad%20prompt%20version%20that%20caused%20wrong%20refunds%2C%20what%20is%20the%20most%20valuable%20follow-up%3F%0A%0A-%20%2A%2AA.%2A%2A%20Close%20the%20ticket.%0A-%20%2A%2AB.%2A%2A%20Write%20a%20blameless%20postmortem%20and%20add%20the%20failing%20cases%20to%20the%20regression%20suite%20and%20a%20monitor%20so%20the%20same%20failure%20is%20caught%20pre-release%20next%20time.%0A-%20%2A%2AC.%2A%2A%20Ban%20prompt%20changes.%0A-%20%2A%2AD.%2A%2A%20Switch%20providers.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20Incident%20learning%20loops%20convert%20failures%20into%20evals%20and%20monitoring%20coverage.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Developer%2520-%2520Professional%2520%2528CCDV-P%2529%2520exam.%2520Practice%2520question%253A%2520After%2520rolling%2520back%2520a%2520bad%2520prompt%2520version%2520that%2520caused%2520wrong%2520refunds%252C%2520what%2520is%2520the%2520most%2520valuable%2520follow-up%253F%2520Options%253A%2520A%2529%2520Close%2520the%2520ticket.%2520B%2529%2520Write%2520a%2520blameless%2520postmortem%2520and%2520add%2520the%2520failing%2520cases%2520to%2520the%2520regression%2520suite%2520and%2520a%2520monitor%2520so%2520the%2520same%2520failure%2520is%2520caught%2520pre-release%2520next%2520time.%2520C%2529%2520Ban%2520prompt%2520changes.%2520D%2529%2520Switch%2520providers.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%0A%0A%2A%2AQ8.%2A%2A%20%60Architecture%60%20A%20research%20agent%20must%20run%20for%20hours%20and%20survive%20pod%20restarts.%20What%20is%20essential%3F%0A%0A-%20%2A%2AA.%2A%2A%20A%20bigger%20context%20window.%0A-%20%2A%2AB.%2A%2A%20Checkpointing%20of%20agent%20state%20and%20tool%20progress%20to%20durable%20storage%20with%20resumable%20sessions%20and%20idempotent%20tools.%0A-%20%2A%2AC.%2A%2A%20More%20subagents.%0A-%20%2A%2AD.%2A%2A%20A%20higher%20temperature.%0A%0A%3Cdetails%3E%3Csummary%3E%3Cb%3EShow%20answer%3C%2Fb%3E%3C%2Fsummary%3E%0A%0A%2A%2AAnswer%3A%20B.%2A%2A%20Durable%20execution%20needs%20checkpoints%2C%20resumability%20and%20idempotency%20so%20restarts%20do%20not%20repeat%20side%20effects.%0A%0A%5B%21%5BAsk%20Claude%20to%20explain%5D%28https%3A%2F%2Fimg.shields.io%2Fbadge%2FAsk_Claude_to_explain-d97757%3Fstyle%3Dflat-square%26logo%3Dclaude%26logoColor%3Dwhite%29%5D%28https%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DI%2527m%2520studying%2520for%2520the%2520Claude%2520Certified%2520Developer%2520-%2520Professional%2520%2528CCDV-P%2529%2520exam.%2520Practice%2520question%253A%2520A%2520research%2520agent%2520must%2520run%2520for%2520hours%2520and%2520survive%2520pod%2520restarts.%2520What%2520is%2520essential%253F%2520Options%253A%2520A%2529%2520A%2520bigger%2520context%2520window.%2520B%2529%2520Checkpointing%2520of%2520agent%2520state%2520and%2520tool%2520progress%2520to%2520durable%2520storage%2520with%2520resumable%2520sessions%2520and%2520idempotent%2520tools.%2520C%2529%2520More%2520subagents.%2520D%2529%2520A%2520higher%2520temperature.%2520The%2520answer%2520key%2520says%2520B.%2520Explain%2520step%2520by%2520step%2520why%2520that%2520is%2520the%2520best%2520answer%2520and%2520why%2520each%2520other%2520option%2520is%2520wrong%252C%2520in%2520simple%2520words.%2520Then%2520give%2520me%2520one%2520similar%2520question%2520to%2520try.%29%0A%0A%3C%2Fdetails%3E%0A%22.%20Ask%20one%20scenario-based%20multiple-choice%20question%20at%20a%20time%20in%20the%20style%20of%20the%20real%20exam%2C%20wait%20for%20my%20answer%2C%20then%20explain%20why%20each%20option%20is%20right%20or%20wrong%20in%20simple%20words.%20Keep%20score%20and%20focus%20on%20my%20weak%20spots.)



## More practice questions (set 2)

20 extra questions written for this repo from the public exam objectives. Same style, new scenarios.

**Q9.** `1. Advanced Agent Architecture` A long-running research agent crashes at hour three and restarts from zero. What should the architecture add?

- **A.** Durable execution: checkpoints and resumable sessions.
- **B.** A bigger context window.
- **C.** A higher temperature.
- **D.** More subagents.

<details><summary><b>Show answer</b></summary>

**Answer: A.** Checkpointing and session persistence let work resume instead of restarting.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20A%20long-running%20research%20agent%20crashes%20at%20hour%20three%20and%20restarts%20from%20zero.%20What%20should%20the%20architecture%20add%3F%20Options%3A%20A%29%20Durable%20execution%3A%20checkpoints%20and%20resumable%20sessions.%20B%29%20A%20bigger%20context%20window.%20C%29%20A%20higher%20temperature.%20D%29%20More%20subagents.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q10.** `1. Advanced Agent Architecture` An agent has 400 tools and tool selection quality is falling. What is the best fix?

- **A.** Remove the system prompt.
- **B.** Describe every tool in more detail in the prompt.
- **C.** Use a smaller model.
- **D.** Keep the catalog out of context and use tool search / progressive discovery.

<details><summary><b>Show answer</b></summary>

**Answer: D.** Large tool catalogs should be discovered on demand rather than loaded up front.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20An%20agent%20has%20400%20tools%20and%20tool%20selection%20quality%20is%20falling.%20What%20is%20the%20best%20fix%3F%20Options%3A%20A%29%20Remove%20the%20system%20prompt.%20B%29%20Describe%20every%20tool%20in%20more%20detail%20in%20the%20prompt.%20C%29%20Use%20a%20smaller%20model.%20D%29%20Keep%20the%20catalog%20out%20of%20context%20and%20use%20tool%20search%20%2F%20progressive%20discovery.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q11.** `1. Advanced Agent Architecture` Subagents keep repeating work because each one sees the full conversation. What boundary is missing?

- **A.** Streaming.
- **B.** Rate limits.
- **C.** Context isolation: give each subagent only the task and inputs it needs.
- **D.** A judge model.

<details><summary><b>Show answer</b></summary>

**Answer: C.** Clear delegation and isolation boundaries prevent duplicated and confused work.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Subagents%20keep%20repeating%20work%20because%20each%20one%20sees%20the%20full%20conversation.%20What%20boundary%20is%20missing%3F%20Options%3A%20A%29%20Streaming.%20B%29%20Rate%20limits.%20C%29%20Context%20isolation%3A%20give%20each%20subagent%20only%20the%20task%20and%20inputs%20it%20needs.%20D%29%20A%20judge%20model.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q12.** `2. Production Integration and Reliability` Your fallback logic retries a safety refusal on a second model. Why is this wrong?

- **A.** The second model is always slower.
- **B.** A refusal is not a transient error; it needs different handling from rate limits and context-window stops.
- **C.** Fallback is never allowed.
- **D.** Refusals are rate limits.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Fallback must tell apart rate limits, refusals and context stops, and act differently for each.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Your%20fallback%20logic%20retries%20a%20safety%20refusal%20on%20a%20second%20model.%20Why%20is%20this%20wrong%3F%20Options%3A%20A%29%20The%20second%20model%20is%20always%20slower.%20B%29%20A%20refusal%20is%20not%20a%20transient%20error%3B%20it%20needs%20different%20handling%20from%20rate%20limits%20and%20context-window%20stops.%20C%29%20Fallback%20is%20never%20allowed.%20D%29%20Refusals%20are%20rate%20limits.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q13.** `2. Production Integration and Reliability` During a traffic spike, requests pile up and time out. Which control protects the system?

- **A.** Disabling logs.
- **B.** Queueing with backpressure and per-tenant quotas.
- **C.** Unlimited retries.
- **D.** A longer system prompt.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Backpressure and quotas keep one tenant or spike from taking everything down.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20During%20a%20traffic%20spike%2C%20requests%20pile%20up%20and%20time%20out.%20Which%20control%20protects%20the%20system%3F%20Options%3A%20A%29%20Disabling%20logs.%20B%29%20Queueing%20with%20backpressure%20and%20per-tenant%20quotas.%20C%29%20Unlimited%20retries.%20D%29%20A%20longer%20system%20prompt.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q14.** `2. Production Integration and Reliability` A RAG system returns the right documents but answers still miss key facts. Which stage do you inspect next?

- **A.** DNS.
- **B.** Generation and grounding: how retrieved text is used and cited.
- **C.** The load balancer.
- **D.** Embedding model.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Diagnose retrieval failures by stage; if retrieval is right, the problem is in how the answer uses it.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20A%20RAG%20system%20returns%20the%20right%20documents%20but%20answers%20still%20miss%20key%20facts.%20Which%20stage%20do%20you%20inspect%20next%3F%20Options%3A%20A%29%20DNS.%20B%29%20Generation%20and%20grounding%3A%20how%20retrieved%20text%20is%20used%20and%20cited.%20C%29%20The%20load%20balancer.%20D%29%20Embedding%20model.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q15.** `2. Production Integration and Reliability` You are rolling out a new prompt version to all tenants. What is the safest approach?

- **A.** Deploy on Friday night.
- **B.** Switch everyone at once.
- **C.** Progressive rollout with monitoring and a tested rollback path.
- **D.** Announce it and hope.

<details><summary><b>Show answer</b></summary>

**Answer: C.** Versioned prompts, staged rollout and rollback limit the blast radius.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20You%20are%20rolling%20out%20a%20new%20prompt%20version%20to%20all%20tenants.%20What%20is%20the%20safest%20approach%3F%20Options%3A%20A%29%20Deploy%20on%20Friday%20night.%20B%29%20Switch%20everyone%20at%20once.%20C%29%20Progressive%20rollout%20with%20monitoring%20and%20a%20tested%20rollback%20path.%20D%29%20Announce%20it%20and%20hope.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q16.** `3. Observability and Monitoring` You need to see which tool call made an agent run slow. What gives you that?

- **A.** Average latency per day.
- **B.** A weekly survey.
- **C.** CPU graphs only.
- **D.** Distributed traces of the agent loop and each tool call.

<details><summary><b>Show answer</b></summary>

**Answer: D.** Traces show each step of the loop; averages hide where the time went.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20You%20need%20to%20see%20which%20tool%20call%20made%20an%20agent%20run%20slow.%20What%20gives%20you%20that%3F%20Options%3A%20A%29%20Average%20latency%20per%20day.%20B%29%20A%20weekly%20survey.%20C%29%20CPU%20graphs%20only.%20D%29%20Distributed%20traces%20of%20the%20agent%20loop%20and%20each%20tool%20call.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q17.** `3. Observability and Monitoring` Zero data retention applies to a customer. What does that mean for logging prompts and outputs?

- **A.** Stop all monitoring.
- **B.** Content capture must respect the privacy limit; rely on metadata and metrics instead.
- **C.** Store content in a spreadsheet.
- **D.** Log everything as usual.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Observability has to work within privacy constraints such as ZDR.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Zero%20data%20retention%20applies%20to%20a%20customer.%20What%20does%20that%20mean%20for%20logging%20prompts%20and%20outputs%3F%20Options%3A%20A%29%20Stop%20all%20monitoring.%20B%29%20Content%20capture%20must%20respect%20the%20privacy%20limit%3B%20rely%20on%20metadata%20and%20metrics%20instead.%20C%29%20Store%20content%20in%20a%20spreadsheet.%20D%29%20Log%20everything%20as%20usual.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q18.** `3. Observability and Monitoring` After a model update, answer quality drops slowly over two weeks. What would have caught it early?

- **A.** More dashboards of token counts.
- **B.** Uptime checks.
- **C.** Quality SLIs with drift alerts and a regression eval on the new version.
- **D.** Bigger servers.

<details><summary><b>Show answer</b></summary>

**Answer: C.** Track quality, not only availability, and re-run regressions on model changes.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20After%20a%20model%20update%2C%20answer%20quality%20drops%20slowly%20over%20two%20weeks.%20What%20would%20have%20caught%20it%20early%3F%20Options%3A%20A%29%20More%20dashboards%20of%20token%20counts.%20B%29%20Uptime%20checks.%20C%29%20Quality%20SLIs%20with%20drift%20alerts%20and%20a%20regression%20eval%20on%20the%20new%20version.%20D%29%20Bigger%20servers.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q19.** `4. Debugging and Incident Response` A multi-agent run gives a wrong final answer only sometimes. What is the first step?

- **A.** Blame the model.
- **B.** Rewrite all prompts.
- **C.** Restart the service.
- **D.** Use traces to isolate whether the fault started in model output, the harness, a tool or the data.

<details><summary><b>Show answer</b></summary>

**Answer: D.** Isolate the origin before changing anything; non-deterministic failures need evidence.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20A%20multi-agent%20run%20gives%20a%20wrong%20final%20answer%20only%20sometimes.%20What%20is%20the%20first%20step%3F%20Options%3A%20A%29%20Blame%20the%20model.%20B%29%20Rewrite%20all%20prompts.%20C%29%20Restart%20the%20service.%20D%29%20Use%20traces%20to%20isolate%20whether%20the%20fault%20started%20in%20model%20output%2C%20the%20harness%2C%20a%20tool%20or%20the%20data.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q20.** `4. Debugging and Incident Response` An incident is fixed. What makes sure it does not return unnoticed?

- **A.** Increase the timeout.
- **B.** Delete the logs.
- **C.** A thank-you message.
- **D.** Turn it into a regression eval and a monitor, and write a postmortem.

<details><summary><b>Show answer</b></summary>

**Answer: D.** Incidents should feed evals, monitors and postmortems.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20An%20incident%20is%20fixed.%20What%20makes%20sure%20it%20does%20not%20return%20unnoticed%3F%20Options%3A%20A%29%20Increase%20the%20timeout.%20B%29%20Delete%20the%20logs.%20C%29%20A%20thank-you%20message.%20D%29%20Turn%20it%20into%20a%20regression%20eval%20and%20a%20monitor%2C%20and%20write%20a%20postmortem.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q21.** `5. Evaluation Engineering` Your eval score is 99% for months, yet users report failures. What is the likely problem?

- **A.** The model is perfect.
- **B.** The judge is too strict.
- **C.** The eval is saturated or does not cover the failing cases.
- **D.** Users are wrong.

<details><summary><b>Show answer</b></summary>

**Answer: C.** Watch for saturation and coverage gaps; add cases from real failures.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Your%20eval%20score%20is%2099%25%20for%20months%2C%20yet%20users%20report%20failures.%20What%20is%20the%20likely%20problem%3F%20Options%3A%20A%29%20The%20model%20is%20perfect.%20B%29%20The%20judge%20is%20too%20strict.%20C%29%20The%20eval%20is%20saturated%20or%20does%20not%20cover%20the%20failing%20cases.%20D%29%20Users%20are%20wrong.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q22.** `5. Evaluation Engineering` An LLM judge prefers longer answers regardless of quality. What is this and how do you fix it?

- **A.** Verbosity bias; adjust the rubric and recalibrate against human labels.
- **B.** Drift; restart the judge.
- **C.** Nothing to fix.
- **D.** Position bias; shuffle options.

<details><summary><b>Show answer</b></summary>

**Answer: A.** Judges have biases such as verbosity and position; rubrics and calibration correct them.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20An%20LLM%20judge%20prefers%20longer%20answers%20regardless%20of%20quality.%20What%20is%20this%20and%20how%20do%20you%20fix%20it%3F%20Options%3A%20A%29%20Verbosity%20bias%3B%20adjust%20the%20rubric%20and%20recalibrate%20against%20human%20labels.%20B%29%20Drift%3B%20restart%20the%20judge.%20C%29%20Nothing%20to%20fix.%20D%29%20Position%20bias%3B%20shuffle%20options.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q23.** `5. Evaluation Engineering` Which gate belongs in CI before a prompt change ships?

- **A.** A spelling check only.
- **B.** Manager approval only.
- **C.** No gate.
- **D.** The regression suite and groundedness checks must pass.

<details><summary><b>Show answer</b></summary>

**Answer: D.** Release criteria in CI stop regressions before they reach users.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Which%20gate%20belongs%20in%20CI%20before%20a%20prompt%20change%20ships%3F%20Options%3A%20A%29%20A%20spelling%20check%20only.%20B%29%20Manager%20approval%20only.%20C%29%20No%20gate.%20D%29%20The%20regression%20suite%20and%20groundedness%20checks%20must%20pass.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q24.** `6. Cost and Latency` Users complain the chat feels slow even though total time is fine. Which metric matters most?

- **A.** Time to first token; stream the response.
- **B.** Total tokens.
- **C.** Monthly cost.
- **D.** Cache size.

<details><summary><b>Show answer</b></summary>

**Answer: A.** Perceived speed depends on time to first token; streaming helps.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Users%20complain%20the%20chat%20feels%20slow%20even%20though%20total%20time%20is%20fine.%20Which%20metric%20matters%20most%3F%20Options%3A%20A%29%20Time%20to%20first%20token%3B%20stream%20the%20response.%20B%29%20Total%20tokens.%20C%29%20Monthly%20cost.%20D%29%20Cache%20size.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q25.** `6. Cost and Latency` Most requests are simple and a few are hard. Which design cuts cost without hurting quality?

- **A.** Send everything to the largest model.
- **B.** Turn off caching.
- **C.** Send everything to the smallest model.
- **D.** Route simple requests to a small model and escalate hard ones (a cascade).

<details><summary><b>Show answer</b></summary>

**Answer: D.** Routing and cascades match cost to difficulty.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Most%20requests%20are%20simple%20and%20a%20few%20are%20hard.%20Which%20design%20cuts%20cost%20without%20hurting%20quality%3F%20Options%3A%20A%29%20Send%20everything%20to%20the%20largest%20model.%20B%29%20Turn%20off%20caching.%20C%29%20Send%20everything%20to%20the%20smallest%20model.%20D%29%20Route%20simple%20requests%20to%20a%20small%20model%20and%20escalate%20hard%20ones%20%28a%20cascade%29.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q26.** `7. Runtime Guardrails and Security` An agent can read private data, read untrusted web pages and send emails. Why is this combination dangerous?

- **A.** It cannot be logged.
- **B.** An injected instruction can make it send private data out.
- **C.** It uses too many tokens.
- **D.** It is slow.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Private data plus untrusted input plus external communication is the classic exfiltration path.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20An%20agent%20can%20read%20private%20data%2C%20read%20untrusted%20web%20pages%20and%20send%20emails.%20Why%20is%20this%20combination%20dangerous%3F%20Options%3A%20A%29%20It%20cannot%20be%20logged.%20B%29%20An%20injected%20instruction%20can%20make%20it%20send%20private%20data%20out.%20C%29%20It%20uses%20too%20many%20tokens.%20D%29%20It%20is%20slow.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q27.** `7. Runtime Guardrails and Security` Agents use long-lived static API keys stored in config files. What is the better pattern?

- **A.** Email keys to the team.
- **B.** Put the key in the prompt.
- **C.** Workload identity federation with least-privilege access and audit logs.
- **D.** Share one key across all agents.

<details><summary><b>Show answer</b></summary>

**Answer: C.** Short-lived, federated identity with least privilege beats static keys.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Agents%20use%20long-lived%20static%20API%20keys%20stored%20in%20config%20files.%20What%20is%20the%20better%20pattern%3F%20Options%3A%20A%29%20Email%20keys%20to%20the%20team.%20B%29%20Put%20the%20key%20in%20the%20prompt.%20C%29%20Workload%20identity%20federation%20with%20least-privilege%20access%20and%20audit%20logs.%20D%29%20Share%20one%20key%20across%20all%20agents.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q28.** `8. Agent Fleet Operations` Five coding agents edit the same repository in parallel and overwrite each other. What fixes it?

- **A.** Give them all the same branch.
- **B.** Give each agent its own git worktree and define a merge strategy.
- **C.** Run them one at a time forever.
- **D.** Disable version control.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Isolated worktrees with a merge plan let agents work in parallel safely.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Five%20coding%20agents%20edit%20the%20same%20repository%20in%20parallel%20and%20overwrite%20each%20other.%20What%20fixes%20it%3F%20Options%3A%20A%29%20Give%20them%20all%20the%20same%20branch.%20B%29%20Give%20each%20agent%20its%20own%20git%20worktree%20and%20define%20a%20merge%20strategy.%20C%29%20Run%20them%20one%20at%20a%20time%20forever.%20D%29%20Disable%20version%20control.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


---

**[🏠 Home](../README.md)** · **[🧭 Start here](../start-here.md)** · **[📝 Exams](../exams/README.md)** · **[🏅 Badges](../badges/README.md)** · **[🎓 Free courses](../free-courses.md)** · **[📋 Exam rules](../exam-rules.md)** · **[💬 Tips](../community-tips.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-certifications?style=for-the-badge&logo=github&label=Star&color=d97757)](https://github.com/RitOnchain/awesome-claude-certifications)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Facts checked 2026-12-15 · **Unofficial guide**, not affiliated with or endorsed by Anthropic · Practice questions are original, never real exam items · [Report a mistake](https://github.com/RitOnchain/awesome-claude-certifications/issues/new/choose)</sub>
