# Perplexity — business inputs

The business inputs every Campaign Lab run for this company starts from. The strategist, media planner and simulator read this file; the playbook's ceiling (§6) is the target cost per MQL below. Filled example: `companies/anthropic/inputs.md`.

- **Every value is an assumption until the company confirms it.** When a value is confirmed, change its status to `confirmed — <who/where>, <date>` and keep the old value in the change log.
- **Who edits what:** no agent edits this file. The business inputs (profile, sections 1–5, 8 and 9) change only with the user's approval, at a checkpoint or at setup. Sections 6 and 7 are filled by the `/campaign-lab:run` coordinator after wave 1, by merging the brand auditor's `05-brand.json` and the market researcher's `04-market.json` with `cl-merge`.
- **Confirmed rows are never overwritten.** A table row that contains the word `confirmed` (e.g. in its status) is left exactly as it is by the merge; only the user changes it.
- **Deal values:** Campaign Lab measures up to the MQL. Deal value and gross margin go in section 9. The break-even view uses them even as assumptions (labelled so); pipeline value and ROI are shown only once the company confirms them. Until a value is given it stays `not found`.

Last updated: 2026-11-30 (merge from runs/example-perplexity-search-api)

## Company profile

Note: Sonar, Perplexity's earlier developer API, was retired on 27 Sep 2026; the product is now the Perplexity Search API on the Perplexity API Platform.

Read by every agent to know whose campaign this is. The run's `company` is this folder's name; its `product` is one of the slugs below (or `all`).

| Field | Value | Status | Source |
|---|---|---|---|
| Company name | Perplexity | given by the user, 2026-11-30 | user at Setup |
| Slug (folder name) | perplexity | given by the user, 2026-11-30 | user at Setup |
| Website | https://www.perplexity.ai | given by the user, 2026-11-30 | user at Setup |
| Industry | AI search and developer APIs (answer engine with a web-grounded API platform) | observed — 05-brand, 2026-11-30 | the earlier full run's 05-brand.json |
| Community and developer channels to scan | none | assumption — confirm with the company | e.g. GitHub, Hugging Face for a robotics or software company |

Products (slug for the start command, one per product line):

| Slug | Product line | What it is | Category (from research) | Competitor segments (starting list) | Status | Source |
|---|---|---|---|---|---|---|
| search-api | Perplexity Search API (Perplexity API Platform) | Perplexity's web-search API for developers, part of the Perplexity API Platform (one key for Agent, Search and other APIs) | Search-grounded AI API for developers (web search, page fetch and agents behind one key) (observed — 05-brand, 2026-11-30) | not found (the competitor scout proposes them) | confirmed — user at checkpoint 1, 2026-11-30 | user at Setup; renamed at checkpoint 1 |

## 1. MQL definition (lead gen and conversion runs only)

| Value | Status | Source |
|---|---|---|
| Lead = an API sign-up (an account with an API key). MQL = a sign-up that buys credits. | confirmed — user at checkpoint 1, 2026-11-30 | user at checkpoint 1 (was: a sign-up that makes a paid API call, Setup) |

Open questions for the company: which company sizes and industries count, whether a contact-form enquiry counts as (a), and who accepts the MQL (marketing or sales).

## 2. Target cost per MQL (lead gen and conversion runs only)

| Value | Status | Source |
|---|---|---|
| €1,333 per MQL (max cost per MQL, a ceiling) | given by the user at Setup, 2026-11-30 | user at Setup (runs/example-perplexity-search-api) |

This range is the **ceiling** in playbook §6. A channel whose expected cost per MQL (P50) is above the high end is not recommended.

## 2b. Awareness and traffic targets (awareness and traffic runs only)

The campaign type drives which targets a run uses: awareness and traffic runs use these rows and never §1, §2 or §7, and no MQL gate. The max cost row is the **ceiling** in playbook §6 for these runs.

| Target | Value | Status | Source |
|---|---|---|---|
| Max cost per new visitor (awareness) or per click (traffic) | not found | assumption — confirm with the company | |
| CPM target (low–high, and the most we pay) | not found | assumption — confirm with the company | |
| Reach target (people reached in the campaign's audience) | not found | assumption — confirm with the company | |
| Frequency target (views per person over the campaign, and the weekly cap) | not found | assumption — confirm with the company | |

## 3. Test budget range

| Value | Status | Source |
|---|---|---|
| €20,000 total for the first test (fixed amount); weeks: research decides. Judged on cost per sign-up first; cost per MQL shown as a range, low confidence (user at checkpoint 1, 2026-11-30) | given by the user at Setup, 2026-11-30 | user at Setup and checkpoint 1 |

## 4. Product focus

| Value | Status | Source |
|---|---|---|
| Perplexity Search API (Perplexity API Platform) | confirmed — user at checkpoint 1, 2026-11-30 | user at checkpoint 1 |

## 5. Markets, languages and law

| Value | Status | Source |
|---|---|---|
| Markets: US | given by the user at Setup, 2026-11-30 | user at Setup |
| Main copy language: US English | confirmed — user at checkpoint 1, 2026-11-30 | user at checkpoint 1 |
| Second market language: none (or a language: the copywriter then adds a native market version next to every ad and landing-page text) | assumption — confirm with the company | |
| Data protection: US state privacy laws | confirmed — user at checkpoint 1, 2026-11-30 | user at checkpoint 1 |
| Advertising law: FTC Act; CAN-SPAM for email | confirmed — user at checkpoint 1, 2026-11-30 | user at checkpoint 1 |
| Privacy policy URL: could not be read (the form's privacy link) | to confirm, not blocking (user at checkpoint 1, 2026-11-30) | |
| Consent text for forms: could not be read (the exact wording the company uses) | to confirm, not blocking (user at checkpoint 1, 2026-11-30) | |
| Ad label: could not be read (how sponsored content is marked, e.g. "Sponsored", "Anzeige") | to confirm, not blocking (user at checkpoint 1, 2026-11-30) | |

## 6. Existing offers and lead magnets

From the **brand auditor** (step 5, `05-brand.json` → `data.offers`), merged by the coordinator after wave 1. One row per offer found on the company's own channels: lead magnets, configurator, demos, rental, trials, consultations, webinars. Empty until the first run.

| Offer | Type | Product | Link | Gated (form)? | Last seen | Status | Source |
|---|---|---|---|---|---|---|---|
| API Console sign-up and API key (Start building) | sign-up | search-api | https://console.perplexity.ai | yes | 2026-11-30 | current | https://www.perplexity.ai/api-platform (runs/example-perplexity-search-api/05-brand.json S3) |
| Sign-up credit (some new accounts, amount not stated, 60-day expiry) | free credits | search-api | https://docs.perplexity.ai/docs/getting-started/projects.md | yes | 2026-11-30 | unclear | https://docs.perplexity.ai/docs/resources/changelog.md (runs/example-perplexity-search-api/05-brand.json S9) |
| Quickstart | docs | search-api | https://docs.perplexity.ai/docs/getting-started/quickstart | no | 2026-11-30 | current | https://docs.perplexity.ai/docs/getting-started/quickstart (runs/example-perplexity-search-api/05-brand.json S6) |
| API Playground | playground | search-api | https://console.perplexity.ai/project/playground/search | unknown | 2026-11-30 | current | https://www.perplexity.ai/api-platform (runs/example-perplexity-search-api/05-brand.json S3) |
| Cookbook (46 examples) | cookbook | search-api | https://docs.perplexity.ai/docs/cookbook/index.md | no | 2026-11-30 | current | https://docs.perplexity.ai/docs/cookbook/index.md (runs/example-perplexity-search-api/05-brand.json S10) |
| API cookbook repository | open source | search-api | https://github.com/perplexityai/api-cookbook | no | 2026-11-30 | current | https://github.com/perplexityai/api-cookbook (runs/example-perplexity-search-api/05-brand.json S22) |
| Community Showcase (PR-based submission) | community | search-api | https://docs.perplexity.ai/docs/cookbook/showcase/index.md | no | 2026-11-30 | current | https://docs.perplexity.ai/docs/cookbook/showcase/index.md (runs/example-perplexity-search-api/05-brand.json S24) |
| Python SDK (perplexityai) | SDK | search-api | https://github.com/perplexityai/perplexity-py | no | 2026-11-30 | current | https://github.com/perplexityai/perplexity-py (runs/example-perplexity-search-api/05-brand.json S23) |
| Pay-as-you-go pricing, no subscription | pricing | search-api | https://docs.perplexity.ai/docs/getting-started/pricing.md | no | 2026-11-30 | current | https://docs.perplexity.ai/docs/getting-started/pricing.md (runs/example-perplexity-search-api/05-brand.json S4) |
| Usage tiers 0 to 5 (by total credits purchased) | pricing tiers | search-api | https://docs.perplexity.ai/docs/admin/rate-limits-usage-tiers.md | no | 2026-11-30 | current | https://docs.perplexity.ai/docs/admin/rate-limits-usage-tiers.md (runs/example-perplexity-search-api/05-brand.json S11) |
| Stripe Projects provisioning ($10 minimum credit) | purchase channel | search-api | https://docs.perplexity.ai/docs/getting-started/integrations/stripe-projects.md | yes | 2026-11-30 | current | https://docs.perplexity.ai/docs/getting-started/integrations/stripe-projects.md (runs/example-perplexity-search-api/05-brand.json S13) |
| AWS Marketplace credits (from $1,000) | purchase channel | search-api | https://docs.perplexity.ai/docs/resources/aws-marketplace.md | yes | 2026-11-30 | current | https://docs.perplexity.ai/docs/resources/aws-marketplace.md (runs/example-perplexity-search-api/05-brand.json S14) |
| Talk to sales / See a demo | demo | all | https://www.perplexity.ai/api-platform | unknown | 2026-11-30 | current | https://www.perplexity.ai/api-platform (runs/example-perplexity-search-api/05-brand.json S3) |
| Perplexity for Startups ($5,000 credits, unconfirmed) | startup program | search-api | https://www.perplexity.ai/startups | unknown | 2026-11-30 | unclear | https://www.perplexity.ai/startups (runs/example-perplexity-search-api/05-brand.json S26) |
| Agent Build Night with Codeology (third-party listing, date not verified) | event | search-api | https://luma.com/3kx5quje | unknown | 2026-11-30 | unclear | https://luma.com/3kx5quje (runs/example-perplexity-search-api/05-brand.json S29) |
| Developer discussions (community) | community | search-api | https://docs.perplexity.ai/docs/resources/discussions.md | unknown | 2026-11-30 | current | https://docs.perplexity.ai/docs/cookbook/showcase/index.md (runs/example-perplexity-search-api/05-brand.json S24) |

## 7. Typical cost per MQL for the company's industry, by channel (lead gen and conversion runs only)

From the **market researcher** (step 4, `04-market.json` → `data.cost_per_mql`), merged by the coordinator after wave 1. Ranges only, each with source, date and region. Most sources report cost per lead: if a cost per MQL is derived (CPL ÷ lead-to-MQL rate), say so and give both. Empty until the first run.

| Channel | Cost per MQL (low–high) | Cost per lead (low–high) | Lead-to-MQL rate used | Region | Derived or reported | Source | Date |
|---|---|---|---|---|---|---|---|
| Google Search, dev niche | $1,250–10,000 | $100–300 | 3%–8% | not stated (US-weighted assumed) | derived | https://www.idlen.io/blog/developer-advertising-benchmarks-2026/ (runs/example-perplexity-search-api/04-market.json S13) | 2026-01-20 |
| Google Search, non-branded uncrowded | $1,000–10,000 | $80–300 | 3%–8% | not stated (US-weighted assumed) | derived | https://toolradar.com/blog/cost-per-lead-benchmarks-b2b-saas (runs/example-perplexity-search-api/04-market.json S14) | 2026-04-23 |
| Google Search, non-branded crowded | $3,750–50,000 | $300–1,500 | 3%–8% | not stated (US-weighted assumed) | derived | https://toolradar.com/blog/cost-per-lead-benchmarks-b2b-saas (runs/example-perplexity-search-api/04-market.json S14) | 2026-04-23 |
| LinkedIn Ads, developer audience | $1,000–6,667 | $80–200 | 3%–8% | not stated (US-weighted assumed) | derived | https://business.daily.dev/resources/developer-paid-media-benchmarks-2026-cpm-cpc-ctr-by-channel/ (runs/example-perplexity-search-api/04-market.json S12) | 2026-10-29 |
| Native developer platforms and newsletters | $625–5,000 | $50–150 | 3%–8% | not stated (US-weighted assumed) | derived | https://www.idlen.io/blog/developer-advertising-benchmarks-2026/ (runs/example-perplexity-search-api/04-market.json S13) | 2026-01-20 |
| Newsletter, lead-gen placement | $313–5,000 | $25–150 | 3%–8% | not stated (US-weighted assumed) | derived | https://toolradar.com/blog/cost-per-lead-benchmarks-b2b-saas (runs/example-perplexity-search-api/04-market.json S14) | 2026-04-23 |
| Newsletter, primary ad (mid-tier) | $80–400 | could not be read | could not be read | not stated (US-weighted assumed) | reported | https://toolradar.com/blog/cost-per-lead-benchmarks-b2b-saas (runs/example-perplexity-search-api/04-market.json S14) | 2026-04-23 |
| In-IDE ads (developer-native) | $225–967 | $18–29 | 3%–8% | not stated (US-weighted assumed) | derived | https://www.idlen.io/blog/developer-advertising-benchmarks-2026/ (runs/example-perplexity-search-api/04-market.json S13) | 2026-01-20 |
| Reddit Ads | $1,875–26,667 | $150–800 | 3%–8% | not stated (US-weighted assumed) | derived | https://toolradar.com/blog/cost-per-lead-benchmarks-b2b-saas (runs/example-perplexity-search-api/04-market.json S14) | 2026-04-23 |
| X Ads | $6,250–83,333 | $500–2,500 | 3%–8% | not stated (US-weighted assumed) | derived | https://toolradar.com/blog/cost-per-lead-benchmarks-b2b-saas (runs/example-perplexity-search-api/04-market.json S14) | 2026-04-23 |
| Content / SEO (organic, amortized) | $6,250–100,000 | $500–3,000 | 3%–8% | not stated (US-weighted assumed) | derived | https://toolradar.com/blog/cost-per-lead-benchmarks-b2b-saas (runs/example-perplexity-search-api/04-market.json S14) | 2026-04-23 |
| In-IDE ads (cost per sign-up) | per sign-up only | $18–29 | not found | not stated (US-weighted assumed) | reported | https://www.idlen.io/blog/developer-advertising-benchmarks-2026/ (runs/example-perplexity-search-api/04-market.json S13) | 2026-01-20 |
| Newsletter, lead-gen placement (cost per sign-up) | per sign-up only | $25–150 | not found | not stated (US-weighted assumed) | reported | https://toolradar.com/blog/cost-per-lead-benchmarks-b2b-saas (runs/example-perplexity-search-api/04-market.json S14) | 2026-04-23 |
| LinkedIn Ads, developer audience (cost per sign-up) | per sign-up only | $80–200 | not found | not stated (US-weighted assumed) | reported | https://business.daily.dev/resources/developer-paid-media-benchmarks-2026-cpm-cpc-ctr-by-channel/ (runs/example-perplexity-search-api/04-market.json S12) | 2026-10-29 |
| Reddit Ads (cost per sign-up) | per sign-up only | $150–800 | not found | not stated (US-weighted assumed) | reported | https://toolradar.com/blog/cost-per-lead-benchmarks-b2b-saas (runs/example-perplexity-search-api/04-market.json S14) | 2026-04-23 |
| X Ads (cost per sign-up) | per sign-up only | $500–2,500 | could not be read | not stated (US-weighted assumed) | reported | https://toolradar.com/blog/cost-per-lead-benchmarks-b2b-saas (runs/example-perplexity-search-api/04-market.json S14) | 2026-04-23 |

## 8. Organic capacity (for organic and mixed runs)

Used by the strategist, media planner and simulator when the run's mode is `organic` or `mixed` (playbook §6a). Organic cost is time: hours × hourly rate, plus tools and production.

| Input | Value | Status | Source |
|---|---|---|---|
| Hourly rate (fully loaded internal cost per hour of marketing work) | not found | assumption — confirm with the company | |
| Hours available per week for organic work (writing, posting, replies, SEO) | not found | assumption — confirm with the company | |
| Tools and production per month (SEO tool, scheduling, design, video) | not found | assumption — confirm with the company | |

Who can post (roles only, no names):

| Account | Can post? | Status | Source |
|---|---|---|---|
| Company page (LinkedIn) | unknown | assumption — confirm with the company | |
| Founders' or leaders' personal profiles | unknown | assumption — confirm with the company | |
| Company blog / website (SEO content) | unknown | assumption — confirm with the company | |

## 9. Deal economics (break-even view)

Used by the simulator's **break-even view** (playbook §6, Ceiling item 6): how many closed deals pay back the campaign cost, and the deal value at which one deal pays it back. Gross profit, not revenue; no win rate, no timing. The view runs on these values even while they are assumptions, and labels them so. **A missing value stays `: connect HubSpot for your deal values`: the view then shows the formula, never a guessed number.** Pipeline value and ROI stay off until the deal value is confirmed (and need win and funnel rates too).

| Input | Value | Status | Source |
|---|---|---|---|
| Average deal value (one closed deal, main currency) | not found | assumption — confirm with the company |  |
| Gross margin on a deal (share of deal value) | not found | assumption — confirm with the company |  |

## Change log

| Date | Section | Change | By |
|---|---|---|---|
| 2026-11-30 | all | Created from ${CLAUDE_PLUGIN_ROOT}/templates/company/; every value an assumption | coordinator (new company setup) |
| 2026-11-30 | §1 | MQL definition: template example → lead = API sign-up with API key; MQL = sign-up that makes a paid API call | coordinator (Setup, given by the user) |
| 2026-11-30 | §2 | Target cost per MQL: not found → research decides | coordinator (Setup, given by the user) |
| 2026-11-30 | §3 | Test budget: not found → €20,000 fixed | coordinator (Setup, given by the user) |
| 2026-11-30 | §4 | Product focus: not found → the API product named at Setup (Products table row added as assumption; renamed at checkpoint 1, see note) | coordinator (Setup, given by the user) |
| 2026-11-30 | §5 | Markets: not found → US | coordinator (Setup, given by the user) |
| 2026-11-30 | 6 | Merged the earlier full run's 05-brand.json: 16 added | coordinator (merge_inputs.py) |
| 2026-11-30 | 7 | Merged the earlier full run's 04-market.json: 11 added | coordinator (merge_inputs.py) |
| 2026-11-30 | profile | Industry and product category filled from 05-brand (was not found) | coordinator (after merge) |
| 2026-11-30 | profile, §4, §6 | Product renamed to Perplexity Search API (Perplexity API Platform), slug search-api; old name and slug retired (see note); confirmed | coordinator (checkpoint 1, given by the user) |
| 2026-11-30 | §1 | MQL: a sign-up that makes a paid API call → a sign-up that buys credits; confirmed | coordinator (checkpoint 1, given by the user) |
| 2026-11-30 | §3 | Added: judge the test on cost per sign-up first; cost per MQL as a low-confidence range | coordinator (checkpoint 1, given by the user) |
| 2026-11-30 | §5 | Privacy URL, consent text, ad label: assumption → to confirm, not blocking | coordinator (checkpoint 1, given by the user) |
| 2026-11-30 | 7 | Merged the earlier full run's 04-market.json: 1 updated | coordinator (merge_inputs.py) |
| 2026-11-30 | §2 | Target cost per MQL: research decides → €1,333 per MQL (was: research decides) | coordinator (Setup, given by the user, run-2) |
| 2026-11-30 | §7 | 5 per-sign-up rows from run-2: cost per MQL column → "per sign-up only" (was the per-sign-up figure) | coordinator (checkpoint 1, given by the user) |
| 2026-11-30 | §5 | Copy language not found → US English; data protection not found → US state privacy laws; advertising law not found → FTC Act, CAN-SPAM for email; confirmed | coordinator (checkpoint 1, given by the user) |
| 2026-11-30 | 6 | Merged runs/example-perplexity-search-api/05-brand.json: 16 updated | coordinator (merge_inputs.py) |
| 2026-11-30 | 7 | Merged runs/example-perplexity-search-api/04-market.json: 5 added, 11 updated | coordinator (merge_inputs.py) |
