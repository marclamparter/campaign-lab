# 08 Media plan: Claude Design, mixed run

- Step: 08-media-plan · Agent: media-planner · Run: runs/example-claude-design · Written: 2026-11-28 · Status: complete
- Connections: no ad accounts or HubSpot connected, so all costs are public benchmarks (public research); Meta excluded.

## Summary

- **Pick option B:** Google US €13,500 over 59 days (from 2027-01-15) plus LinkedIn UK €9,000 over 39 days (from 2027-02-15, released by the day-30 gate), with 6 months of page-only organic. Paid media €22,500; about 69 MQLs [08m-F4].
- **Bottom-up cost per MQL (CPC ÷ click-to-lead ÷ lead-to-MQL):** Google US €333 typical (€113–€1,392); LinkedIn UK €312 typical (€80–€1,222). Both are inside the €300–€450 ceiling (assumption) at typical, not at the high end [08m-F1, 08m-F2].
- **Vendor figures are lower and are only a cross-check:** €115–€175 Google, €120–€180 LinkedIn. Both differ from bottom-up by more than 25%; flagged below [08m-F3].
- **Organic fails the ceiling on its own:** 12 months of page plus 2 articles a month is about €4,700 per MQL. Combined cost per MQL: A €475–€550 (fails), B €414–€460 (passes, thin), C €586–€799 (fails) [08m-F5].
- **Economics:** the €300–€450 ceiling pays back only if demos turn into deals larger than a 2–5 seat Team plan; at 100% margin the €24,900 paid cost needs 19–57 such deals. Deal value: connect HubSpot for your deal values [08m-F6].
- **Sponsored articles:** considered, dropped (see Comparison).
- **Scale budget (3 months, if gates pass):** €71,550 expected, €35,630 if only Google passes; all caps are assumptions.

## Platform rules (current)

Last checked 2026-11-28 (earlier run, same day) and 2026-11-20; under 30 days old, so not re-opened. Read from help-page summaries, not full pages: verify before launch.

| Platform | Rule | Source |
|---|---|---|
| LinkedIn | Minimum $10/day and $100 lifetime per campaign; lead-gen guidance $80–$100/day for 4+ weeks; about 50 conversions a month to stabilise | [S10] (snippet) |
| Google | Judge over at least 30 conversions and about 30 days (Smart Bidding learning) | [S11] (snippet) |
| Meta | Excluded | Setup |

Both parts are far above the minimums: Google €229/day, LinkedIn UK €231/day (about $251) [08m-F7].

## Cost ranges

Typical, low and high per input; `low` is the best case for the advertiser. Currency EUR, USD converted at 0.92 (assumption, no sourced rate). All US-based unless said; no UK split exists, so UK inputs are EU and US rows (flagged).

| Input | Google US, Claude Design terms | LinkedIn UK Lead Gen Forms |
|---|---|---|
| CPC | €2.03 / €3.20 / €5.01 (EU generic B2B rows; US own-brand not found; US non-brand $8.50–$14.00) [S7, S1] | €4 / €7 / €11 (EU SaaS €4–€5; US median $11.04; typical is an assumption) [S7, S2] |
| CPM, CTR | not used; CTR not found | €38 / €54 / €80; CTR 0.38% / 0.69% / 0.78% [S7, S2] |
| Click-to-lead | 1% / 2% / 3% (demo form, vendor median) [S4] | 3% / 5.9% / 10% (general forms, not demo-specific) [S2, S7] |
| Lead-to-MQL | 36% / 48% / 60% (36% sourced, rest assumption) [S3] | 30% / 38% / 50% (38% sourced) [S3] |
| Cost per lead | €68 / €160 / €501 (derived) | €40 / €119 / €367 (derived; US reported $193) |
| **Cost per MQL, bottom-up** | **€113 / €333 / €1,392** | **€80 / €312 / €1,222** |
| Cost per MQL, top-down | €74 / €175 / €276 (US reported $80–$300) [S6] | €120 / €150 / €180 (EU, region not stated) [S5] |

The low and high cost per MQL stack all best or all worst inputs, so they are wider than a P10–P90: the earlier own-brand Google simulation gave €128 / €328 / €857 [S8].

**Assumption gaps (bottom-up vs top-down at typical):**
- Google: €333 vs €175 (+90%). The vendor range states no click-to-lead and mixes brand and non-brand.
- LinkedIn UK: €312 vs €150 (+108%). The vendor range states no region or lead type.

**Sensitivity (LinkedIn UK):** CPC is the swing input and UK data is not found. At €9 (the CPM ÷ CTR implied CPC) cost per MQL is €401; at the US median €10.2 it is €455, over the ceiling. Click-to-lead is the biggest driver for both channels (earlier simulation rank correlation −0.78).

## Ceiling (worked)

Target €300–€450 per MQL (assumption, approved at checkpoint 2) [S18]. It is not derived from deal value.

| Check | Result |
|---|---|
| Google US P50 | €333 (earlier simulated P50 €328): passes |
| LinkedIn UK P50 | €312: passes |
| Paid blended, media only | €22,500 ÷ 69 MQLs = €326 |
| Paid blended, with 30–50 paid hours (€1,800–€3,000) | €352–€370 |
| Implied max cost per lead | Google €144–€216 (48%), LinkedIn €114–€171 (38%); full span €108–€270; strategy stop rule: CPL above €270 or under 36% qualify |

**Flag:** a 2–5 seat Team plan lists at about $480–$1,500 a year (€442–€1,380). At 100% gross margin (the best case) the option B paid cost of €24,900 needs 19–57 such deals, 28–83% of 69 MQLs [08m-F6]. The ceiling therefore pays off only if sales converts demos into larger deals. Break-even formula: deals = ceil(cost ÷ (deal value × gross margin)); deal value and margin: connect HubSpot for your deal values (inputs §9). No pipeline check without confirmed values.

## Floor (worked)

| Part | 30 leads | 30 MQLs at typical | 30 MQLs at the €450 ceiling |
|---|---|---|---|
| Google US | €4,800 | €10,000 | €13,500 |
| LinkedIn UK | €3,570 | €9,360 | €13,500 |

- Google €13,500 over 59 days reaches 30 MQLs at the ceiling and 40 at typical. 15–20 conversions would be a first signal only.
- LinkedIn UK €9,000 reaches 29 MQLs at typical and about 20 at the ceiling (first signal). At the low-case rates it gets about 25 leads in 39 days, under the 50 a month LinkedIn wants; the plan stays a learning test.
- Test budget range (per channel, 30 MQLs): €10,000–€13,500. Inputs §3 test budget could not be read and Setup says "research", so the strategy's €22,500 is the cap checked here.
- A/B test ring-fence: 10% of each part (€1,350 Google, €900 LinkedIn). At about 4,260 US clicks the hook test is likely directional only.

## Budget options

Paid hours are the marketing team's (3–5 h a week, separate from organic), at €60/h. Organic is the company page only (no personal profiles); option C adds blog articles on the company blog.

| | A: Google only | **B: Google + LinkedIn UK (pick)** | C: B paid + approved organic |
|---|---|---|---|
| Paid media | €13,500 | €22,500 | €22,500 |
| Days, daily | 59, €229 | 70, €229 then +€231 from 2027-02-15 | same as B |
| Expected clicks / leads / MQLs | 4,219 / 84 / 40 (likely 30–45) | 5,505 / 160 / 69 (likely 50–75) | same as B |
| Cost per MQL, media | €333 | €326 | €326 |
| Paid hours (cost) | 25–42 h (€1,520–€2,530) | 30–50 h (€1,800–€3,000) | same as B |
| **Paid total cost per MQL** | €371–€396 | €352–€370 | €352–€370 |
| Organic | page only, 6 months, 3–4 h/week, €4,680–€6,240, 0–1 MQL | same as A | page + 2 articles a month, 12 months, 8–10 h/week, €24,960–€31,200, about 6 MQLs (2–15) |
| **Combined cost per MQL** | **€475–€550 fails** | **€414–€460 passes, thin** | **€586–€799 fails** |
| Reaches floor | yes (30 MQLs at the ceiling) | yes; UK part at typical only | yes |

Stop rules (all options, from strategy 06-D6): pause an ad group or set at €1,350 spent with 0 MQLs; from day 21 with 10+ MQLs, trailing 14-day cost per MQL above €450 cuts daily budget 30%; above €600 from day 30 pauses; max Google CPC €6; Google spend under 50% of €229/day for 7 days means do not move money to non-brand; LinkedIn frequency above 4 in 7 days or CTR down 30% means new creative; UK release gate on day 30 (2027-02-13): US 15+ MQLs at or under €450. No stop decision before day 7 (MLK Day 2027-01-18, day 4). The UK part ends 2027-03-25, before Good Friday 2027-03-26.

Scale a part when its trailing 14-day cost per MQL is at or under €450 with 15+ MQLs and sales accepts quality; steps of at most 30%, 7 days apart.

**Organic detail.** Hours per post (1–1.5) and per article (8–12) are assumptions; click rate per post and tools cost are not found. Company-page median reach is 659 impressions per post [S15]. SEO click loss from AI answers 34.5–84% [S16, S17]; social reach loss not found. Organic alone: option C about €4,700 per MQL (range €1,664–€15,600; earlier simulation P50 €5,020); option A/B about €5,460 on an assumed 1 MQL. It fails the ceiling in every option, so organic is judged on leading indicators (impressions, clicks to the demo page, returning visitors) and as landing-page support for paid, not on MQLs, until month 6. Review points: B and A at months 3 and 6 (extend only if combined stays at or under €450); C at months 3, 6, 9 and 12.

**Why B.** It is the only option that passes on both the paid part and the combined total. A leaves the UK untested and fails combined narrowly because 40 MQLs carry the organic cost. C is the strategy as approved, but its 12-month organic adds €25,000–€31,000 for about 6 MQLs and fails combined by 30–75%; if the user wants C for brand or SEO reasons, it must be approved as a leading-indicator investment, not an MQL source.

## Scale budget (3 months after a passing test)

One step of at most 30% a month per channel from test pace (Google €229/day, LinkedIn UK €231/day), steps 7+ days apart. Google money never moves to non-brand: bottom-up €460–€894 per MQL, above the ceiling.

| Scenario | Month 1 | Month 2 | Month 3 | Total |
|---|---|---|---|---|
| Hold test pace (gates met, no step) | €13,800 | €13,800 | €13,800 | €41,400 |
| Google only (UK gate failed) | €8,930 | €11,610 | €15,090 | €35,630 |
| **Both pass every gate** | €17,940 | €23,310 | €30,300 | **€71,550** |

Per channel in the expected case: Google €8,930 / €11,610 / €15,090 (€35,630); LinkedIn UK €9,010 / €11,700 / €15,210 (€35,920). Expected MQLs about 171–222 (typical cost per MQL with 0–30% diminishing returns, assumption), roughly 13–17 a week for sales.

Gates for each step:
1. Trailing 14-day cost per MQL at or under €450 in the channel, with 15+ MQLs in the last 30 days.
2. Sales accepts lead quality (at least 36% of demo requests qualify).
3. Sales confirms demo capacity for the new volume (assumed, demos per week not found).
4. Google: lost impression share to budget above 10% (assumption); if spend sits under 50% of budget, add nothing.
5. LinkedIn: frequency at or under 4 per member in 7 days, CTR not down 30%.
6. Before month 2 money is released: demo-to-deal data and a deal value from the company, because €450 per MQL pays back only on deals larger than a Team plan.

Caps are assumptions: own-brand search volume and the UK product-manager audience size: public data only. Paid hours rise to about 5–8 a week (assumption).

## Comparison: sponsored articles and trade media

Considered because the user asked at checkpoint 2. **Dropped.**

| Placement | Price | Reach | Effective CPM | Expected cost per MQL | vs main channels |
|---|---|---|---|---|---|
| Smashing sponsored article [S13] | €5,000 | 514,000 monthly page views of the whole site, not per article | could not be read | could not be read; needs about 1,150 clicks (€4.35 each) to reach €450 | Google €333, LinkedIn €312 |
| UX Design Weekly, one issue [S12] | $500 (about €460) | 35,000+ subscribers, open rate could not be read | about €65 per 1,000 opens if the 20% open rate of Hack Design [S14] applied (proxy) | could not be read; needs about 104 clicks | LinkedIn UK CPM €38–€80 |

Reasons: no per-article reach or opens, so cost per MQL cannot be built bottom-up; designer audiences, while the target is product managers; no role targeting and no lead form; the MQL profile (company size, country) cannot be filtered. The SEO step also dropped them from the backlink side (bought placements are not earned links). One UX Design Weekly issue could be a later experiment once the demo funnel is proven.

## Segment check

Design and visual-collaboration platforms (Figma, Canva, Adobe): **crowded** on LinkedIn UK (Figma 242 ads in 30 days) and on Google non-brand (about 600 Figma ads in the US); lighter on own-brand Claude Design terms [03-F4, 01-F2, S9]. Visibility next to Figma on LinkedIn UK is a risk to the UK CPC.

## Assumptions

CPC, click-to-lead, lead-to-MQL per channel (Cost ranges table); USD→EUR 0.92 (assumption, not sourced); €60/h and 10 h/week organic (inputs §8); paid hours 3–5 a week (strategy, assumption); hours per post and article (assumption); organic MQLs for A and B (assumption, scaled down from [S8]); scale caps and diminishing returns 15–30% (assumption); sales handles demo volume (user, checkpoint 2).

## Gaps

- From public Google search data. Connect Google Ads Keyword Planner API for more depth.
- From public benchmark data. Connect HubSpot API for more depth.
- Connect HubSpot for your deal values.
- Not found: [NEED: sales confirms demo capacity and UK demo staffing]; [NEED: final landing URL]; legal review of consent text and US/UK advertising law.
- Platform minimums were read from help-page summaries and not re-opened this run.

## Sources

- [S1] GrowthSpree: SaaS Google Ads Benchmarks 2026, https://www.growthspreeofficial.com/blogs/saas-google-ads-benchmarks-2026-cpc-cpl-ctr-conversion-rate-by-vertical, 2026-04-01, accessed 2026-11-28
- [S2] SaaS Hero: 2026 LinkedIn Ads CPA benchmarks, https://www.saashero.net/strategy/2026-linkedin-ads-cpa-benchmarks/, 2026-11-13, accessed 2026-11-28
- [S3] Prospeo: Lead to MQL conversion rate 2026, https://prospeo.io/s/lead-to-mql-conversion-rate, 2026 (no page date), accessed 2026-11-28
- [S4] SaaS Hero: B2B SaaS demo conversion benchmarks, https://www.saashero.net/uncategorized/b2b-saas-demo-conversion-benchmarks/, 2026-03-10, accessed 2026-11-28
- [S5] Searchlab: Google Ads vs LinkedIn Ads (2026), https://searchlab.nl/en/compare/google-ads-vs-linkedin-ads, 2026-03-17, accessed 2026-11-28
- [S6] Toolradar: CPL benchmarks B2B SaaS, https://toolradar.com/blog/cost-per-lead-benchmarks-b2b-saas, undated, accessed 2026-11-28
- [S7] Campaign Lab channel benchmarks, benchmarks/channels.md, accessed 2026-11-28
- [S8] Earlier run simulation, earlier internal run (08-simulation.json), 2026-11-28
- [S9] Earlier run media plan, earlier internal run (08-media-plan.json), 2026-11-28
- [S10] LinkedIn: Making the Most of Your Budget (snippet, unverified), https://business.linkedin.com/advertise/ads/best-practices/maximize-your-budget, undated, accessed 2026-11-28
- [S11] Google Ads Help: About Smart Bidding learning (snippet, unverified), https://support.google.com/google-ads/answer/13020501?hl=en, undated, accessed 2026-11-28
- [S12] UX Design Weekly sponsorship, https://uxdesignweekly.com/?p=270, undated, accessed 2026-11-28
- [S13] Smashing Magazine advertise, https://smashingmagazine.com/advertise, 2026-10, accessed 2026-11-28
- [S14] Hack Design sponsorship, https://www.hackdesign.org/sponsorship/, undated, accessed 2026-11-28
- [S15] AuthoredUp: how to use LinkedIn for business, https://authoredup.com/blog/how-to-use-linkedin-for-business, 2026-09-08, accessed 2026-11-28
- [S16] First Page Sage: Google CTR by ranking position, https://firstpagesage.com/seo-blog/reports/google-click-through-rates-ctrs-by-ranking-position/, 2026-09-22, accessed 2026-11-28
- [S17] Ahrefs: AI Overviews reduce clicks by 58%, https://ahrefs.com/blog/ai-overviews-reduce-clicks-update/, 2026-02-04, accessed 2026-11-28
- [S18] Anthropic inputs file, companies/anthropic/inputs.md, 2026-11-28
