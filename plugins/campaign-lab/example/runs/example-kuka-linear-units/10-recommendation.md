# 10 · Final recommendation: KUKA linear units, awareness, DACH

- Run: runs/example-kuka-linear-units · Company: kuka · Product: robot-periphery · Mode: paid · Agent: campaign-lab · Written: 2026-11-29
- Status: complete. Every number is simulated (cl-simulate, 5,000 runs) or an assumption; nothing has been launched or spent.

## 1. Recommendation

- **Option:** C, chosen at checkpoint 4.
- **Channel:** LinkedIn single image ads (€19,000, CPM bidding, cap 3 per member per 7 days) plus Google Search on linear-unit terms (€4,000). €7,000 is held to day 28 and then released, to Google if it stays at or under €12 per new visitor, otherwise to LinkedIn.
- **Audience and role:** production and automation engineers who plan robot cells, in DACH manufacturing companies with 50+ staff (assumption).
- **Offer:** KUKA linear units (7th axis). "Up to four robots on one linear unit" (hook A) is tested against "modules for all payload classes" (hook B). The brochure is the offer: German version and no-form download are both assumptions. The consultation is a secondary text link.
- **Budget and duration:** €30,000 net of VAT, about €536 a day, 56 days, 2027-02-15 to 2027-04-11 (covers LogiMAT and Hannover Messe).
- **Scale if the test passes:** hold at €16,000 a month (€48,000 over 3 months) or step up to €20,900 / €27,000 / €35,000 (€82,900). Released only when cost per new visitor is at or under €12 over 14 days, at least 1,500 new visitors are counted via UTM, frequency stays under 3 a week, Google is limited by budget rather than volume, and KUKA confirms the brochure and the consultation path.

## 2. What it is expected to deliver (option C, P10 / P50 / P90)

| Metric | P10 | P50 | P90 | Basis |
|---|---|---|---|---|
| New visitors | 1,683 | 2,552 | 3,901 | simulated |
| Cost per new visitor | €7.69 | €11.76 | €17.83 | simulated per run (cl-simulate 1.5) |
| CPM | €35.77 | €48.96 | €66.15 | simulated |
| Impressions | 453,532 | 612,764 | 838,764 | simulated |
| Reach (LinkedIn) | 97,031 | 102,891 | 104,736 | simulated, capped by the assumed 105,000-member pool |
| Frequency (LinkedIn, whole run) | 2.79 | 3.99 | 6.00 | simulated |

- **Ceiling:** €12 per new visitor (proposed from research, approved at checkpoint 2; an assumption, not confirmed by KUKA). C passes at P50 by €0.24; the chance of finishing under €12 is 52% (simulated). CPM stays within the €30–60 target at P50 and under the €70 maximum at P90.
- **Targets:** new visitors land at the low end of the 2,500–5,000 target. The reach target (40,000–100,000) and the frequency target (6–12) cannot both be met with a pool of 105,000.
- **Path to MQLs:** information only. New visitors build a retargeting pool for KUKA's module-advice consultation, which is the MQL path (inputs §1a). There's no number, because the visitor-to-request rate has no source.
- **Break-even (assumption):** deals to break even = €30,000 ÷ (deal value × gross margin); deal value for one deal to pay back = €30,000 ÷ gross margin. Deal value and gross margin: connect HubSpot for your deal values (inputs §9).

## 3. Why this option

C has the lowest cost per new visitor for the full €30,000 (€11.76 at P50, simulated; B €12.39; A €13.81 if its unmodelled €4,500 article brings no visitors). It passes the €12 ceiling at P50 (52% chance under it) and is the only option whose P90 CPM stays under €70. It also holds back €7,000 until day 28, so the money can follow whichever channel proves cheaper. The article in option A only pays off with about 20,800 views per article, and nobody has confirmed views.

Option A looks cheaper at P50 (€11.74 against €11.76), but A's €11.74 covers only €25,500 of its €30,000: the €4,500 article is not modelled and its visitors are not counted, so A is not like for like; the article pays only with about 20,800 confirmed views. C also keeps CPM under €70 at P90 (A €75).

## 4. Risks and assumptions

- **Biggest drivers (sensitivity):** Google CPC, then LinkedIn CPM, then LinkedIn CTR. None is measured for DACH industrial.
- **Benchmark gap:** LinkedIn's bottom-up cost per new visitor (€18.2 typical) is about three times the vendor-based figure (€6.0).
- **Simulation approximations:**
  - The €7,000 release is modelled as LinkedIn from day 29 with no gate.
  - The audience size range (80,000–300,000) was run only at 105,000 reachable members.
  - Google reach is indicative.
- **Business assumptions:**
  - ceiling €12 per new visitor and CPM €30–60;
  - audience size and roles (50+ staff, engineers);
  - new-visitor share 0.6–1.0, measured via UTM plus platform data (no GA4);
  - German brochure exists, and the download has no form;
  - budget net of VAT;
  - MQL definition is the template default;
  - deal value and margin: connect HubSpot for your deal values.
- **Research gaps:** LinkedIn and Meta ad libraries, social channels and Google Trends: public data only; 6 of 11 competitors are unscored.

## 5. Stop rules and trigger points

- **CPM** above €70 for 7 days after day 7: broaden the audience before changing the bid (manual check).
- **Cost per new visitor** above €12 over a rolling 14 days from day 14: pause the weaker hook and move up to 30%. If both hooks are above it by day 28, shift to buying reach and report it as missed (manual check).
- **CTR** below 0.20% after 10,000 impressions per ad: replace the ad. Fires in 2.7% of runs, around day 12.
- **Frequency** above 3 per member per 7 days: lower the cap or broaden the audience (manual check).
- **The €9.60 LinkedIn CPC flag** fires in 83% of runs by day 27, because typical CPC is about €13. Keep it as a warning only, not a stop.
- **A/B:** no winner can be called by day 28 (11% of runs). A call on CTR is likely only by day 56 (47%). A call on cost per new visitor is not simulated.
- **Fatigue:** CTR enters the warning band around day 44 in 57% of runs. Refresh the creative before Hannover Messe.

## 6. Before launch

- Confirm a German linear-units brochure exists. If not, put "(Englisch)" back in the headline, H7, H10, D4, landing offer and button (UWG).
- Confirm the brochure downloads without a form.
- Get KUKA's text for after the consultation form is sent.
- Legal review of the consent line and the privacy URL (GDPR).
- If the article is booked, confirm the advertising label with Konradin (UWG DE/AT, Swiss UWG), and book only with confirmed views per article.
- Check LinkedIn job-title targeting and audience size in Campaign Manager. Check linear-unit keyword volume and CPC in Keyword Planner.
- Choose the analytics tool that counts UTM visitors.
- Confirm the MQL definition, the ceiling and the budget. Visuals are placeholders.

## 7. Sources

Run files: [01-competitors](01-competitors.md), [02-content](02-content.md), [03-ads](03-ads.md), [04-market](04-market.md), [05-brand](05-brand.md), [06-strategy](06-strategy.md), [07-copy](07-copy.md), [07-verify](07-verify.md), [08-media-plan](08-media-plan.md), [08-simulation](08-simulation.md), [09-monitor](09-monitor.md). Key numbers come from 08-simulation (08s-F1 to F5, F7), 08-media-plan (08m-F1 to F3, F6) and 09-monitor (09-F2 to F5), with the sources those files cite.
