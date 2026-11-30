# Perplexity: brand file

Last updated: 2026-11-30 (run `runs/example-perplexity-search-api`, quick update of the 2026-11-30 audit from `the earlier full run (2026-11-30)`, public research only). Written by the brand auditor (step 5).

This is the only source of claims about the company for the copywriter and verifier. Cite proof points by ID (P1, P2, ...). Do not use anything marked `dated` or `unclear` without the stated fix. Readers use the **Brand** section plus the section of the run's product.

**Read this first (RB-F1):** the product is the **Perplexity Search API** (slug `search-api`) on the **Perplexity API Platform** (Agent API, Search API and five more APIs behind one key) [S2]. Note: Sonar was retired on 27 Sep 2026 [S7]. The product section below describes what a developer buys today. Copy must not sell the earlier API as a current product (P18).

**Industry:** AI search and developer APIs: answer-engine company with a web-grounded API platform (inferred from [S2], [S3]).

## Brand

Company level: true for every product line. The consumer homepage could not be read (JavaScript shell, no text); brand-level wording below comes from the developer platform, docs, blog and the startups page.

### Positioning

- For developers and product teams building agents, in-product answers and research workflows: "Real-time, web-wide research and Q&A capabilities for your products." [S1] (P1)
- How: "seven APIs that share one API key and one host" [S2] (P2); "Production-grade primitives. Fully composable." [S3] (P3). Source-cited responses and web access are built in [S3] (observed; wording paraphrased by the fetch tool).
- Consumer side, as stated on perplexity.ai/startups: "free to use for core search"; Pro $20/month or $200/year; Enterprise "available on request" [S26] (paraphrased by the fetch tool; not a proof point).

### Narrative

Problem → change → solution, from the Agent API launch post (2026-08-13) [S15] (observed, summarised by the fetch tool; wording is not a quote):

- **Problem:** the earlier API bundled reasoning depth, search behaviour and cost into fixed tiers that teams hardcoded; current, cited answers also meant stitching together a search provider, model host, tool runtime and orchestration layer.
- **Change:** one surface with effort presets (fast to xhigh, later ultra), re-tuned with each frontier model release, tools built on "Search as Code".
- **Solution:** better answers per dollar, one stack for research agents, in-product answers and workflow automations.
- Since then the story widened from "answers" to "primitives": Search, Context, Orchestrator, Embeddings, Decisions and Monitor APIs (changelog, Oct to Nov 2026) [S9].

### Tone of voice

- Address: informal "you"; English has no formal/informal split. Developer-to-developer.
- Confident, technical, evaluation-led: claims come with benchmark names, costs per query and trade-offs; short declarative sentences; few adjectives; no hype words or exclamation marks seen.
- Avoids: customer quotes, named case studies in the blog, superlatives without a benchmark next to them.
- Examples (exact):
    - "The live web always knows how things turned out." [S16]
    - "Without a cutoff, the model can simply look up the answer." [S16]
    - "Budget is the central tradeoff: more steps mean better answers, and every step incurs costs." [S17]
    - "Production-grade primitives. Fully composable." [S3]
    - "Real-time, web-wide research and Q&A capabilities for your products." [S1]

### Strategic focus

- Agent API as the main surface (the earlier API retired 2026-09-27) [S7], [S15]; effort levels re-tuned 2026-11-05 [S17].
- New primitives in the last 60 days: Context API (priced $1.00 per 1,000 URLs), Monitor API, Orchestrator API out of private preview, Decisions API v1.3 with web grounding, Time Machine (date-cutoff search up to 365 days) [S9], [S19].
- Enterprise angle in blog topics: orchestration layer, RAG as a service, data enrichment (Nov 2026) [S18].
- Distribution beyond the console: Stripe Projects and AWS Marketplace [S13], [S14].
- Research and open source as credibility: Decider and embedding models on Hugging Face, SPACE sandbox on GitHub [S20], [S21].

### CTA patterns

- Developer platform page: "Start building" (console.perplexity.ai), "Read the docs", "Open the playground", "View the SDKs", "Explore [Agent / Search / Orchestrator / Embeddings / Decisions] API" [S3].
- Sales: "Talk to sales", "See a demo" (repeated on blog posts and the startups page) [S3], [S15], [S16], [S26].
- Consumer: "Try Perplexity", "Start free" [S26].
- Blog posts end with docs links and, on rate-limit topics, "contact the API team" [S16], [S17].
- Self-serve is the default: key, buy credits, call. No gated white paper found.

### Audiences

Speaks to developers and AI engineers building research agents, in-product answers and automations [S15]; enterprise teams (orchestration, RAG, enrichment topics) [S18]; startups (startups page, program unconfirmed) [S26]. Customer logos on the platform page: NationGraph, Apollo, Maeil Business Newspaper, Clinikally, Combinely, Fintool, Zoom, Rox, SAP, Lee Enterprises, Findly, Metal AI, Model ML [S3]; no industries, sizes or quotes stated (P15). Company size and industry targeting are not stated on any page read.

## Products

### Perplexity Search API (`search-api`)

- **Category:** search-grounded AI API for developers: web search, page fetch and LLM agents behind one key. The earlier API for this use case was retired 2026-09-27 and is now served by the Agent API and Search API [S7], [S15]. Source: [S2], [S3].
- **Positioning:** for developers who need current, cited web answers inside their product or agent, one API key that searches the web, reads pages and reasons over them: "Real-time, web-wide research and Q&A capabilities for your products." (P1, P2, P3). The earlier API's name is retired (P18).
- **USP:** one key and one bill for search, page fetch and model calls, with accuracy per dollar that Perplexity's own benchmarks put ahead of every tier of the earlier API (P2, P4, P5, P6). Vendor-published benchmarks, no independent check; P4 and P5 are dated and the comparison matters only to existing users of the earlier API.
- **Against competitors (inferred):** Inferred, from 01-competitors (run 2, 2026-11-30), 11 competitors in 3 segments. (1) Search and grounding APIs for agents (Tavily, Exa, Parallel, Amazon Bedrock AgentCore Web Search): same developer buyer and a like-for-like search call; price does not separate them, since Parallel says its $1 and $5 per 1,000 tiers match Perplexity's list prices (01-F3, vendor claim), Exa Lite is $4 per 1,000 (01-F4) and Amazon's new Web Search API (GA 2026-11-10) is $7 per 1,000 queries (01-F2, S30); Perplexity's difference is one key and one bill for search, page fetch and model calls (see USP, inferred). (2) Frontier-model APIs with built-in web search (OpenAI, Anthropic, Google (Gemini API), xAI): search is a tool inside the model vendor's API, with Anthropic at $10 and Google at $14 per 1,000 plus tokens (01-competitors S14, S15) against Perplexity's $5.00 per 1,000 requests (P7); Perplexity is a search-first API not tied to one model. (3) AI search engines' developer APIs (Brave, You.com, Kagi): closest in offering (own-index search and cited answers), so the difference is the Agent API and page fetch behind the same key, which is inferred and not shown by any competitor evidence; Kagi has the lowest confidence (pricing and docs only). Only the competitor findings and Perplexity's own proof points are used; no claim of superiority is made.
- **Audience:** developers and AI engineers; product teams adding answers or research to an app; teams migrating off the earlier API. Industries and company size are not stated by Perplexity (named logos in P15 are unclear). Roles inferred from the docs and cookbook (agents, RAG, monitoring, data enrichment, coding agents).
- **Core messages:**
    - One API key for web search, page fetch and agents (P1, P2, P3).
    - Higher accuracy at lower cost per request than the earlier API's tiers (dated, P4, P5); effort levels you can tune and that improve over time (P6).
    - Pay as you go: no subscription, buy credits, usage tiers rise with total credits purchased (P8, P7, P10, P16).
    - Fresh, controllable web data: Fast Search at $1.00 per 1K requests, date cutoff with Time Machine (P23, P7, P11).
    - Quick to start: quickstart, 46 cookbook examples, Python SDK (P13, P14).
- **Proof strength:** mixed. Pricing, docs and tooling are current and quotable, but the performance claims are vendor benchmarks against the earlier API (retired 27 Sep 2026, dated P4, P5), no customer quote or case study exists (P15 unclear), the sign-up credit has no stated amount and the startup credit is unconfirmed (P20). MQL risk: an MQL is a sign-up that buys credits (a lead is an API sign-up with an API key), and sign-up credits alone do not unlock the Agent API (P9), so the purchase step needs a clear path (P16, P10).
- **Last checked:** 2026-11-30, run example-perplexity-search-api (quick update: pricing page, changelog, developer resources list and console re-read; blog, GitHub, Hugging Face and docs pages not re-checked, see the earlier full audit in the earlier full run (2026-11-30)).

## Proof points

Only these may be used as claims. Status: `current` = seen on a live company page this run; `dated` = older than the current generation or superseded; `unclear` = conflicting or unexplained. Quotes marked (tool) were summarised by the fetch tool and are not verbatim page text; the verifier should re-read the page.

| ID | Product | Claim | Exact quote | Source | Date | Status |
|---|---|---|---|---|---|---|
| P1 | all | Platform positioning | "Real-time, web-wide research and Q&A capabilities for your products." | S1 | 2026-11-30 | current |
| P2 | all | Seven APIs, one key, one host | "The Perplexity API Platform is seven APIs that share one API key and one host." | S2 | 2026-11-30 | current |
| P3 | search-api | Platform tagline | "Production-grade primitives. Fully composable." | S3 | 2026-11-30 | current |
| P4 | search-api | Agent API `low` beats the earlier API (retired 27 Sep 2026) deep-research tier on BrowseComp (48.67% vs 29.10%) and DSQA (64.90% vs 48.94%) at 1-2% of the cost per request; vendor-published | "1-2%" of its per-request cost (tool) | S8 | 2026-11-30 | dated |
| P5 | search-api | Agent API `xhigh` 85.33% on BrowseComp, against the earlier API (retired 27 Sep 2026); vendor-published | "nearly three times the best Sonar model" (tool) | S8 | 2026-11-30 | dated |
| P6 | search-api | Effort levels are re-evaluated and updated (2026-11-05) | "Perplexity evaluates and updates each level over time to deliver the best research at, or below, its current cost." (tool) | S17 | 2026-11-05 | current |
| P7 | search-api | Search API standard $5.00 per 1K successful requests (the Fast Search rate is P23) | "Standard: $5.00 per 1K successful requests" (tool) | S4 | 2026-11-30 | current |
| P8 | search-api | Pay as you go, no subscription | "You do not need a subscription." | S6 | 2026-11-30 | current |
| P9 | search-api | Sign-up credits do not unlock the Agent API, Orchestrator or batch; expire after 60 days; amount not stated | "Sign-up credits alone do not unlock the Agent API." | S9 | 2026-11 | current |
| P10 | search-api | Usage tiers by total credits purchased: Tier 0 $0, Tier 1 $50+, Tier 2 $250+, Tier 3 $500+, Tier 4 $1,000+, Tier 5 $5,000+; tiers never downgrade | "Tiers never downgrade." (tool) | S11 | 2026-11-30 | current |
| P11 | search-api | Time Machine adds a date cutoff to Search and Context APIs (up to 365 days back) | "Time Machine adds a date cutoff to the Search API and Context API so agents see the web as it was." (tool) | S18 | 2026-11-25 | current |
| P12 | search-api | Time Machine pages carry a publication date 98.8% to 99.5% of the time vs 66.1% to 77.7% for a named competitor; vendor test, comparative | not verbatim (tool) | S16 | 2026-11-25 | unclear |
| P13 | search-api | 46 cookbook examples; API cookbook repo "A collection of projects and guides with Perplexity's API Platform" (203 stars, MIT) | "A collection of projects and guides with Perplexity's API Platform" | S10, S22 | 2026-11-30 | current |
| P14 | search-api | Python SDK, Apache-2.0, `pip install perplexityai`, 86 stars | "pip install perplexityai" (tool) | S23 | 2026-11-30 | current |
| P15 | search-api | 13 customer logos shown (NationGraph, Apollo, Zoom, SAP, others); no quote, case study or stated relationship | list of names (tool) | S3 | 2026-11-30 | unclear |
| P16 | search-api | Prepaid credits; Stripe Projects needs a $10 minimum initial credit purchase | "Perplexity API usage is prepaid: you buy credits, usage draws the balance down." | S13 | 2026-11-30 | current |
| P17 | search-api | AWS Marketplace: 1 credit = $1, from $1,000, credits do not expire; refund within 14 days if unused | "Purchase alone does not provision a Perplexity API organization, project, or credits." | S14 | 2026-11-30 | current |
| P18 | search-api | The earlier API's chat completions retired (27 Sep 2026); requests reformulated to the Agent API. Any product claim about the earlier API is dated | "Sonar Chat Completions support ended on September 27, 2026" (tool) | S7 | 2026-09-27 | current (as a constraint) |
| P19 | search-api | Agent API low preset: about 7x BrowseComp vs the earlier API's pro tier (retired 27 Sep 2026), about $0.05 per query (Aug 2026 configuration, re-tuned 2026-11-05) | not verbatim (tool) | S15 | 2026-08-13 | dated |
| P20 | search-api | "Perplexity for Startups": $5,000 API credits plus six months Enterprise Pro, via startup partners (2025 reports); perplexity.ai/startups does not mention it | not on Perplexity's own page | S27, S28 | 2025-04 | unclear |
| P21 | all | GitHub org: 63 public repos; SPACE 2,166 stars, numbat 1,187, pplx-kernels 622, search_evals 282 | "Sandboxes for running agent and user code in isolation" (tool) | S20 | 2026-11-30 | current |
| P22 | all | Hugging Face `perplexity-ai`: 31 models, 5 datasets; Decider and embedding models | model list (tool) | S21 | 2026-11-30 | current |
| P23 | search-api | Search API with Fast Search: $1.00 per 1K requests (`search_type: "fast"`), next to the $5.00 standard; same response format, lower latency. Not new: the changelog dates Fast Search to Sep 2026 | "Search API with Fast Search: $1.00 per 1K requests" (tool, pricing page); "Fast Search costs $1.00 per 1,000 Search API requests." (tool, changelog) | S4, S9 | 2026-11-30 (feature since 2026-09) | current |
| P24 | search-api | Billing is per successful `POST /search` request, not per query in the request | "Search API charges for each successful `POST /search` request" (tool) | S4 | 2026-11-30 | current |
| P25 | search-api | Context API: $1.00 per 1,000 fetched URLs, failed URLs free (Nov 2026) | "$1.00 per 1,000 fetched URLs" (tool) | S9 | 2026-11 | current |

## Existing offers and lead magnets (developers)

All English. Inputs §5 leaves the main copy language as not found for the US market; English is assumed, so `language_gap` is null on every offer (F2) until the company confirms the copy language. All 16 offers re-listed in `05-brand.json` → `data.offers` (last seen 2026-11-30); Fast Search is a price point of the pay-as-you-go offer (P23), not a separate offer. Checked this run: pricing page, changelog, console landing page (shows only the title, so the sign-up credit and Playground gating stay unverified). The other offers keep their earlier check; not re-opened.

| Offer | Type | Link | Gated | Note |
|---|---|---|---|---|
| API Console sign-up and API key ("Start building") | sign-up | https://console.perplexity.ai | yes (account) | the run's lead event |
| Sign-up credit | free credits | https://docs.perplexity.ai/docs/getting-started/projects.md | yes | "some new accounts" only; amount not stated; expires after 60 days; does not unlock Agent API (P9) |
| Quickstart | docs | https://docs.perplexity.ai/docs/getting-started/quickstart | no | |
| API Playground | playground | https://console.perplexity.ai/project/playground/search | assumed yes (console) | link from [S3]; login not verified |
| Cookbook (46 examples) | cookbook | https://docs.perplexity.ai/docs/cookbook/index.md | no | |
| API cookbook repo | open source | https://github.com/perplexityai/api-cookbook | no | |
| Community Showcase | community | https://docs.perplexity.ai/docs/cookbook/showcase/index.md | no | PR-based submission |
| Python SDK | SDK | https://github.com/perplexityai/perplexity-py | no | |
| Pay-as-you-go pricing | pricing | https://docs.perplexity.ai/docs/getting-started/pricing.md | no | no subscription |
| Usage tiers 0 to 5 | pricing tiers | https://docs.perplexity.ai/docs/admin/rate-limits-usage-tiers.md | no | Tier 1 from $50 purchased |
| Stripe Projects provisioning | purchase channel | https://docs.perplexity.ai/docs/getting-started/integrations/stripe-projects.md | yes | $10 minimum |
| AWS Marketplace credits | purchase channel | https://docs.perplexity.ai/docs/resources/aws-marketplace.md | yes | from $1,000 |
| Talk to sales / See a demo | demo | https://www.perplexity.ai/api-platform | yes (form, not opened) | link is the page carrying the CTA |
| Perplexity for Startups | startup program | https://www.perplexity.ai/startups | unknown | unconfirmed: page does not mention it (P20) |
| Agent Build Night (with Codeology) | event | https://luma.com/3kx5quje | unknown | third-party listing, date not verified |
| Developer discussions | community | https://docs.perplexity.ai/docs/resources/discussions.md | no | not opened |

Hackathon: no current hackathon found on Perplexity's own channels. A 2025 hackathon for the earlier API (Devpost, $35,000 grand prize, deadline 2025-05-28) appears in third-party listings only [S30]; treat as ended.

## Channel presence

| Channel | Status | Last post / detail |
|---|---|---|
| Website, developer platform | active | api-platform page and docs live; changelog entries monthly, latest Nov 2026 [S3], [S9] |
| Docs and cookbook | active | 46 cookbook examples; docs index about 200+ pages [S5], [S10] |
| Blog (perplexity.ai/hub/blog) | active | about 5 to 10 posts per week; latest 2026-11-25; developer posts: 9 listed Aug to Nov 2026 [S18], [S19] |
| Newsroom / press page | none found | footer lists Careers, Brand Guidelines, Trust center; closest is blog category "News" [S18] |
| GitHub (perplexityai) | active | 63 public repos, several updated 2026-11-30; SPACE 2,166 stars [S20]; api-cookbook 203 stars [S22]; perplexity-py 86 stars [S23] |
| Hugging Face (perplexity-ai) | active | 31 models, 5 datasets; decider models updated about 5 days before the check; embeddings Oct 2026 [S21] |
| LinkedIn | not read | From public LinkedIn data. Connect LinkedIn Community Management API for more depth. https://www.linkedin.com/company/perplexity-ai (not opened) |
| YouTube | not read | From public YouTube data. Connect YouTube Data API v3 for more depth. Link not opened. |
| X | not read | From public X data. Connect X API for more depth. https://x.com/perplexity_ai (not opened) |
| Reddit | not read | From public Reddit data. Connect Reddit Data API for more depth. https://www.reddit.com/r/perplexity_ai (not opened) |

## Inconsistencies

- **Earlier product name vs current product (RB-F1):** the product was first set up under the earlier API's name; the docs say that API is retired and the Agent API is the surface [S7], [S15]. The Community Showcase removed projects built on it [S24].
- **Earlier-tier-to-effort mapping differs:** the docs overview maps the two lowest earlier tiers to `fast`, the reasoning tier to `low` and the deep-research tier to `high` [S7]; the launch post maps the four tiers to fast, low, medium and high [S15]; the benchmarks page uses the docs mapping [S8].
- **Retirement wording:** the docs overview says support "ended", but sync and streaming requests to the earlier API keep working while reformulated, and async requests are unsupported [S7]; the how-to guide names no deadline and calls the move optional [S25]; the launch post warns calls "will stop working" [S15].
- **Sign-up credits:** the quickstart mentions "sign-up credit" with no amount [S6]; third-party pages claim $5 to $50 credits, contradicted by others [S27]; none on Perplexity's own pages.
- **Startup program:** 2025 reports of $5,000 credits [S28]; perplexity.ai/startups no longer mentions it [S26].
- **Benchmarks drift:** August figures (P19) were superseded by the 2026-11-05 re-tune (P6).

## Changes since last audit

Run example-perplexity-search-api (quick scope, same day as the audit):

- **Fast Search at $1.00 per 1K requests next to the $5.00 standard: confirmed on the pricing page, but not new.** The changelog lists Fast Search from Sep 2026 and says the Agent API presets `low` to `xhigh` moved to it in Oct 2026 [S9]. The earlier audit had the $1.00 figure inside P7 without its own quote; it is now P23 with the exact wording. Not added as an offer: it is a price point of the pay-as-you-go offer.
- Added P24 (billing per successful request) and P25 (Context API $1.00 per 1,000 URLs).
- No developer post after 2026-11-25; no other change found. The competitor line is reset to pending (RV5).
- Unchanged: P1 to P22, the Brand section, channel presence, and the sign-up credit terms (P9).

Earlier, first audit: the baseline file was the empty template. Nothing to compare.

Checkpoint 1 (2026-11-30): product renamed to Perplexity Search API (slug `search-api`); P4 and P5 marked dated (benchmarks against the earlier API); MQL redefined as a sign-up that buys credits; competitor line filled.

## Gaps

- Consumer homepage text not readable (JavaScript shell); brand positioning is from developer pages.
- perplexity.ai/about returned 404; no newsroom or press page found.
- LinkedIn, YouTube, X and Reddit not opened (RV1); links above for a manual check.
- No customer case study, quote or named result found; customers page (/hub/customers) and /hub/pricing, /hub/workshops, /hub/academy not opened.
- Amount and eligibility of the sign-up credit: not stated.
- Startup program: terms current as of 2026 unknown; Agent Build Night date unknown.
- Whether the sign-up credit works on the Search API (it does not unlock Agent, Orchestrator or batch) is not stated; relevant to the MQL definition (a sign-up that buys credits).
- GitHub and Hugging Face commit and release dates for the SDK and cookbook repos not shown.
- Run 2 (quick): copy language not set in inputs §5 (English assumed); console sign-up page text not readable by the fetch tool; date Fast Search was added known only to the month (Sep 2026).

## Sources

S1 Overview, https://docs.perplexity.ai/docs/getting-started/overview.md (undated, 2026-11-30)
S2 Docs home, https://docs.perplexity.ai/home (undated, 2026-11-30)
S3 API Platform page, https://www.perplexity.ai/api-platform (undated, 2026-11-30)
S4 Pricing, https://docs.perplexity.ai/docs/getting-started/pricing.md (undated, 2026-11-30)
S5 Docs index, https://docs.perplexity.ai/llms.txt (undated, 2026-11-30)
S6 Quickstart, https://docs.perplexity.ai/docs/getting-started/quickstart (undated, 2026-11-30)
S7 Migrate from Sonar overview, https://docs.perplexity.ai/docs/agent-api/migrate-from-sonar/overview.md (undated, 2026-11-30)
S8 Agent API vs Sonar benchmarks, https://docs.perplexity.ai/docs/agent-api/migrate-from-sonar/benchmarks.md (undated, 2026-11-30)
S9 Changelog, https://docs.perplexity.ai/docs/resources/changelog.md (Nov 2026, 2026-11-30)
S10 Cookbook, https://docs.perplexity.ai/docs/cookbook/index.md (undated, 2026-11-30)
S11 Rate limits and usage tiers, https://docs.perplexity.ai/docs/admin/rate-limits-usage-tiers.md (undated, 2026-11-30)
S12 Projects and billing, https://docs.perplexity.ai/docs/getting-started/projects.md (undated, 2026-11-30)
S13 Stripe Projects, https://docs.perplexity.ai/docs/getting-started/integrations/stripe-projects.md (undated, 2026-11-30)
S14 AWS Marketplace, https://docs.perplexity.ai/docs/resources/aws-marketplace.md (undated, 2026-11-30)
S15 Agent API launch post, https://www.perplexity.ai/hub/blog/agent-api-one-place-to-build-with-llms-the-web-and-agents (2026-08-13, 2026-11-30)
S16 Time Machine post, https://www.perplexity.ai/hub/blog/freeze-the-web-with-perplexity-time-machine (2026-11-25, 2026-11-30)
S17 Effort levels post, https://www.perplexity.ai/hub/blog/improvements-to-every-agent-api-effort-level (2026-11-05, 2026-11-30)
S18 Blog index, https://www.perplexity.ai/hub/blog (2026-11-25, 2026-11-30)
S19 API platform resources, https://www.perplexity.ai/api-platform/resources (2026-11-25, 2026-11-30)
S20 GitHub org, https://github.com/perplexityai (undated, 2026-11-30)
S21 Hugging Face org, https://huggingface.co/perplexity-ai (undated, 2026-11-30)
S22 api-cookbook repo, https://github.com/perplexityai/api-cookbook (undated, 2026-11-30)
S23 perplexity-py repo, https://github.com/perplexityai/perplexity-py (undated, 2026-11-30)
S24 Community Showcase, https://docs.perplexity.ai/docs/cookbook/showcase/index.md (undated, 2026-11-30)
S25 Sonar migration how-to, https://docs.perplexity.ai/docs/agent-api/migrate-from-sonar/how-to.md (undated, 2026-11-30)
S26 Perplexity startups page, https://www.perplexity.ai/startups (undated, 2026-11-30)
S27 Perkstack, Perplexity API free credits (third party), https://perkstack.co/blog/perplexity-api-free-credits (2026-10-17, search snippet, 2026-11-30)
S28 American Bazaar, Perplexity for Startups (third party), https://americanbazaaronline.com/2025/04/09/perplexity-wants-to-power-the-next-big-startup-with-5000-in-ai-tools/ (2025-04-09, search snippet, 2026-11-30)
S29 Agent Build Night listing (third party), https://luma.com/3kx5quje (undated, search snippet, 2026-11-30)
S30 Perplexity hackathon listing (third party), https://allhackathons.com/hackathon/perplexity-hackathon (2025, search snippet, 2026-11-30)
