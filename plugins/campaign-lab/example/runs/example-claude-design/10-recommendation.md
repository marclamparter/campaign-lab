# 10 · Final recommendation

- **Run:** runs/example-claude-design · **Company:** anthropic · **Product:** claude-design · **Mode:** mixed
- **Agent:** campaign-lab (coordinator) · **Written:** 2026-11-28 · **Status:** complete
- **Inputs:** 06-strategy, 07-copy, 08-media-plan, 08-simulation, 09-monitor and the four checkpoint decisions

## 1. Recommendation, in five lines

1. **Option:** C. That is option B's paid plan plus the approved 12-month SEO and company-page organic, as chosen at checkpoint 4.
2. **Channel:** Google Search US on Claude Design terms (59 days). LinkedIn Lead Gen Forms UK runs 39 days, released only if the day-30 gate passes: US ≥15 MQLs at ≤€450 per MQL on 2027-02-13. SEO pages (pricing, usage limits, Claude Design vs Figma, pitch decks) and 2 company-page posts a week run for 12 months.
3. **Audience:** product managers at software companies with 10–500 employees and teams of 2–150 seats, US first, then UK.
4. **Offer:** "Book a team demo", a live team demo by sales through a new form (to create). The hook test is A "Decks from your design system" vs B "Decks on brand from the start".
5. **Budget and time:** €22,500 paid over 70 days. Google runs 2027-01-15 to 03-14 (€13,500) and LinkedIn UK 2027-02-15 to 03-25 (€9,000). Organic is 8–10 h a week at €60/h for 12 months.

**Scale if the test passes (3 months):** €71,550 if both channels pass every gate, €35,630 if only Google passes, or €41,400 to hold at test pace. Steps are at most 30% a month. Month-2 money waits until a deal value and demo-to-deal data exist.

This plan replaces the earlier €18,000 recommendation from earlier internal run (user at checkpoint 2).

## 2. What it is expected to deliver

Simulated, 5,000 runs, P10 / P50 / P90. These are estimates, not facts.

| Measure | Paid part (media, main simulation) | Organic (12 months) | Combined (total cost) |
|---|---|---|---|
| MQLs | 12 / 65 / 135 | 0 / 2 / 6 | 14 / 68 / 138 |
| Cost per MQL | €165 / €341 / €804 | €4,038 / €10,458 / … | €376 / €770 / €2,786 |
| Leads | 31 / 147 / 290 | — | 37 / 154 / 298 |
| Cost per lead | — | — | €174 / €340 / €1,091 |
| CPC | €2.72 / €4.34 / €6.90 | — | — |

- **Ceiling (€300–450 per MQL, assumption):** the paid part passes at P50, and 65% of runs are under €450. All paid figures on this page come from the one main simulation.
- **By channel** (a separate per-channel run, shown here only, not in the page figures): Google US €365 per MQL, about 36 MQLs; LinkedIn UK €321, about 28 MQLs, only if the gate releases it.
- **Organic** is judged on leading indicators, not MQLs (user at checkpoint 4).
  - SEO visits: 33 / 104 / 325. All organic visits: 131 / 286 / 616.
  - SEO brings almost nothing before month 5.
  - Downside, with AI-answer click loss of 34.5–84%: 9 / 38 / 137 SEO visits.
  - Organic absolute numbers are low confidence, because keyword volumes: public data only and placeholder ranges were used.
- **Combined** cost per MQL is €770 at P50, with 16.8% of runs under €450. It is reported, but C is not failed on it, as the user decided.
- **Key metrics:** leads, cost per lead, MQLs, cost per MQL, CPC and conversion rate are all simulated. Conversion rate (click to lead) is the biggest driver; see section 5.
- **Break-even (assumption):** deal value and gross margin: connect HubSpot for your deal values (inputs file §9). Deals = campaign cost ÷ (deal value × gross margin), rounded up. Campaign cost on the total-cost basis is €51,111 at P50 and €55,452 at P90.
- **Pays off only on larger deals:** a 2–5 seat Team plan lists at about $480–1,500 a year. On the paid basis (€24,900 including hours), 19–57 such deals are needed at 100% margin, which is 28–83% of the MQLs. **The €300–450 ceiling only pays off if demos convert to larger deals** (user at checkpoint 2).
- No pipeline view: there are no confirmed deal values.

## 3. Why this option

- **Paid: B and C are the same plan.** Both channels pass the ceiling at P50 on the paid basis. A (Google only) gives about 40 MQLs at €346 and no UK read.
- **Organic: C adds the 12-month SEO and company-page plan the user approved.** It builds owned demand on own-brand and comparison terms, where vendors now own the results, and supports the landing page. Option B keeps only 6 months of page-only organic.
- **Why own-brand search:** non-brand search and LinkedIn US are $500–972 and $508–911 per MQL bottom-up (04-F5), so they fail the ceiling and are left out.
- **The gap:** no competitor ad or content sells on-brand decks and one-pagers from the buyer's own design system to non-designers (03-F6, 02-F8).
- **Sponsored articles** were considered and dropped. They reach designers, not PMs, have no role targeting or lead form, and publish no reach or open rates (08m-F8).
- **The hook A/B test can't be called** within the campaign: 10,298 clicks per variant are needed and about 1,937 expected. It will be directional only.

## 4. Risks and assumptions

**The 3 assumptions that move the result most** (combined cost per MQL, option C):
1. Paid click-to-lead on the demo form (swing −€2,125; unmeasured for Anthropic)
2. Paid CPC (+€1,847; the LinkedIn UK CPC of €7 is an assumption, and at €10.2 cost per MQL rises to about €455)
3. Paid lead-to-MQL (−€592)

**Business inputs still assumptions:**
- the MQL definition, and the ceiling of €300–450
- the USD→EUR rate of 0.92 (not sourced)
- that sales can handle the demo volume
- organic hours per post and per article, and company-page click rate
- that only the company page posts (no personal profiles)
- tools and production cost (: connect HubSpot for your deal values), deal value and margin (not found)

**Model approximations:**
- The combined model holds one blended paid block, so the UK start on day 31 and the gate are approximated by the day-30 pause.
- US holidays (18 Jan, 15 Feb) are not modelled.
- No whole-mix daily file exists, because the two channels run different lengths.
- Most benchmarks are US-based. UK B2B SaaS CPC and CPL are weak.

**Timing:** the standalone claude.ai/design closes on 2026-12-14. No ad points there, and navigational searches are excluded.

## 5. Stop rules and trigger points

- **Day 7:** Google CTR under 2.2%: switch hook. CPC over €5.07 or under 4 leads: narrow keywords, check tracking. 0 MQL from day 7: pause the part. No stop rule counts before day 7, because MLK Day falls on day 4.
- **€1,350 spent with 0 MQL:** pause the ad group or ad set.
- **From day 21, with ≥10 MQLs:** trailing 14-day cost per MQL above €450 means cut the daily budget by 30%.
- **From day 30:** above €600 per MQL, pause the part. This fires on the P10 path in about 24% of runs.
- **UK release gate, 2027-02-13:** US ≥15 MQLs at ≤€450 per MQL, otherwise no UK spend.
- **After 30 demo requests:** CPL above €270, or under 36% qualifying, means a lead-quality review with sales.
- **Google:** max CPC €6. Never move money to non-brand.
- **LinkedIn UK:** fatigue arrives around its day 18 (2027-03-04), and frequency above 4 in 7 days also counts. Either means new creative.
- **Budget steps:** at most 30% per change. No scale without a re-plan.
- **Organic:**
  - Month 3 (2027-04-14): visits below about 14 means check cadence and indexing.
  - Month 6: SEO visits near zero means check indexing and titles.
  - Month 9: no demo request from any page means move article hours to company-page posts.
  - Month 12: keep, cut or re-plan.

## 6. Before launch

- **MQL definition:** confirm it and who accepts the MQL. Confirm the €300–450 ceiling.
- **Deal value and gross margin:** provide them. The payback case depends on deals larger than a small Team plan.
- **Demo offer:** build the demo form and contact step (to create). Confirm sales capacity: about 50–114 US requests, plus the UK.
- **Final landing URL** on claude.com (never claude.ai/design) and the visuals.
- **Legal review:** UK GDPR consent text and lawful basis, the unsubscribe mechanism, and UK/US advertising law (not found). Partner quotes are labelled partner quotes, not customer proof.
- **vs-Figma page:** source every Figma statement before it is written. Ads never name Figma.
- **Guest posts:** byline "Claude Design product team, Anthropic", with the role to be named by Anthropic. The Mind the Product pitch is due by mid-December.
- **Search data:** search volume for Claude Design terms, the UK LinkedIn PM audience size and current SEO positions.
- **Quotes:** re-check the product-page quotes (P3, P4, P6, P7, P13, P15, P16, P17) word for word on the live pages. Confirm "decks" (kept by the user's ruling, backed by the PPTX export).

## 7. Sources

| Step | File | Key numbers taken from it |
|---|---|---|
| 01 | [01-competitors.md](01-competitors.md) | 7 competitors in 2 segments, UK market signals |
| 02 | [02-content.md](02-content.md) | activity scores, content gap (02-F8) |
| 03 | [03-ads.md](03-ads.md) | no competitor ad on own-design-system output (03-F6) |
| 04 | [04-market.md](04-market.md) | bottom-up US cost per MQL (04-F5), CPC and funnel rates (04-F1 to F3), organic CTR (04-F7) |
| 05 | [brand.md](../../companies/anthropic/brand.md) | proof points P1–P19, claude.ai/design closing (05-F4) |
| 06 | [06-strategy.md](06-strategy.md) | audience, offer, gate, stop rules, ceiling |
| 06b | [06b-seo.md](06b-seo.md) | keywords, titles, backlinks |
| 07 | [07-copy.md](07-copy.md), [07-verify.md](07-verify.md) | hooks A/B; verifier ready (0 fail, 7 unknown) |
| 08 | [08-media-plan.md](08-media-plan.md), [08-simulation.md](08-simulation.md) | options, scale budget; P10/P50/P90, sensitivity |
| 09 | [09-monitor.md](09-monitor.md) | day-by-day play-out, fatigue, stop-rule days |
