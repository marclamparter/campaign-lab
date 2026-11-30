# Anthropic — business inputs

The business inputs every Campaign Lab run for this company starts from. The strategist, media planner and simulator read this file; the playbook's ceiling (§6) is the target cost per MQL below.

- **Every value is an assumption until the company confirms it.** When a value is confirmed, change its status to `confirmed — <who/where>, <date>` and keep the old value in the change log.
- **Who edits what:** no agent edits this file. The business inputs (profile, sections 1–5, 8 and 9) change only with the user's approval, at a checkpoint or at setup. Sections 6 and 7 are filled by the `/campaign-lab` coordinator after wave 1, by merging the brand auditor's `05-brand.json` and the market researcher's `04-market.json` with `scripts/merge_inputs.py`.
- **Confirmed rows are never overwritten.** A table row that contains the word `confirmed` (e.g. in its status) is left exactly as it is by the merge; only the user changes it.
- **Deal values:** Campaign Lab measures up to the MQL. Deal value and gross margin go in section 9. The break-even view uses them even as assumptions (labelled so); pipeline value and ROI are shown only once the company confirms them. Until a value is given it stays `not found`.

Last updated: 2026-11-28 (merge from runs/example-claude-design)

## Company profile

Read by every agent to know whose campaign this is. The run's `company` is this folder's name; its `product` is one of the slugs below (or `all`).

| Field | Value | Status | Source |
|---|---|---|---|
| Company name | Anthropic | given by the user, 2026-11-28 | Setup |
| Slug (folder name) | anthropic | given by the user, 2026-11-28 | Setup |
| Website | https://www.anthropic.com/ | given by the user, 2026-11-28 | Setup |
| Industry | AI research and software (frontier AI models and Claude apps) | assumption — approved by the user at checkpoint 1, 2026-11-28 | 05-brand.json (brand auditor, observed) |
| Community and developer channels to scan | GitHub (github.com/anthropics) | assumption — approved by the user at checkpoint 1, 2026-11-28 | 05-brand.json (brand auditor, observed) |

Products (slug for the start command, one per product line):

| Slug | Product line | What it is | Competitor segments (starting list) | Status | Source |
|---|---|---|---|---|---|
| claude-design | Claude Design | AI design tool: designs, prototypes and slides, on-brand from design systems, hands off to code | Design and visual-collaboration platforms; AI-native prompt-to-app/UI builders | given by the user at checkpoint 1, 2026-11-28 (segments: 01-competitors, inferred) | user, checkpoint 1; earlier internal run (01-competitors.json) |

## 1. MQL definition

| Value | Status | Source |
|---|---|---|
| An MQL is a lead that either (a) requests a demo or consultation, or (b) downloads content **and** matches the target profile: company size and industry in the campaign's audience, located in the campaign's market. | assumption — confirm with the company; user at checkpoint 2, 2026-11-28: 2–5 seat teams count (demo request from the target profile) | Campaign Lab template (example definition, not the company's own); checkpoint 2 |

Open questions for the company: which company sizes and industries count, whether a contact-form enquiry counts as (a), and who accepts the MQL (marketing or sales).

## 2. Target cost per MQL

| Value | Status | Source |
|---|---|---|
| €300–450 per MQL (first test; pays off only if demos convert to deals larger than a 2–5 seat Team plan, ~$480–1,500/yr; deal value: connect HubSpot for your deal values) | assumption — proposed by the strategist, approved by the user at checkpoint 2, 2026-11-28 (run2) | runs/example-claude-design/06-strategy.json |

This range is the **ceiling** in playbook §6. A channel whose expected cost per MQL (P50) is above the high end is not recommended.

## 3. Test budget range

| Value | Status | Source |
|---|---|---|
| not found per test campaign, not found weeks | assumption — confirm with the company | Replace with the budget the company approves. The media planner checks it against the floor in playbook §6 (about 30 conversions). |

## 4. Product focus

| Value | Status | Source |
|---|---|---|
| Claude Design (claude-design) | given by the user at Setup, 2026-11-28 | Setup and checkpoint 1 (runs/example-claude-design) |

## 5. Markets, languages and law

| Value | Status | Source |
|---|---|---|
| Markets: US first, then UK | given by the user at Setup, 2026-11-28 | Setup (runs/example-claude-design) |
| Main copy language: English | assumption — approved by the user at checkpoint 1, 2026-11-28 | 05-brand.json (observed), 04-market.json |
| Second market language: none | assumption — approved by the user at checkpoint 1, 2026-11-28 | 05-brand.json (no second language observed) |
| Data protection: GDPR for EU and UK leads; US: not found | assumption — approved by the user at checkpoint 1, 2026-11-28 | checkpoint 1 |
| Advertising law: not found (e.g. the FTC Act in the US, the CAP Code in the UK) | assumption — confirm with the company | |

## 6. Existing offers and lead magnets

From the **brand auditor** (step 5, `05-brand.json` → `data.offers`), merged by the coordinator after wave 1. One row per offer found on the company's own channels: lead magnets, configurator, demos, rental, trials, consultations, webinars. Empty until the first run.

| Offer | Type | Product | Link | Gated (form)? | Last seen | Status | Source |
|---|---|---|---|---|---|---|---|
| Claude Design on the Free plan (self-serve start) | free plan | claude-design | https://claude.com/pricing | yes | 2026-11-28 | current | https://claude.com/pricing (earlier internal run (05-brand.json) S5) |
| Start designing (Claude Design product page) | product access | claude-design | https://claude.com/product/claude-design | yes | 2026-11-28 | current | https://claude.com/product/claude-design (earlier internal run (05-brand.json) S4) |
| Claude Design on the Free plan (self-serve start) | free plan | claude-design | https://claude.ai/login?plan=free | yes | 2026-11-28 | current | https://claude.com/pricing (runs/example-claude-design/05-brand.json S5) |
| Pro plan ($17/month annual, includes Claude Design) | plan | claude-design | https://claude.ai/login?plan=pro | yes | 2026-11-28 | current | https://claude.com/pricing (runs/example-claude-design/05-brand.json S5) |
| Max plan ($100/month, includes Claude Design) | plan | claude-design | https://claude.ai/login?plan=max | yes | 2026-11-28 | current | https://claude.com/pricing (runs/example-claude-design/05-brand.json S5) |
| Ultra plan ($200/month, includes Claude Design) | plan | claude-design | https://claude.ai/upgrade/max?plan=max_20x | yes | 2026-11-28 | current | https://claude.com/pricing (runs/example-claude-design/05-brand.json S5) |
| Team plan, 2-150 seats (Get Team plan) | plan | claude-design | https://claude.ai/upgrade?initialPlanType=team | yes | 2026-11-28 | current | https://claude.com/pricing (runs/example-claude-design/05-brand.json S5) |
| Enterprise plan, self-serve (Get Enterprise plan) | plan | claude-design | https://claude.ai/create/enterprise | yes | 2026-11-28 | current | https://claude.com/pricing (runs/example-claude-design/05-brand.json S5) |
| Contact sales (Enterprise, sales-assisted, trials listed) | consultation | all | https://claude.com/contact-sales | yes | 2026-11-28 | current | https://claude.com/pricing (runs/example-claude-design/05-brand.json S5) |
| Chat about your plan (account advisor) | consultation | all | https://claude.ai/account-advisor | yes | 2026-11-28 | current | https://claude.com/pricing (runs/example-claude-design/05-brand.json S5) |
| Start designing (Claude Design product page CTA) | product access | claude-design | https://claude.ai/artifacts | yes | 2026-11-28 | current | https://claude.com/product/claude-design (runs/example-claude-design/05-brand.json S4) |
| Help Center: Get started with Claude Design | docs | claude-design | https://support.claude.com/en/articles/14604416-get-started-with-claude-design | no | 2026-11-28 | current | https://claude.com/product/claude-design (runs/example-claude-design/05-brand.json S4) |
| Help Center: Set up your design system in Claude Design | docs | claude-design | https://support.claude.com/en/articles/14604397-set-up-your-design-system-in-claude-design | no | 2026-11-28 | current | https://claude.com/product/claude-design (runs/example-claude-design/05-brand.json S4) |
| Help Center: Claude Design admin guide for Team and Enterprise | docs | claude-design | https://support.claude.com/en/articles/14604406-claude-design-admin-guide-for-team-and-enterprise-plans | no | 2026-11-28 | current | https://www.anthropic.com/news/claude-design-anthropic-labs (runs/example-claude-design/05-brand.json S3) |
| Virtual Claude Workshop (Claude apps), recurring webinar | webinar | all | https://claude.com/resources/webinars/recurring-virtual-claude-workshop | unknown | 2026-11-28 | current | https://claude.com/resources/webinars (runs/example-claude-design/05-brand.json S10) |
| Claude Rearview Roadmap Review: November 2026 (on demand) | webinar | all | https://claude.com/resources/webinars/claude-rearview-roadmap-review-november-2026 | unknown | 2026-11-28 | current | https://claude.com/resources/webinars (runs/example-claude-design/05-brand.json S10) |
| Canva connector in the marketplace | integration | claude-design | https://claude.com/marketplace/connectors/canva | no | 2026-11-28 | current | https://claude.com/product/claude-design (runs/example-claude-design/05-brand.json S4) |
| Claude Academy tutorials | training | all | https://academy.claude.com/tutorials | unknown | 2026-11-28 | current | https://claude.com/product/claude-design (runs/example-claude-design/05-brand.json S4) |
| Import to Claude (move memory from another assistant) | migration | all | https://claude.com/import-memory | unknown | 2026-11-28 | current | https://claude.com/product/claude-design (runs/example-claude-design/05-brand.json S4) |

## 7. Typical cost per MQL for the company's industry, by channel

From the **market researcher** (step 4, `04-market.json` → `data.cost_per_mql`), merged by the coordinator after wave 1. Ranges only, each with source, date and region. Most sources report cost per lead: if a cost per MQL is derived (CPL ÷ lead-to-MQL rate), say so and give both. Empty until the first run.

| Channel | Cost per MQL (low–high) | Cost per lead (low–high) | Lead-to-MQL rate used | Region | Derived or reported | Source | Date |
|---|---|---|---|---|---|---|---|
| Google Ads | €80–150 | not found | not found | EU | reported | https://searchlab.nl/en/compare/google-ads-vs-linkedin-ads (earlier internal run (04-market.json) S3) | 2026-03-17 |
| LinkedIn Ads | €120–180 | not found | not found | EU | reported | https://searchlab.nl/en/compare/google-ads-vs-linkedin-ads (earlier internal run (04-market.json) S3) | 2026-03-17 |
| Google Ads | $80–300 | not found | not found | US | reported | https://toolradar.com/blog/cost-per-lead-benchmarks-b2b-saas (runs/example-claude-design/04-market.json S8) | undated |
| LinkedIn Ads | $250–1,500 | could not be read | could not be read | US | reported | https://toolradar.com/blog/cost-per-lead-benchmarks-b2b-saas (runs/example-claude-design/04-market.json S8) | undated |
| Google Ads | $500–972 | $180–350 | 36%–36% | US | derived | https://www.growthspreeofficial.com/blogs/saas-google-ads-benchmarks-2026-cpc-cpl-ctr-conversion-rate-by-vertical (runs/example-claude-design/04-market.json S9) | 2026-04-01 |
| LinkedIn Ads | $508–911 | $193–346 | 38%–38% | US | derived | https://www.saashero.net/strategy/2026-linkedin-ads-cpa-benchmarks/ (runs/example-claude-design/04-market.json S10) | 2026-11-13 |

## 8. Organic capacity (for organic and mixed runs)

Used by the strategist, media planner and simulator when the run's mode is `organic` or `mixed` (playbook §6a). Organic cost is time: hours × hourly rate, plus tools and production.

| Input | Value | Status | Source |
|---|---|---|---|
| Hourly rate (fully loaded internal cost per hour of marketing work) | €60 | given by the user at checkpoint 2, 2026-11-28 | checkpoint 2 |
| Hours available per week for organic work (writing, posting, replies, SEO) | 10 | given by the user at checkpoint 2, 2026-11-28 | checkpoint 2 |
| Tools and production per month (SEO tool, scheduling, design, video) | not found | assumption — confirm with the company | |

Who can post (roles only, no names):

| Account | Can post? | Status | Source |
|---|---|---|---|
| Company page (LinkedIn) | yes (marketing team) | given by the user at checkpoint 2, 2026-11-28 | checkpoint 2 |
| Founders' or leaders' personal profiles | no (company page only) | assumption — given by the user at checkpoint 2, 2026-11-28 (run2) | checkpoint 2 |
| Company blog / website (SEO content) | yes (marketing team) | given by the user at checkpoint 2, 2026-11-28 | checkpoint 2 |

## 9. Deal economics (break-even view)

Used by the simulator's **break-even view** (playbook §6, Ceiling item 6): how many closed deals pay back the campaign cost, and the deal value at which one deal pays it back. Gross profit, not revenue; no win rate, no timing. The view runs on these values even while they are assumptions, and labels them so. **A missing value stays `: connect HubSpot for your deal values`: the view then shows the formula, never a guessed number.** Pipeline value and ROI stay off until the deal value is confirmed (and need win and funnel rates too).

| Input | Value | Status | Source |
|---|---|---|---|
| Average deal value (one closed deal, main currency) | not found | assumption — confirm with the company |  |
| Gross margin on a deal (share of deal value) | not found | assumption — confirm with the company |  |

## Change log

| Date | Section | Change | By |
|---|---|---|---|
| 2026-11-28 | all | Created from companies/_template/; every value an assumption | coordinator (new company setup) |
| 2026-11-28 | Profile | Company name, slug and website from the user at Setup | coordinator (new company setup) |
| 2026-11-28 | Profile | Product claude-design (Claude Design) added from Setup, as assumption | coordinator (setup) |
| 2026-11-28 | 6 | Merged earlier internal run (05-brand.json): 2 added | coordinator (merge_inputs.py) |
| 2026-11-28 | 7 | Merged earlier internal run (04-market.json): 4 added | coordinator (merge_inputs.py) |
| 2026-11-28 | Profile, Products, 5 | Checkpoint 1: industry, GitHub channel, Claude Design description and segments, markets US then UK/EU, English, no second language, GDPR. Old values: public data only / none | coordinator, user approval at checkpoint 1 |
| 2026-11-28 | 1, 2, 8 | Checkpoint 2: 2-seat team counts as MQL; target €100–200 per MQL (was not found); hourly rate €60, 10 h/week, marketing team posts on company page and blog (were not found/unknown) | coordinator, user at checkpoint 2 |
| 2026-11-28 | 1, 8 | Checkpoint 2: 2–5 seat teams count as MQL; sales team runs demos; marketing team does the paid-campaign hours (separate from the 10 organic h/week) | coordinator, user at checkpoint 2 |
| 2026-11-28 | 5 | Setup (run2): markets "US first, then UK" (old value: "US first, then UK and EU", assumption) | coordinator, user at Setup |
| 2026-11-28 | 2, 4 | Checkpoint 1 (run2): target cost per MQL set to "research decides" (old value: €100–200, assumption from run 1); product focus Claude Design (old value: not found) | coordinator, user at checkpoint 1 |
| 2026-11-28 | 2, 8 | Checkpoint 2 (run2): target €300–450 per MQL (old: research decides); personal profiles: no (old: unknown); assumption: sales can handle the demo volume | coordinator, user at checkpoint 2 |
| 2026-11-28 | 6 | Merged runs/example-claude-design/05-brand.json: 17 added | coordinator (merge_inputs.py) |
| 2026-11-28 | 7 | Merged runs/example-claude-design/04-market.json: 2 added, 2 updated | coordinator (merge_inputs.py) |
