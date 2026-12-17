# LangChain — business inputs

The business inputs every Campaign Lab run for this company starts from. The strategist, media planner and simulator read this file; the playbook's ceiling (§6) is the target cost per MQL below. Filled example: `companies/anthropic/inputs.md`.

- **Every value is an assumption until the company confirms it.** When a value is confirmed, change its status to `confirmed — <who/where>, <date>` and keep the old value in the change log.
- **Who edits what:** no agent edits this file. The business inputs (profile, sections 1–5, 8 and 9) change only with the user's approval, at a checkpoint or at setup. Sections 6 and 7 are filled by the `/campaign-lab:run` coordinator after wave 1, by merging the brand auditor's `05-brand.json` and the market researcher's `04-market.json` with `cl-merge`.
- **Confirmed rows are never overwritten.** A table row that contains the word `confirmed` (e.g. in its status) is left exactly as it is by the merge; only the user changes it.
- **Deal values:** Campaign Lab measures up to the MQL. Deal value and gross margin go in section 9. The break-even view uses them even as assumptions (labelled so); pipeline value and ROI are shown only once the company confirms them. Until a value is given it stays `not found`.

Last updated: 2026-12-17 (merge from runs/example-langchain-langsmith-platform)

## Company profile

Read by every agent to know whose campaign this is. The run's `company` is this folder's name; its `product` is one of the slugs below (or `all`).

| Field | Value | Status | Source |
|---|---|---|---|
| Company name | LangChain | given by the user, 2026-12-17 | |
| Slug (folder name) | langchain | given by the user, 2026-12-17 | |
| Website | https://langchain.com | given by the user, 2026-12-17 | |
| Industry | AI agent engineering software | observed — 05-brand, 2026-12-17 | 05-brand.json |
| Community and developer channels to scan | none | assumption — confirm with the company | e.g. GitHub, Hugging Face for a robotics or software company |

Products (slug for the start command, one per product line):

| Slug | Product line | What it is | Category (from research) | Competitor segments (starting list) | Status | Source |
|---|---|---|---|---|---|---|
| langsmith-platform | LangSmith Platform | Observability, evaluation, deployment and governance for AI agents | Agent engineering platform (observed — 05-brand, 2026-12-17) | AI-native eval and observability; open-source tracing; incumbent observability; cloud agent runtimes (01-competitors) | assumption — confirm with the company | Setup, 2026-12-17 |

## 1. MQL definition (lead gen and conversion runs only)

| Value | Status | Source |
|---|---|---|
| A LangSmith sign-up with a work email, or a demo request. A sign-up with 1,000+ traces in the first 14 days, or a demo request from a company of 50+ people with an agent in production or pilot. | given by the user at Setup, 2026-12-17 | Setup, 2026-12-17 |

Open questions for the company: which company sizes and industries count, whether a contact-form enquiry counts as (a), and who accepts the MQL (marketing or sales).

## 2. Target cost per MQL (lead gen and conversion runs only)

| Value | Status | Source |
|---|---|---|
| research decides (Setup, 2026-12-17) | given by the user at Setup, 2026-12-17 | Setup, 2026-12-17 |

This range is the **ceiling** in playbook §6. A channel whose expected cost per MQL (P50) is above the high end is not recommended.

## 2b. Awareness and traffic targets (awareness and traffic runs only)

The objective drives which targets a run uses: awareness and traffic runs use these rows and never §1, §2 or §7, and no MQL gate. The max cost row is the **ceiling** in playbook §6 for these runs.

| Target | Value | Status | Source |
|---|---|---|---|
| Max cost per new visitor (awareness) or per click (traffic) | not found | assumption — confirm with the company | |
| CPM target (low–high, and the most we pay) | not found | assumption — confirm with the company | |
| Reach target (people reached in the campaign's audience) | not found | assumption — confirm with the company | |
| Frequency target (views per person over the campaign, and the weekly cap) | not found | assumption — confirm with the company | |

## 3. Test budget range

| Value | Status | Source |
|---|---|---|
| $25,000 per test campaign | given by the user at checkpoint 1, 2026-12-17 | checkpoint 1, 2026-12-17 |

## 4. Product focus

| Value | Status | Source |
|---|---|---|
| LangSmith Platform | given by the user at Setup, 2026-12-17 | Setup, 2026-12-17 |

## 5. Markets, languages and law

| Value | Status | Source |
|---|---|---|
| Markets: US | given by the user at Setup, 2026-12-17 | Setup, 2026-12-17 |
| Main copy language: not found | assumption — confirm with the company | |
| Second market language: none (or a language: the copywriter then adds a native market version next to every ad and landing-page text) | assumption — confirm with the company | |
| Data protection: not found (e.g. GDPR for EU markets) | assumption — confirm with the company | |
| Advertising law: not found (e.g. the FTC Act in the US, the UWG in Germany) | assumption — confirm with the company | |
| Privacy policy URL: not found (the form's privacy link) | assumption — confirm with the company | |
| Consent text for forms: not found (the exact wording the company uses) | assumption — confirm with the company | |
| Ad label: not found (how sponsored content is marked, e.g. "Sponsored", "Anzeige") | assumption — confirm with the company | |

## 6. Existing offers and lead magnets

From the **brand auditor** (step 5, `05-brand.json` → `data.offers`), merged by the coordinator after wave 1. One row per offer found on the company's own channels: lead magnets, configurator, demos, rental, trials, consultations, webinars. Empty until the first run.

| Offer | Type | Product | Link | Gated (form)? | Last seen | Status | Source |
|---|---|---|---|---|---|---|---|
| LangSmith Developer plan (free tier) | free tier | langsmith-platform | https://www.langchain.com/pricing | yes | 2026-12-17 | current | runs/example-langchain-langsmith-platform/05-brand.json |
| Build free with Managed Agents through 12/31 | trial | langsmith-platform | https://www.langchain.com/blog/langsmith-managed-agents | yes | 2026-12-17 | current | runs/example-langchain-langsmith-platform/05-brand.json |
| LangSmith demo (contact sales) | demo | langsmith-platform | https://www.langchain.com/contact-sales | yes | 2026-12-17 | current | runs/example-langchain-langsmith-platform/05-brand.json |
| LangSmith for Startups credits | startup program | langsmith-platform | https://www.langchain.com/pricing#startups | yes | 2026-12-17 | current | runs/example-langchain-langsmith-platform/05-brand.json |
| LangSmith Hands-on Labs (virtual, Jan 13) | webinar | langsmith-platform | https://events.langchain.com/series/langsmith-hands-on-labs/ | unknown | 2026-12-17 | current | runs/example-langchain-langsmith-platform/05-brand.json |
| Roundtable: Healthcare & Life Sciences (Jan 20) | webinar | all | https://events.langchain.com/webinar/roundtable-scaling-agents-in-healthcare-and-life-sciences/ | unknown | 2026-12-17 | current | runs/example-langchain-langsmith-platform/05-brand.json |
| LangChain Academy free courses | course | all | https://academy.langchain.com/ | unknown | 2026-12-17 | current | runs/example-langchain-langsmith-platform/05-brand.json |
| Certified agent engineer certification | certification | all | https://academy.langchain.com/pages/certifications-lcae | unknown | 2026-12-17 | current | runs/example-langchain-langsmith-platform/05-brand.json |
| The Agentic Operating Model (guide) | lead magnet | all | https://info.langchain.com/guide/the-agentic-operating-model | unknown | 2026-12-17 | current | runs/example-langchain-langsmith-platform/05-brand.json |
| Building Governed Agents (guide) | guide | langsmith-platform | https://www.langchain.com/blog/building-governed-agents-a-framework-for-cost-control-and-compliance | unknown | 2026-12-17 | current | runs/example-langchain-langsmith-platform/05-brand.json |

## 7. Typical cost per MQL for the company's industry, by channel (lead gen and conversion runs only)

From the **market researcher** (step 4, `04-market.json` → `data.cost_per_mql`), merged by the coordinator after wave 1. Ranges only, each with source, date and region. Most sources report cost per lead: if a cost per MQL is derived (CPL ÷ lead-to-MQL rate), say so and give both. Empty until the first run.

| Channel | Cost per MQL (low–high) | Cost per lead (low–high) | Lead-to-MQL rate used | Region | Derived or reported | Source | Date |
|---|---|---|---|---|---|---|---|
| Google Search | €467–908 | €168–327 | 36%–36% | US | derived | runs/example-langchain-langsmith-platform/04-market.json S18 | 2026-04-01 |
| LinkedIn | €474–850 | €180–323 | 38%–38% | US | derived | runs/example-langchain-langsmith-platform/04-market.json S18 | 2026-11-13 |
| Developer tools, all paid | not found | €121–121 | not found | US | reported | https://saashero.net/strategy/best-devtech-leads-channels-2026/ (runs/example-langchain-langsmith-platform/04-market.json S17) | undated |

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
| 2026-12-17 | all | Created from ${CLAUDE_PLUGIN_ROOT}/templates/company/; every value an assumption | coordinator (new company setup) |
| 2026-12-17 | §1 MQL definition | Old value: "An MQL is a lead that either (a) requests a demo or consultation, or (b) downloads content **and** matches the target pr" → A LangSmith sign-up with a work email, or a demo request. A sign-up with 1,000+ traces in the first 14 days, or a demo request from a company of 50+ people with an agent in production or pilot. | coordinator (cl-state setup) |
| 2026-12-17 | §2 Target cost per MQL | Old value: "not found (low = good, high = the most we pay)" → research decides (Setup, 2026-12-17) | coordinator (cl-state setup) |
| 2026-12-17 | §3 Test budget range | Old value: "not found per test campaign, not found weeks" → €25,000 per test campaign | coordinator (cl-state setup) |
| 2026-12-17 | §4 Product focus | Old value: "not found: which product lines campaigns may promote. Each run picks one product line per campaign (one audience, one mess" → LangSmith Platform | coordinator (cl-state setup) |
| 2026-12-17 | §5 Markets | Old value: "Markets: not found (countries or regions, in order of priority; the Setup region answer goes here)" → Markets: US | coordinator (cl-state setup) |
| 2026-12-17 | 6 | Merged runs/example-langchain-langsmith-platform/05-brand.json: 10 added | coordinator (merge_inputs.py) |
| 2026-12-17 | 7 | Merged runs/example-langchain-langsmith-platform/04-market.json: 3 added | coordinator (merge_inputs.py) |
| 2026-12-17 | profile, products | Industry and LangSmith Platform category from 05-brand; segments from 01-competitors (was not found) | coordinator (inputs merge) |
| 2026-12-17 | 3 | Test budget €25,000 -> $25,000 (currency changed to USD at checkpoint 1) | coordinator (checkpoint 1) |
