# KUKA — business inputs

The business inputs every Campaign Lab run for this company starts from. The strategist, media planner and simulator read this file; the playbook's ceiling (§6) is the target cost per MQL below. Filled example: `companies/anthropic/inputs.md`.

- **Every value is an assumption until the company confirms it.** When a value is confirmed, change its status to `confirmed — <who/where>, <date>` and keep the old value in the change log.
- **Who edits what:** no agent edits this file. The business inputs (profile, sections 1–5, 8 and 9) change only with the user's approval, at a checkpoint or at setup. Sections 6 and 7 are filled by the `/campaign-lab:run` coordinator after wave 1, by merging the brand auditor's `05-brand.json` and the market researcher's `04-market.json` with `cl-merge`.
- **Confirmed rows are never overwritten.** A table row that contains the word `confirmed` (e.g. in its status) is left exactly as it is by the merge; only the user changes it.
- **Deal values:** Campaign Lab measures up to the MQL. Deal value and gross margin go in section 9. The break-even view uses them even as assumptions (labelled so); pipeline value and ROI are shown only once the company confirms them. Until a value is given it stays `not found`.

Last updated: 2026-11-29 (merge from runs/example-kuka-linear-units)

## Company profile

Read by every agent to know whose campaign this is. The run's `company` is this folder's name; its `product` is one of the slugs below (or `all`).

| Field | Value | Status | Source |
|---|---|---|---|
| Company name | KUKA | given by the user, 2026-11-29 | Setup |
| Slug (folder name) | kuka | given by the user, 2026-11-29 | Setup |
| Website | https://www.kuka.com/en-de | given by the user, 2026-11-29 | Setup |
| Industry | Industrial robotics and automation | observed — 05-brand, 2026-11-29 | runs/example-kuka-linear-units/05-brand.json |
| Community and developer channels to scan | none | assumption — confirm with the company | e.g. GitHub, Hugging Face for a robotics or software company |

Products (slug for the start command, one per product line):

| Slug | Product line | What it is | Category (from research) | Competitor segments (starting list) | Status | Source |
|---|---|---|---|---|---|---|
| robot-periphery | Robot periphery | Positioners (250–12,000 kg), linear units (7th axis), energy supply systems (dress packs) for KUKA robots (observed — 05-brand) | Robot add-on modules (positioners, linear units, energy supply systems) (observed — 05-brand, 2026-11-29) | not found (the competitor scout proposes them) | assumption — product named by the user at Setup, 2026-11-29 | Setup |

## 1. MQL definition (lead gen and conversion runs only)

| Value | Status | Source |
|---|---|---|
| An MQL is a lead that either (a) requests a demo or consultation, or (b) downloads content **and** matches the target profile: company size and industry in the campaign's audience, located in the campaign's market. | assumption — confirm with the company | Campaign Lab template (example definition, not the company's own) |

Open questions for the company: which company sizes and industries count, whether a contact-form enquiry counts as (a), and who accepts the MQL (marketing or sales).

## 2. Target cost per MQL (lead gen and conversion runs only)

| Value | Status | Source |
|---|---|---|
| No MQL target (awareness run). Targets: cost per new visitor and CPM; ceiling (max cost per new visitor) from this run's research | given by the user at checkpoint 1, 2026-11-29 | checkpoint 1 |

This range is the **ceiling** in playbook §6. A channel whose expected cost per MQL (P50) is above the high end is not recommended.

## 2b. Awareness and traffic targets (awareness and traffic runs only)

The campaign type drives which targets a run uses: awareness and traffic runs use these rows and never §1, §2 or §7, and no MQL gate. The max cost row is the **ceiling** in playbook §6 for these runs.

| Target | Value | Status | Source |
|---|---|---|---|
| Max cost per new visitor (awareness) or per click (traffic) | €12 per new visitor | assumption — proposed by the strategist, approved at checkpoint 2, 2026-11-29 | runs/example-kuka-linear-units/06-strategy.json |
| CPM target (low–high, and the most we pay) | LinkedIn €30–60, at most €70 | assumption — proposed by the strategist, approved at checkpoint 2, 2026-11-29 | runs/example-kuka-linear-units/06-strategy.json |
| Reach target (people reached in the campaign's audience) | 40,000–100,000 LinkedIn members | assumption — proposed by the strategist, 2026-11-29 | runs/example-kuka-linear-units/06-strategy.json |
| Frequency target (views per person over the campaign, and the weekly cap) | 6–12 over 8 weeks, cap 3 per 7 days | assumption — proposed by the strategist, 2026-11-29 | runs/example-kuka-linear-units/06-strategy.json |

## 3. Test budget range

| Value | Status | Source |
|---|---|---|
| €30,000 net of VAT per test campaign (fixed amount); duration: research decides (Setup, 2026-11-29) | given by the user at Setup, 2026-11-29 | Setup |

## 4. Product focus

| Value | Status | Source |
|---|---|---|
| Robot periphery (robot-periphery) | given by the user at Setup, 2026-11-29 | Setup |

## 5. Markets, languages and law

| Value | Status | Source |
|---|---|---|
| Markets: DACH (Germany, Austria, Switzerland) | given by the user at Setup, 2026-11-29 | Setup |
| Main copy language: German, formal "Sie" | given by the user at checkpoint 1, 2026-11-29 | checkpoint 1; 04-market, 05-brand |
| Second market language: none (or a language: the copywriter then adds a native market version next to every ad and landing-page text) | assumption — confirm with the company | |
| Data protection: GDPR | given by the user at checkpoint 1, 2026-11-29 | checkpoint 1 |
| Advertising law: UWG (Germany, Austria), Swiss UWG | given by the user at checkpoint 1, 2026-11-29 | checkpoint 1 |

## 6. Existing offers and lead magnets

From the **brand auditor** (step 5, `05-brand.json` → `data.offers`), merged by the coordinator after wave 1. One row per offer found on the company's own channels: lead magnets, configurator, demos, rental, trials, consultations, webinars. Empty until the first run.

| Offer | Type | Product | Link | Gated (form)? | Last seen | Status | Source |
|---|---|---|---|---|---|---|---|
| KUKA Robot Guide (questionnaire returning case studies, videos and robots) | configurator | all | https://www.kuka.com/en-de/robot-guide | unknown | 2026-11-29 | current | https://www.kuka.com/en-de/robot-guide (runs/example-kuka-linear-units/05-brand.json S10) |
| Linear units product brochure (PDF, 1.1 MB) | lead magnet | robot-periphery | https://www.kuka.com/en-de/products/robot-systems/robot-periphery/linear-units | unknown | 2026-11-29 | current | https://www.kuka.com/en-de/products/robot-systems/robot-periphery/linear-units (runs/example-kuka-linear-units/05-brand.json S7) |
| Contact / advice on choosing the right module (form and sales phone) | consultation | robot-periphery | https://www.kuka.com/en-de/products/robot-systems/robot-periphery | yes | 2026-11-29 | current | https://www.kuka.com/en-de/products/robot-systems/robot-periphery (runs/example-kuka-linear-units/05-brand.json S3) |
| Technical Hotline Consulting | consultation | all | https://www.kuka.com/en-de/services | unknown | 2026-11-29 | current | https://www.kuka.com/en-de (runs/example-kuka-linear-units/05-brand.json S1) |
| KUKA Newsletter | newsletter | all | https://www.kuka.com/en-de | yes | 2026-11-29 | current | https://www.kuka.com/en-de (runs/example-kuka-linear-units/05-brand.json S1) |
| Case studies database | case studies | all | https://www.kuka.com/en-de/industries/solutions-database | unknown | 2026-11-29 | current | https://www.kuka.com/en-de (runs/example-kuka-linear-units/05-brand.json S1) |
| KUKA Shop: 10% off spare parts (Orange Week promotion) | promotion | all | https://my.kuka.com/s/category/komponenten/0ZG1i000000XZrnGAG?ref_domain=Kuka | unknown | 2026-11-29 | current | https://www.kuka.com/en-de (runs/example-kuka-linear-units/05-brand.json S1) |
| my.KUKA customer portal | portal | all | https://www.kuka.com/en-de/services/my-kuka | yes | 2026-11-29 | current | https://www.kuka.com/en-de (runs/example-kuka-linear-units/05-brand.json S1) |

## 7. Typical cost per MQL for the company's industry, by channel

From the **market researcher** (step 4, `04-market.json` → `data.cost_per_mql`), merged by the coordinator after wave 1. Ranges only, each with source, date and region. Most sources report cost per lead: if a cost per MQL is derived (CPL ÷ lead-to-MQL rate), say so and give both. Empty until the first run.

| Channel | Cost per MQL (low–high) | Cost per lead (low–high) | Lead-to-MQL rate used | Region | Derived or reported | Source | Date |
|---|---|---|---|---|---|---|---|
| LinkedIn | $280–568 | $84–125 | 22%–30% | US | derived — not used (awareness run, user at checkpoint 1, 2026-11-29) | runs/example-kuka-linear-units/04-market.json S30 | 2026-07-31 |
| Google Search | $297–331 | $86–86 | 26%–29% | US | derived — not used (awareness run, user at checkpoint 1, 2026-11-29) | runs/example-kuka-linear-units/04-market.json S30 | 2026-07-31 |
| All channels, industrial | $1,148–1,281 | $333–333 | 26%–29% | US | derived — not used (awareness run, user at checkpoint 1, 2026-11-29) | https://www.webfx.com/blog/manufacturing/manufacturing-marketing-benchmarks/ (runs/example-kuka-linear-units/04-market.json S5) | 2025-09-10 |
| Meta | $400–553 | $120–166 | 30%–30% | US | derived — not used (awareness run, user at checkpoint 1, 2026-11-29) | runs/example-kuka-linear-units/04-market.json S30 | 2026 |
| Trade-media lead products | €208–368 | €50–70 | 19%–24% | DACH | derived — not used (awareness run, user at checkpoint 1, 2026-11-29) | runs/example-kuka-linear-units/04-market.json S30 | 2024-10-01 |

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
| 2026-11-29 | all | Created from ${CLAUDE_PLUGIN_ROOT}/templates/company/; every value an assumption | coordinator (new company setup) |
| 2026-11-29 | Profile | Company name, slug and website from the user at Setup (old: not found) | coordinator (new company setup) |
| 2026-11-29 | Products, 4 | Product Robot periphery (robot-periphery) added as assumption; product focus (old: not found) | coordinator, user at Setup |
| 2026-11-29 | 2 | Max cost per new visitor: research decides (old: not found) | coordinator, user at Setup |
| 2026-11-29 | 3 | Test budget €30,000 fixed (old: not found) | coordinator, user at Setup |
| 2026-11-29 | 5 | Markets DACH (old: not found) | coordinator, user at Setup |
| 2026-11-29 | 6 | Merged runs/example-kuka-linear-units/05-brand.json: 8 added | coordinator (merge_inputs.py) |
| 2026-11-29 | 7 | Merged runs/example-kuka-linear-units/04-market.json: 5 added | coordinator (merge_inputs.py) |
| 2026-11-29 | Profile, Products | Industry and Robot periphery category from 05-brand (old: not found) | coordinator, after merge |
| 2026-11-29 | 2 | Checkpoint 1: no MQL target for this awareness run; targets cost per new visitor and CPM, ceiling from research (old: research decides; target cost per MQL not found) | coordinator, user at checkpoint 1 |
| 2026-11-29 | 5 | Checkpoint 1: copy language German, formal Sie; data protection GDPR; advertising law UWG (DE/AT), Swiss UWG (old: not found) | coordinator, user at checkpoint 1 |
| 2026-11-29 | 7 | Checkpoint 1: the 5 merged cost-per-MQL rows marked "not used" (awareness run); values kept | coordinator, user at checkpoint 1 |
| 2026-11-29 | 3 | Checkpoint 2: budget is net of VAT (old: not stated) | coordinator, user at checkpoint 2 |
| 2026-11-29 | 2b | Awareness targets moved into §2b for the shipped example (ceiling €12 per new visitor, CPM, reach, frequency) | plugin example |
