# <Company name> — business inputs

The business inputs every Campaign Lab run for this company starts from. The strategist, media planner and simulator read this file; the playbook's ceiling (§6) is the target cost per MQL below. Filled example: `companies/anthropic/inputs.md`.

- **Every value is an assumption until the company confirms it.** When a value is confirmed, change its status to `confirmed — <who/where>, <date>` and keep the old value in the change log.
- **Who edits what:** no agent edits this file. The business inputs (profile, sections 1–5, 8 and 9) change only with the user's approval, at a checkpoint or at setup. Sections 6 and 7 are filled by the `/campaign-lab:run` coordinator after wave 1, by merging the brand auditor's `05-brand.json` and the market researcher's `04-market.json` with `cl-merge`.
- **Confirmed rows are never overwritten.** A table row that contains the word `confirmed` (e.g. in its status) is left exactly as it is by the merge; only the user changes it.
- **Deal values:** Campaign Lab measures up to the MQL. Deal value and gross margin go in section 9. The break-even view uses them even as assumptions (labelled so); pipeline value and ROI are shown only once the company confirms them. Until a value is given it stays `MISSING`.

Last updated: <date> (created from ${CLAUDE_PLUGIN_ROOT}/templates/company/)

## Company profile

Read by every agent to know whose campaign this is. The run's `company` is this folder's name; its `product` is one of the slugs below (or `all`).

| Field | Value | Status | Source |
|---|---|---|---|
| Company name | MISSING | assumption — confirm with the company | |
| Slug (folder name) | MISSING | assumption | |
| Website | MISSING | assumption — confirm with the company | |
| Industry | MISSING | assumption — confirm with the company | |
| Community and developer channels to scan | none | assumption — confirm with the company | e.g. GitHub, Hugging Face for a robotics or software company |

Products (slug for the start command, one per product line):

| Slug | Product line | What it is | Category (from research) | Competitor segments (starting list) | Status | Source |
|---|---|---|---|---|---|---|
| MISSING | MISSING | MISSING | MISSING (the brand auditor finds it, e.g. "AI design tool"; not the company's industry) | MISSING (e.g. 2–4 groups of rivals for the same buyer; the competitor scout proposes them if empty) | assumption — confirm with the company | |

## 1. MQL definition (lead gen and conversion runs only)

| Value | Status | Source |
|---|---|---|
| An MQL is a lead that either (a) requests a demo or consultation, or (b) downloads content **and** matches the target profile: company size and industry in the campaign's audience, located in the campaign's market. | assumption — confirm with the company | Campaign Lab template (example definition, not the company's own) |

Open questions for the company: which company sizes and industries count, whether a contact-form enquiry counts as (a), and who accepts the MQL (marketing or sales).

## 2. Target cost per MQL (lead gen and conversion runs only)

| Value | Status | Source |
|---|---|---|
| MISSING (low = good, high = the most we pay) | assumption — confirm with the company | Replace with the company's target. Check it against section 7 once the market researcher has filled it. |

This range is the **ceiling** in playbook §6. A channel whose expected cost per MQL (P50) is above the high end is not recommended.

## 2b. Awareness and traffic targets (awareness and traffic runs only)

The campaign type drives which targets a run uses: awareness and traffic runs use these rows and never §1, §2 or §7, and no MQL gate. The max cost row is the **ceiling** in playbook §6 for these runs.

| Target | Value | Status | Source |
|---|---|---|---|
| Max cost per new visitor (awareness) or per click (traffic) | MISSING | assumption — confirm with the company | |
| CPM target (low–high, and the most we pay) | MISSING | assumption — confirm with the company | |
| Reach target (people reached in the campaign's audience) | MISSING | assumption — confirm with the company | |
| Frequency target (views per person over the campaign, and the weekly cap) | MISSING | assumption — confirm with the company | |

## 3. Test budget range

| Value | Status | Source |
|---|---|---|
| MISSING per test campaign, MISSING weeks | assumption — confirm with the company | Replace with the budget the company approves. The media planner checks it against the floor in playbook §6 (about 30 conversions). |

## 4. Product focus

| Value | Status | Source |
|---|---|---|
| MISSING: which product lines campaigns may promote. Each run picks one product line per campaign (one audience, one message, playbook §2). | assumption — confirm with the company | |

## 5. Markets, languages and law

| Value | Status | Source |
|---|---|---|
| Markets: MISSING (countries or regions, in order of priority; the Setup region answer goes here) | assumption — confirm with the company | |
| Main copy language: MISSING | assumption — confirm with the company | |
| Second market language: none (or a language: the copywriter then adds a native market version next to every ad and landing-page text) | assumption — confirm with the company | |
| Data protection: MISSING (e.g. GDPR for EU markets) | assumption — confirm with the company | |
| Advertising law: MISSING (e.g. the FTC Act in the US, the UWG in Germany) | assumption — confirm with the company | |
| Privacy policy URL: MISSING (the form's privacy link) | assumption — confirm with the company | |
| Consent text for forms: MISSING (the exact wording the company uses) | assumption — confirm with the company | |
| Ad label: MISSING (how sponsored content is marked, e.g. "Sponsored", "Anzeige") | assumption — confirm with the company | |

## 6. Existing offers and lead magnets

From the **brand auditor** (step 5, `05-brand.json` → `data.offers`), merged by the coordinator after wave 1. One row per offer found on the company's own channels: lead magnets, configurator, demos, rental, trials, consultations, webinars. Empty until the first run.

| Offer | Type | Product | Link | Gated (form)? | Last seen | Status | Source |
|---|---|---|---|---|---|---|---|

## 7. Typical cost per MQL for the company's industry, by channel (lead gen and conversion runs only)

From the **market researcher** (step 4, `04-market.json` → `data.cost_per_mql`), merged by the coordinator after wave 1. Ranges only, each with source, date and region. Most sources report cost per lead: if a cost per MQL is derived (CPL ÷ lead-to-MQL rate), say so and give both. Empty until the first run.

| Channel | Cost per MQL (low–high) | Cost per lead (low–high) | Lead-to-MQL rate used | Region | Derived or reported | Source | Date |
|---|---|---|---|---|---|---|---|

## 8. Organic capacity (for organic and mixed runs)

Used by the strategist, media planner and simulator when the run's mode is `organic` or `mixed` (playbook §6a). Organic cost is time: hours × hourly rate, plus tools and production.

| Input | Value | Status | Source |
|---|---|---|---|
| Hourly rate (fully loaded internal cost per hour of marketing work) | MISSING | assumption — confirm with the company | |
| Hours available per week for organic work (writing, posting, replies, SEO) | MISSING | assumption — confirm with the company | |
| Tools and production per month (SEO tool, scheduling, design, video) | MISSING | assumption — confirm with the company | |

Who can post (roles only, no names):

| Account | Can post? | Status | Source |
|---|---|---|---|
| Company page (LinkedIn) | unknown | assumption — confirm with the company | |
| Founders' or leaders' personal profiles | unknown | assumption — confirm with the company | |
| Company blog / website (SEO content) | unknown | assumption — confirm with the company | |

## 9. Deal economics (break-even view)

Used by the simulator's **break-even view** (playbook §6, Ceiling item 6): how many closed deals pay back the campaign cost, and the deal value at which one deal pays it back. Gross profit, not revenue; no win rate, no timing. The view runs on these values even while they are assumptions, and labels them so. **A missing value stays `MISSING`: the view then shows the formula, never a guessed number.** Pipeline value and ROI stay off until the deal value is confirmed (and need win and funnel rates too).

| Input | Value | Status | Source |
|---|---|---|---|
| Average deal value (one closed deal, main currency) | MISSING | assumption — confirm with the company |  |
| Gross margin on a deal (share of deal value) | MISSING | assumption — confirm with the company |  |

## Change log

| Date | Section | Change | By |
|---|---|---|---|
| <date> | all | Created from ${CLAUDE_PLUGIN_ROOT}/templates/company/; every value an assumption | coordinator (new company setup) |
