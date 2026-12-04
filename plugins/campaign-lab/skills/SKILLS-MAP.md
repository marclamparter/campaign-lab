# Skills map

Which skills each Campaign Lab step and agent preloads, which skills we still write, and which rules go into agent files instead. Updated 2026-12-05 (V103: each agent preloads only the skills it uses; `ads`, `ab-testing` and `content-strategy` removed as unused).

## Installed skills

| Skill | Source | Version | Where |
|---|---|---|---|
| `marketing:campaign-plan`, `marketing:brand-review`, `marketing:draft-content`, `marketing:content-creation`, `marketing:performance-report`, `marketing:competitive-brief`, `marketing:seo-audit`, `marketing:email-sequence` | Anthropic Marketing plugin, `anthropics/knowledge-work-plugins` | 1.2.0 (marketplace commit `0e0fcac`) | Plugin, enabled at project scope in `.claude/settings.json` |
| `competitor-profiling` | coreyhaines31/marketingskills | 2.1.9 | `${CLAUDE_PLUGIN_ROOT}/skills/competitor-profiling/` |
| `reverse-engineer-marketing` (incl. `scripts/teardown.mjs`) | coreyhaines31/marketingskills | 1.2.0 | `${CLAUDE_PLUGIN_ROOT}/skills/reverse-engineer-marketing/` |
| `customer-research` | coreyhaines31/marketingskills | 2.0.8 | `${CLAUDE_PLUGIN_ROOT}/skills/customer-research/` |
| `ad-creative` | coreyhaines31/marketingskills | 2.13.5 | `${CLAUDE_PLUGIN_ROOT}/skills/ad-creative/` |
| `copywriting` | coreyhaines31/marketingskills | 2.3.6 | `${CLAUDE_PLUGIN_ROOT}/skills/copywriting/` |
| `social` (trimmed: `platforms`, `post-templates`, `carousel-frameworks`, `platform-limits` references only) | coreyhaines31/marketingskills | 2.6.0 | `${CLAUDE_PLUGIN_ROOT}/skills/social/` |

The community skills are copies of marketingskills commit `5b2b400` (MIT, see `LICENSE-marketingskills.txt`). Each copy has a source line and a "Campaign Lab adaptations" block at the top of its `SKILL.md`; the upstream text below it is unchanged. To update one, copy the new upstream version and re-apply the block. Never edit the upstream repo.

The Marketing plugin also declares MCP connectors (Ahrefs, Similarweb, HubSpot, Supermetrics and others). None are signed in. Until a paid search tool is connected, the market researcher uses Google Trends and public sources, labelled as proxies (see R4).

## Organic side (vetted 2026-11-21)

Candidates from marketingskills commit `5b2b400` (same commit and licence as the installed copies). None ships a script. `content-strategy` and `social` were approved and installed on 2026-11-21 (adaptations in each `SKILL.md`); the others are not installed.

| Skill | Version | Verdict | Would go to | Adaptations needed |
|---|---|---|---|---|
| `social` | 2.6.0 | Installed 2026-11-21, trimmed | strategist (cadence, company page vs personal), copywriter (LinkedIn post copy, no AI tells) | Never publish or schedule ("Publishing From Your Agent" off); no DMs or comments on others' posts; cadences, "links kill reach" and the 1,200–1,500 character rule are practitioner claims, not reach data for the simulation; not copied: `listening.md` and `listening-sources-template.md` (curl recipes), `reverse-engineering.md` (Apify and PhantomBuster scraping), `ship-post.md` (compose links), `chinese-platforms.md`, `short-form-video.md`, `x-algorithm.md` |
| `seo-audit` (community) | 2.2.9 | Not now | (brand auditor, later) | Technical and on-page audit; overlaps `marketing:seo-audit`. Its hreflang section fits a later multi-country audit of a company's site (e.g. country domains such as .co.uk and .com) |
| `ai-seo` | 2.12.7 | Not now | (market researcher, later) | 190 KB, mostly AI-citation optimisation; useful later for the AI-answers downside, not needed for the model |
| `programmatic-seo` | 2.1.3 | No | | Pages at scale; out of scope |

No dedicated keyword-planning skill exists in the repo: keyword planning is covered by `marketing:seo-audit` in keyword-research mode, under the R4 and R12 labelling rules.

### What `marketing:seo-audit` does without a paid connector

Checked 2026-11-21 (plugin 1.2.0). Without Ahrefs, Similarweb or another SEO connector it falls back to web search and page fetches:

- **Can:** keyword ideas and question keywords ("People also ask"), intent classification, **relative** demand (high / medium / low) and difficulty (easy / moderate / hard) as judgements; on-page checks of fetched pages (title, meta, H1–H3, internal links, alt text, URLs); content gaps by reading competitors' sites and blogs; basic technical checks (robots.txt, sitemap, canonicals, HTTPS); a qualitative competitor comparison (content depth, publishing frequency, SERP features seen in a search).
- **Cannot:** absolute search volumes, difficulty scores, rankings at scale or over time, backlinks and domain authority, organic traffic. Schema markup injected by JavaScript is invisible to fetches (the community skill warns about this too).
- **For Campaign Lab:** its volume and difficulty ratings are `inferred` or `proxy`, never volumes for `simulate.py`. Volumes come from a source that publishes them, a keyword export the user provides (Google Keyword Planner or Search Console), or a connected SEO tool. Its closing "Would you like me to…" questions are skipped: agents never ask the user.

## Step → agent → skills

| Step | Agent (model) | Preloaded skills | Used for |
|---|---|---|---|
| 1 Competitors | competitor scout (Sonnet) | `competitor-profiling` | Dated profiles, observed vs inferred, channel focus |
| 2 Content | content analyst (Sonnet) | `reverse-engineer-marketing` | PESO scan, homepage history (at most 2), GitHub stars (`adoption`) |
| 3 Ads | ads analyst (Sonnet) | `reverse-engineer-marketing` | Ad-library links (`teardown.mjs ads`) |
| 4 Market | market researcher (Sonnet) | `customer-research`, `marketing:seo-audit` | Buyer language by role, keywords and content gaps, SEO in organic and mixed runs |
| 5 Brand | brand auditor (Sonnet) | `marketing:brand-review` | Voice and claim review method |
| 6 Strategy | strategist (Opus) | `campaign-simulation` | The balance input, funnels and channels as simulation options |
| 6a Challenge | challenger (Opus) | `campaign-simulation` | Balance inputs for bolder options |
| 7 Copy | copywriter (Sonnet) | `copywriting` | Mock-up copy, landing page, CTA; limits read from `ad-creative/references/` and `social/references/platform-limits.md` |
| 7 Verify | verifier (Haiku) | `marketing:brand-review` | Supportable claims, brand fit |
| 8 Media plan | media planner (Sonnet) | `campaign-simulation` | The simulation input, its limits and summary |
| 8 Simulate, 9 Monitor | `cl-simfiles` (code, V88) | – | `simulate.py` summary and day by day |
| 10 Recommend | `/campaign-lab:run` coordinator | – | Recommendation from the simulation files |

In agent frontmatter, plugin skills are named with the prefix (`marketing:brand-review`); project skills by folder name (`copywriting`).

## Skills we still write

Only two, both built 2026-11-20 (`campaign-simulation`, `campaign-lab`). Everything else is a rule inside the agent file (next section).

| Skill | Why it is a separate skill |
|---|---|
| `campaign-simulation` | Wraps `cl-simulate`, which the simulator and the monitor both use: funnel up to the MQL with cost per MQL as the main metric (pipeline value only as an optional view, never revenue), Beta/log-normal, 1,000+ runs, P10/P50/P90, local-market adjustment, sensitivity check, diminishing returns, fatigue and stop rules as model inputs. One shared skill keeps both agents on the same model and assumptions. |
| `campaign-lab` (coordinator) | Runs the agents in order, merges wave-1 rows into the inputs file (`cl-merge`), owns the three checkpoints, records ratings in `learnings.md`, keeps `state.json` for resume, writes the final recommendation and wrap-up. |

## Rules that go inside agent files

Each rule is written into the matching agent file in the build step for that agent. Keep them short; move long reference material into a separate file the agent reads only when needed.

| # | Rule | Goes into |
|---|---|---|
| R1 | Output format: `NN-step.md` + `NN-step.json` (key numbers, decisions, sources, status); every claim with source link, date and short quote. | Every agent file |
| R2 | Activity score: volume × quality (1–5 on depth, proof, format effort, relevance, response) + trend; 90/30-day windows; spikes flagged; proxies labelled. | content analyst |
| R3 | Ad-library scan: read LinkedIn, Google Ads Transparency and Meta libraries by hand; record ad count, formats, message, CTA, run length, 90/30-day split; "no ads found in [library, filter, date]" rather than "no ads". | ads analyst |
| R4 | Search demand for DE/AT/CH over 12 months: use Google Trends and public sources (Google autocomplete and "People also ask", Reddit and forum questions, trade-media topics, competitor keyword use), each **labelled as a proxy**, until a paid tool (Ahrefs, Similarweb, Keyword Planner with an account) is connected. No invented search volumes. | market researcher |
| R5 | Channel benchmarks in `benchmarks/channels.md`: CPC, CPM, CTR, CPL ranges with source and date, US vs local-market flag, trade-media effective CPM. | market researcher (adds), media planner (reads) |
| R6 | Brand audit: extract positioning, narrative, messages, proof points, tone, CTA patterns and audiences from the company's own channels into `companies/<company>/brand.md`. | brand auditor |
| R7 | Claim trace: every claim in `07-copy.md` maps to a line in `companies/<company>/brand.md` or a cited source; advertising-law check on comparisons (inputs file §5, e.g. the FTC Act in the US, the UWG in Germany); spot-check research claims. | verifier |
| R8 | Budget options: playbook §6 ceiling (target cost per MQL) and floor, 2–3 options with a test budget first. | media planner |
| R9 | Monitor play-out: A/B winner only with enough simulated volume, ad fatigue, agreed stop rules, trigger points. | monitor |
| R10 | Final recommendation format and wrap-up. | `campaign-lab` skill |
| R11 | Weekly watch: changes since last week, activity score, spikes, stored with date and source as a baseline. Scan on Haiku; flagged spikes and major changes get a short Sonnet review before the weekly report. Rules in `${CLAUDE_PLUGIN_ROOT}/reference/weekly-watch.md`. | content analyst, ads analyst and market researcher (watch section), run by the weekly schedule |
| R12 | Channel mode (paid, organic, mixed) and organic rules (playbook §6a): cost is time, company page vs personal profiles, 6–12 months with a slow SEO ramp, conservative rankings, intent before volume, downside scenario, leading indicators labelled, vendor claims labelled. Every step JSON records the mode. | coordinator, market researcher, strategist, media planner, simulator, monitor |

## Security notes

- Only `reverse-engineer-marketing` ships a script (`scripts/teardown.mjs`). Vetted 2026-11-20: Node built-ins only, no child processes or `eval`, file writes only to `--out`. Network calls go to Wayback, crt.sh, GitHub API, job boards, SEC and, only with a key, ScrapeCreators. Re-vet after any update.
- `ad-creative/references/generative-tools.md` contains example `curl`/`npx` calls to image and video APIs. They are documentation, not run, and out of scope (visuals are placeholders).
- Agent `tools` should stay least-privilege: only agents that run a script get `Bash` (content and ads analyst: `teardown.mjs`; simulator and monitor: `simulate.py`). `${CLAUDE_PLUGIN_ROOT}/scripts/guard_write.py` limits each agent's writes and commands; `sc-ads` and `filings` are blocked there.
