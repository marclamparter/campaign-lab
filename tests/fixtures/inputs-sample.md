# acme — business inputs

The business inputs every Campaign Lab run starts from. The strategist, media planner and simulator read this file; the playbook's ceiling (§6) is the target cost per MQL below.

- **Every value is an assumption until acme confirms it.** When a value is confirmed, change its status to `confirmed — <who/where>, <date>` and keep the old value in the change log.
- **Who edits what:** no agent edits this file. The business inputs (sections 1–5) change only with the user's approval, at a checkpoint. Sections 6 and 7 are filled by the `/campaign-lab` coordinator after wave 1, by merging the brand auditor's `05-brand.json` and the market researcher's `04-market.json` with `scripts/merge_inputs.py`.
- **Confirmed rows are never overwritten.** A table row that contains the word `confirmed` (e.g. in its status) is left exactly as it is by the merge; only the user changes it.
- **Pipeline view:** Campaign Lab measures up to the MQL. Real deal values, once acme provides them, are recorded here in a new section; until then no run shows pipeline value or ROI.

Last updated: 2026-11-20 (setup, before the first run)

## 1. MQL definition

| Value | Status | Source |
|---|---|---|
| An MQL is a lead that either (a) requests a demo or consultation, or (b) downloads content **and** matches the target profile: company size and industry in the campaign's audience, located in the campaign's market. | assumption — confirm with acme | Campaign Lab setup brief, 2026-11-20 (example definition, not acme's own) |

Open questions for acme: which company sizes and industries count, whether a contact-form enquiry counts as (a), and who accepts the MQL (marketing or sales).

## 2. Target cost per MQL

| Value | Status | Source |
|---|---|---|
| €200–500 per MQL (low = good, high = the most we pay) | assumption — confirm with acme | Placeholder set at setup, 2026-11-20. Not from acme and not from research: replace with acme's target. Check it against section 7 once the market researcher has filled it. |

This range is the **ceiling** in playbook §6. A channel whose expected cost per MQL (P50) is above the high end is not recommended.

## 3. Test budget range

| Value | Status | Source |
|---|---|---|
| €3,000–6,000 per test campaign, 4–6 weeks | assumption — confirm with acme | Placeholder set at setup, 2026-11-20. Not from acme: replace with the budget acme approves. The media planner checks it against the floor in playbook §6 (about 30 conversions) and says if it is too small. |

## 4. Product focus

| Value | Status | Source |
|---|---|---|
| Both: ROBO (industrial robots) and NOVA (humanoid platform). Each run picks one product line per campaign (one audience, one message, playbook §2). | assumption — confirm with acme | `CLAUDE.md`, Purpose (first use case), 2026-11-20 |

## 5. Markets and languages

| Value | Status | Source |
|---|---|---|
| US first, then UK | assumption — confirm with acme | `CLAUDE.md`, Purpose, 2026-11-20 |
| Copy in English | assumption — confirm with acme | `CLAUDE.md`, Purpose, 2026-11-20 |

## 6. Existing offers and lead magnets

From the **brand auditor** (step 5, `05-brand.json` → `data.offers`), merged by the coordinator after wave 1. One row per offer found on acme's own channels: lead magnets, configurator, demos, rental, trials, consultations, downloads, webinars. Rows from earlier runs stay; offers missing from a complete audit are marked `not found <date>`.

| Offer | Type | Product | Link | Gated (form)? | Last seen | Status | Source |
|---|---|---|---|---|---|---|---|

## 7. Typical cost per MQL for industrial B2B, by channel

From the **market researcher** (step 4, `04-market.json` → `data.cost_per_mql`), merged by the coordinator after wave 1. Ranges only, each with source, date and region (US / EU / local market). Most sources report cost per lead: if a cost per MQL is derived (CPL ÷ lead-to-MQL rate), say so and give both inputs. Keep older rows with their dates.

| Channel | Cost per MQL (low–high) | Cost per lead (low–high) | Lead-to-MQL rate used | Region | Derived or reported | Source | Date |
|---|---|---|---|---|---|---|---|

## Change log

| Date | Section | Change | By |
|---|---|---|---|
| 2026-11-20 | all | File created with setup assumptions | setup |
