# LangChain: brand file

Last updated: 2026-12-17 (runs/example-langchain-langsmith-platform, first audit). Written by the brand auditor (step 5).

This is the only source of claims about the company for the copywriter and verifier. Cite proof points by ID (P1, P2, ...). Do not use anything marked `dated` or `unclear` without the stated fix. Readers use the **Brand** section plus the section of the run's product.

Industry: AI agent engineering software (developer and enterprise AI infrastructure) (S1, S3). Copy language: English.

## Brand

Company level: true for every product line.

### Positioning

LangChain presents itself as an open agent platform: "Own your intelligence", "Run, Improve, and Govern Agents with LangSmith"; tagline "Build agents fast with or without code. Choose your model. Own your harness." (S1, 2026-12-17). GitHub describes LangChain as "The agent engineering platform." (S5). For teams building and running AI agents; differs by being framework agnostic and model neutral, with open-source frameworks (deepagents, langgraph, langchain) beside the commercial LangSmith Platform (S1, S2). Series C post: LangSmith is a platform for operating, improving and governing agents regardless of framework (S4, 2026-11-13).

### Narrative

Problem: teams get agents into production but lack visibility, quality control and governance. Change: businesses are increasing investment in building, deploying and managing agents (S4, as reported by press, S8). Solution: LangSmith, organised in three pillars: Agent Runtime, Agent Improvement, Agent Governance (S4). Inferred: the story runs from open-source frameworks (adoption) to LangSmith (production, paid).

### Tone of voice

Informal, direct, engineer to engineer; no address forms issue in English. Short imperative headlines; developer vocabulary (traces, evals, harness, trajectories); avoids marketing superlatives, leans on numbers and customer logos. Blog titles mix sentence case and title case (S6). Examples (S2, S6, S7):
- "Know what your agents are really doing"
- "Continuously improve agent quality"
- "Your application performance is never impacted."
- "We will not train on your data"
- "How we rebuilt LangSmith Chat into a persistent agent"

### Strategic focus

Now (Dec 2026): LangSmith as the agent platform: Managed Agents (launched 2026-12-09), Engine, Sandboxes, Fleet, LLM Gateway; governance and enterprise; healthcare and life sciences, EMEA and CX agent guides; raven-1 trajectory-evaluation model (2026-12-16) (S1, S6, S7). Series C of $300M announced 2026-11-13 aimed at LangSmith (S4, S8).

### CTA patterns

"Start building" (smith.langchain.com sign-up) and "Get a demo" (contact sales) on every product page; "Get started tracing your app" (docs); secondary "Learn about eval techniques". Promo: new users build free through 12/31 (S2, S7).

### Audiences

AI and agent engineering teams, developers, product and domain experts who review agent output, enterprises with data-residency or self-hosting needs (S3). Named customer industries: fintech, software, travel, healthcare and life sciences, logistics, telecom (S1).

## Products

### LangSmith Platform (`langsmith-platform`)

- **Category:** agent engineering platform (observability, evaluation, deployment, governance) (S1, S3).
- **Positioning:** For teams building AI agents, LangSmith gives "complete visibility into agent behavior" and a platform to run, improve and govern agents, framework agnostic (S2, S1; P1, P2).
- **USP:** Framework-agnostic observability and evaluation with fast trace queries, backed by 7K+ customers (P1, P3, P4, P5). Observed in company wording.
- **Against competitors (inferred):** LangSmith pairs framework-agnostic tracing and evals with agent deployment and governance (P1, P2, P9). By segment, from 01-competitors (2026-12-17): AI-native eval and observability: Braintrust (evaluation-first), Arize (observability plus evaluation), Galileo (positioning not verified); open-source dev-first tracing: Langfuse (open-source LLM engineering platform), Opik and Pydantic Logfire (positioning not verified); incumbent observability: Datadog (extends APM to agent telemetry); cloud agent runtimes: Amazon Bedrock AgentCore (managed runtime for agents on any framework, supports LangGraph) and Microsoft Foundry (hosted agents with Entra identity). Rivals in the first two segments cover the same eval and tracing job; LangSmith's difference there is the combined run, improve and govern scope (inferred, no competitor feature comparison made).
- **Audience:** AI/ML and platform engineers, agent developers, product and domain reviewers; startups to enterprises (S3, P6, P7).
- **Core messages:**
  - See what agents do in production: framework agnostic tracing, no performance impact (P2, P8)
  - Fast search across millions of traces: 6x to 15x query speedups (P5)
  - Improve quality continuously: offline and online evals, CI/CD gates, human annotation (P9)
  - Trusted at scale: 7K+ customers, 5 of the Fortune 10 (P3, P4)
  - Start free: Developer tier at $0, Plus at $39 per seat, build free through 12/31 (P10, P11, P12)
  - Customer outcomes: Klarna 80% faster resolution; Workday five months to under a day (P13, P14)
- **Proof strength:** mixed. Most core messages have current proof from the company's own pages, but customer outcomes are company-reported and the 12/31 promo expires in 14 days.
- **Last checked:** 2026-12-17, runs/example-langchain-langsmith-platform (full audit).

## Proof points

| ID | Product | Claim | Exact quote | Source | Date | Status |
|---|---|---|---|---|---|---|
| P1 | langsmith-platform | Visibility into agent behavior | "LangSmith Observability gives you complete visibility into agent behavior." | S2 | 2026-12-17 | current |
| P2 | langsmith-platform | Framework agnostic | "framework agnostic and works no matter how you build your agent" | S2 | 2026-12-17 | current |
| P3 | all | 7K+ LangSmith customers | "7K+ active LangSmith customers" | S1 | 2026-12-17 | current |
| P4 | langsmith-platform | Fortune 10 reach | "5 of the Fortune 10 are LangSmith customers" | S1 | 2026-12-17 | current |
| P5 | langsmith-platform | SmithDB query speedups | "Sub-second performance across millions of traces" (trace query 12x, 860ms to 71ms; full-text search 15x) | S2 | 2026-12-17 | current |
| P6 | all | Open-source scale | "350M+ monthly open source downloads" | S1 | 2026-12-17 | current |
| P7 | all | 150.9k GitHub stars on langchain repo | "150.9k" stars | S5 | 2026-12-17 | current |
| P8 | langsmith-platform | No performance impact | "Your application performance is never impacted." | S2, S3 | 2026-12-17 | current |
| P9 | langsmith-platform | Evals offline, online, in CI/CD | "Run evals before and after shipping" | S3 | 2026-12-17 | current |
| P10 | langsmith-platform | Free Developer tier | "$0 / seat per month", up to 5k base traces, 1 seat (corrected from the verifier's read of the pricing page, 2026-12-17) | S9 | 2026-12-17 | current |
| P11 | langsmith-platform | Plus plan price | "$39 per seat per month", up to 10k base traces | S9 | 2026-12-17 | current |
| P12 | langsmith-platform | Free build promo | "New users can build for free through 12/31" | S2, S7 | 2026-12-17 | current (ends 2026-12-31) |
| P13 | langsmith-platform | Klarna outcome | Verbatim, home page: "Klarna's AI assistant reduced case resolution time by 80% with LangSmith". The customer story (https://www.langchain.com/blog/customers-klarna, 2025-02-12) words it differently: "Reduced average customer query resolution time by 80%" (first part only read). Use the home-page wording; do not write "80% faster". | S1 | 2026-12-17 | current |
| P14 | langsmith-platform | Workday deployment time | Verbatim, Series C post: "Workday uses LangSmith to run and govern agents across the organization," "reducing the time to deploy a new agent from five months to under a day." (fetch returned the two fragments separately; join not confirmed, quote each as shown). Home page has only a Workday logo. | S4 | 2026-11-13 | current |
| P15 | langsmith-platform | Data not used for training | "We will not train on your data" | S2 | 2026-12-17 | current |
| P16 | all | Funding | "$300M Series C at a $3B valuation" | S4 | 2026-11-13 | current |
| P17 | langsmith-platform | Startup credits | "up to $10,000 in credits" for VC-backed startups | S9 | 2026-12-17 | current |

## Channel presence

| Channel | Status | Last post / detail |
|---|---|---|
| Website and blog | active | several posts per week; latest 2026-12-16 (S6) |
| Newsroom | none found | no press page; funding news is on the blog (S6, S4) |
| GitHub (langchain-ai/langchain) | active | 150.9k stars, 25.3k forks, 17,419 commits; last commit date not read (S5) |
| Hugging Face | none found | not checked beyond site links (Company profile lists no community channels) |
| LinkedIn | not read | From public LinkedIn data. Connect LinkedIn Ads or a LinkedIn analytics tool for more depth. |
| X | not read | From public X data. Connect an X analytics tool for more depth. |
| YouTube | link on site | From public YouTube data. Connect YouTube Analytics for more depth. |
| Reddit | not read | From public Reddit data. Connect a Reddit tool for more depth. |
| Events | active | LangSmith Hands-on Labs (Jan 13), healthcare roundtable (Jan 20), both virtual (S7) |

## Inconsistencies

- Free-tier trace limit is 5k per month on the pricing page, but "Free for new users until 12/31" is a promo, so the post-promo free offer is unclear (S9).
- Home page lists "Max Agency" podcast and Academy; no dates seen, so freshness unknown.

## Changes since last audit

First audit; no baseline.

## Gaps

- Competitor line pending: 01-competitors.json did not exist.
- cl-time call was blocked by the guard; time was not checked.
- Social channels and Hugging Face not read (RV1, public only).
- Gating of resources not stated on the page; customer-story figures not verified on their own pages.
- Industry and product row in inputs.md are not found; the coordinator merges them.

## Sources

- S1: https://www.langchain.com/ (2026-12-17)
- S2: https://www.langchain.com/langsmith/observability (2026-12-17)
- S3: https://www.langchain.com/langsmith/evaluation (2026-12-17)
- S4: https://www.langchain.com/blog/series-c (2026-11-13)
- S5: https://github.com/langchain-ai/langchain (2026-12-17)
- S6: https://www.langchain.com/blog (2026-12-17)
- S7: https://www.langchain.com/blog/langsmith-managed-agents (2026-12-09)
- S8: https://unite.ai/langchain-secures-300m-series-c-at-3b-valuation-for-agent-governance (press coverage)
- S9: https://www.langchain.com/pricing (2026-12-17)
- S10: https://www.langchain.com/resources (2026-12-17)
