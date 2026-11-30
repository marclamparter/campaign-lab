# 08 Media plan: Perplexity Search API, mixed run

Step: 08-media-plan | Agent: media-planner | Run: runs/example-perplexity-search-api | Written: 2026-11-30 | Status: complete

## Summary

- **One rate everywhere:** €1 = $1.0894, ECB euro foreign exchange reference rate, 2026-11-30 [S1]. A dollar figure is divided by 1.0894. The rate is stated here once and used in every table, so the 06-D12 mix-up (€ budget divided by $ cost per lead) cannot recur.
- **Typical cost per sign-up (bottom-up, the user's first basis):** TLDR AI €51, Reddit €233, X €1,020. Cost per MQL (sign-up that buys credits, 4.9% typical rate, low confidence): €1,040, €4,750, €20,800.
- **Ceiling (€667-€1,333 per MQL, assumption), paid part:** TLDR AI passes at the typical outcome. Reddit and X fail even at their best case. All three options fail on the blended paid figure at the typical outcome; the chosen option is closest (€1,430, band €1,170-€1,750, about 7% over; inside the ceiling at a 6% credit-purchase rate).
- **Floor:** the chosen option's two paid channels need €4,830 at best-case costs and €8,520 at typical costs against €18,000 of media. TLDR AI is a read (about 255 sign-ups). Reddit at €7,000 reaches 30 sign-ups only at its typical cost (floor €6,990; 51 at best case, 10 at high case): a first signal that borders on a read. X has no paid spend.
- **Chosen at checkpoint 4 (user, 2026-11-30):** option `tldr-weighted` with one change, X's €2,000 moved to Reddit: **TLDR AI €11,000 + Reddit €7,000 + X ads €0 + €2,000 reserve on day 28**, total €20,000, 56 days from 2027-02-01, with 10 h/week organic for 12 months. X stays organic only. Paid part €21,800-€22,400 with hours; combined €62,450-€65,000. Expected 104 / 285 / 616 sign-ups, 3 / 14 / 49 MQLs, €70 per sign-up and €1,430 per MQL typical.
- **Day-28 rule, decided:** release the €2,000 reserve only to a channel at or under **€67 per sign-up**; **€110** is the outer limit (08m-D4).
- **Biggest unknown:** TLDR AI does not publish prices. The plan assumes €2,000-€3,500 per slot (an effective CPM of €3.5-€6.5); vendor data for developer newsletters is €32-€55. Get the media kit before booking.
- **Plain statement:** to pass the ceiling at the typical outcome the budget would have to sit almost entirely in TLDR AI (€1,040 per MQL), which breaks the approved three-channel mix. The mix is kept as instructed.

## Currency

One rate: **€1 = $1.0894** (ECB euro foreign exchange reference rate for 2026-11-30, from the ECB daily file [S1], read through a page summary; older 2026 snippets showed 1.11-1.13, so confirm on the ECB page before launch). Rule: USD ÷ 1.0894 = EUR. Source dollar ranges are shown in brackets only to trace the figure.

## Platform rules (current, checked 2026-11-30)

| Platform | Rule | Confidence | Source |
|---|---|---|---|
| TLDR AI | Quick Links (bottom, up to 30 words, 1 CTA), Secondary (middle, up to 50 words, 2 CTAs), Primary (top, logo, up to 100 words, 3 CTAs). 1.1-1.2M subscribers, 47% open rate. Price, click rate, minimum spend, lead time: not published ("request a media kit"). | Official page, fetched | [S2] |
| Reddit Ads | Minimum $5 a day per campaign (about €4.6). Recommended daily budget at least 3 times CPA per ad group. Auctions can overspend a day by up to 20%. One report of $20 a day and $620 lifetime for Max Campaigns, unconfirmed. | Third-party reports; Reddit's own help page not returned | [S3] |
| X Ads | No minimum budget or spend; set competitive bids and budgets. | Official pricing help via search result (fetch returned 403) | [S4] |

Effect on the plan: Reddit's daily budget of €89-€161 is far above the $5 minimum but well below 3 times a €233 CPA (about €700 a day), so Reddit stays in learning and its read is a first signal. X has no minimum, but at €36-€54 a day it cannot reach 30 sign-ups.

## Cost ranges (US vendor data, no market adjustment; market is US)

Low / typical / high, in €. Cost per sign-up and per MQL are built bottom-up from the same ranges as `data.channels` (the simulator's input); the vendor figure is a top-down cross-check.

| Metric | TLDR AI (flat) | Reddit Ads (CPC) | X Ads (CPC) |
|---|---|---|---|
| Price per slot | €2,000 / €2,650 / €3,500 (assumption) | n/a | n/a |
| Impressions per slot (opens) | 540,000 / 552,000 / 564,000 (claim) | n/a | n/a |
| Effective CPM | €3.5 / €4.8 / €6.5 (vendor €32-€55) | €7.3 / €10.1 / €13.8 [$8-$15] | €23 / €32 / €41 [$25-$45] |
| CPC | about €0.5-€0.7 (derived) | €0.55 / €1.43 / €3.70 [$0.60-$4.00] | €1.9 / €3.95 / €8.2 (CPM ÷ CTR) |
| CTR | 0.4% / 0.8% / 1.5% (per open) | 0.3% / 0.7% / 1.2% | 0.5% / 0.8% / 1.2% |
| Click to sign-up | 0.5% / 1.2% / 3% | 0.25% / 0.61% / 1.5% | 0.15% / 0.39% / 1.0% |
| **Cost per sign-up** | **€23 / €51 / €138** [$25-$150] | **€138 / €233 / €734** [$150-$800] | **€459 / €1,020 / €2,295** [$500-$2,500] |
| Sign-up to credit purchase | 3% / 4.9% / 8% (OpenView developer median 5%, proxy) | same | same |
| **Cost per MQL (low confidence)** | **€288 / €1,040 / €4,600** | **€1,725 / €4,750 / €24,467** | **€5,738 / €20,800 / €76,500** |

Sources: Idlen (2026-01-20) [S6], Toolradar (2026-04-23) [S5], daily.dev (2026-10-29) [S7], Webtonic and Directive for Reddit CPC (2026-07) [S8], Refine Labs (2026-04-01) [S9], OpenView/Lenny's (2023-08-01) [S10], Dupple for TLDR AI size and open rate [S11]. daily.dev's Reddit CPM $25-$45 is not used (same figures as its X row). The Toolradar newsletter primary-ad $80-$400 is per Toolradar MQL (demo, trial or content sign-up), not per sign-up, and is not used.

## Ceiling (worked)

- Target cost per MQL €667-€1,333 (assumption, 04-D1; not from deal value). Implied max cost per sign-up = target × rate: €20-€107 across 3-8%, **€33-€67 at the typical 5%**.
- Per channel, typical: TLDR AI €51 ÷ 4.9% = €1,040 (passes). Reddit €233 ÷ 4.9% = €4,750 (fails; best case €138 ÷ 8% = €1,725 still above). X €1,020 ÷ 4.9% = €20,800 (fails; best case €5,738).
- Blended by option (media, typical; band = 4-6% rate): TLDR-weighted as chosen (Reddit €7,000, no X ads; 285 sign-ups × 4.9% = 14.0 MQLs, €20,000 ÷ 14.0) €1,430 (€1,170-€1,750), approved split €1,780 (€1,460-€2,190), Reddit-read €1,880 (€1,540-€2,300). None passes at the typical outcome; TLDR-weighted overlaps the ceiling at a 6% credit-purchase rate.
- The day-28 gate of €110 per sign-up equals €2,200 per MQL at 5%, above the ceiling. A gate that matches the ceiling is €67 per sign-up. Recommended gate: €67, outer limit €110 as approved.
- Pipeline check: none (no confirmed deal value). Break-even:: connect HubSpot for your deal values deal value and margin; formula deals = cost ÷ (deal value × gross margin).

## Floor (worked)

30 sign-ups × cost per sign-up: TLDR AI €690-€4,140 (typical €1,530); Reddit €4,140-€22,020 (typical €6,990); X €13,770-€68,850 (typical €30,600). All three together need €18,600 at best-case costs and about €39,000 at typical costs (applies to approved-split and reddit-read). **Chosen option, two paid channels:** €4,830 best case, €8,520 typical, €26,160 high, against €18,000 of media before the reserve. **Which channel can be read:** TLDR AI yes (about 255 sign-ups with the reserve; one send gives about 52 at typical cost, so the hook test can alternate sends); **Reddit at €7,000 (€125 a day): about 30 sign-ups at typical €233 (floor €6,990), 51 at best case, 10 at high case, so a first signal bordering on a read, not a firm one; about 1.5 MQLs; €125 a day is far below 3 times CPA (about €700), so it stays in learning;** a firm read needs €9,000 or more. X: no paid spend (organic only). No option reaches 30 MQLs (typical 11-14; 15 is a first signal). Judge the test on cost per sign-up first, as the user asked.

## Budget options (paid €20,000 over 56 days from 2027-02-01, plus organic)

| | **TLDR-weighted (CHOSEN, with X's €2,000 moved to Reddit)** | Approved split (not chosen) | Reddit-read (not chosen) |
|---|---|---|---|
| Split: TLDR / Reddit / X ads / reserve | €11,000 / €7,000 / €0 / €2,000 (X organic only) | €8,000 / €7,000 / €3,000 / €2,000 | €7,000 / €9,000 / €2,000 / €2,000 |
| Total, days, daily | €20,000, 56, €357 (Reddit €125, X €0) | €20,000, 56, €357 (Reddit €125, X €54) | €20,000, 56, €357 (Reddit €161, X €36) |
| TLDR AI sends | 4 (weeks of 02-08, 02-22, 03-08, 03-22) | 3 (02-08, 03-08, 03-22) | 2-3 |
| Expected sign-ups (low / typical / high) | 104 / 285 / 616 | 83 / 229 / 492 | 78 / 217 / 460 |
| Expected MQLs (low / typical / high) | 3 / 14 / 49 | 3 / 11 / 39 | 2 / 11 / 37 |
| Cost per sign-up, blended | €32 / €70 / €192 | €41 / €87 / €241 | €43 / €92 / €256 |
| Cost per MQL, media (typical; band) | €1,430 (€1,170-€1,750) | €1,780 (€1,460-€2,190) | €1,880 (€1,540-€2,300) |
| Ceiling €1,333 at typical | no, about 7% over (cost per MQL with team hours about €1,580) | no, about 34% over | no, about 41% over |
| Floor (30 sign-ups) | yes (TLDR AI about 255; Reddit about 30 at typical only, a first signal) | yes (TLDR AI; Reddit borderline) | yes (TLDR AI and Reddit) |
| 30 MQLs | no | no | no |
| Paid team hours per week | 3-4 | 3-5 | 4-5 |
| Organic hours per week (10 h assumed capacity) | 9.5-10 | 9.5-10 | 5.5-6.5 (lean) |
| Total hours per week (15 assumed capacity) | 13-14, fits | 12.5-15, fits at the edge | 9.5-11.5, fits |
| Paid money + hours (8 weeks × €75) | €21,800-€22,400 | €21,800-€23,000 | €22,400-€23,000 |
| Organic, 12 months (hours × €75 + €300/month tools) | €40,650-€42,600 | €40,650-€42,600 | €25,050-€28,950 |
| **Total cost, money + hours** | **€62,450-€65,000** | €62,450-€65,600 | €47,450-€51,950 |
| Months | paid 2, organic 12, credit read to 2027-04-27 | same | same |

- **Why the choice:** the user chose tldr-weighted and moved X's €2,000 to Reddit because X ads could not reach the floor (about 2 sign-ups). It puts the most money where a sign-up is cheapest, and is the closest option to the ceiling; its TLDR AI read (about 255 sign-ups) is decision-grade and Reddit rises from about 21 to about 30 sign-ups (first signal bordering on a read). Paid hours stay 3-4 a week and organic 9.5-10 (X organic kept), so cost with hours is €21,800-€22,400 and combined €62,450-€65,000; the other two options are unchanged and not chosen.
- **Honest limit:** the pick passes only if TLDR AI performs at the bottom-up €51 per sign-up and the slot price stays near €2,650. If TLDR AI quotes several times that, fewer slots are bought and every option gets worse. If the user wants to pass the ceiling, the change is to drop Reddit and X and put €18,000 into TLDR AI (€1,040 per MQL typical); that is not offered as an option because it breaks the approved mix.
- A/B: 10% of the paid budget (€2,000) is ring-fenced for the hook test (alternate TLDR AI sends, two Reddit ads per ad set); volume is likely too small to call a winner by day 56.
- Stop rules (all options): skip the next TLDR AI slot if the last send is above €150 per sign-up 7 days after; pause a Reddit ad set at €800 and 0 sign-ups, or above €150 per sign-up after €2,000 or 14 days; (approved-split and reddit-read only: pause X at €1,000 and 0 sign-ups, or above €150 after €1,500); frequency cap 3 per user per week on Reddit; day 28: release the €2,000 reserve only to a channel at or under €67 per sign-up (outer limit €110, decided); no budget changes 2027-02-13 to 2027-02-16 (Washington's Birthday); no scale if cost per MQL is above €1,333 or sign-up to credit purchase is under 3% at the 2027-04-27 read.
- Scale when: a channel is at or under €67 per sign-up on 100 sign-ups; steps of at most 30%.

### Organic plans (hours × €75, 12 months, review points)

- **O-plan (pick and approved split):** guide, three comparison pages, migration guide, 2 SEO articles a month (8-12 h each), backlinks 2 h/week (0.5-1 link a month, 8-17 h per link; 7 targets in 06b-seo; fee per link: public data only), Reddit and X replies by one developer-relations engineer, one Hacker News submission. 9.5-10 h/week, €37,050-€39,000 hours + €3,600 tools.
- **O-lean (Reddit-read):** the same pages built in months 1-3, then monthly price refresh, backlinks 1 h/week, community 2 h/week. 5.5-6.5 h/week, €21,450-€25,350 + €3,600.
- **Not forecast:** search volumes, reach per Reddit, X and Hacker News post, referral visits per link, social reach loss: public data only. Downside click loss on informational queries: 38%-58% [S12]. To match the ceiling the organic plan would need about 410-640 sign-ups over 12 months (34-53 a month); organic is judged on its own measures (pages indexed, rankings, referring domains, UTM sign-ups), the combined figure is information only.
- Review points: month 3 (indexed, backlinks, UTM sign-ups), month 6 (sign-ups per hour by activity; cut the weakest), month 9 (rankings up to 4 places; AI-answer loss), month 12 (organic cost per MQL on total cost).

## 3-month scale budget (only if the test passes; from 2027-04-28)

| Scenario | Month 1 | Month 2 | Month 3 | Total |
|---|---|---|---|---|
| Hold (test run-rate, about €10,700 a month) | €10,700 | €10,700 | €10,700 | €32,100 |
| Steps of at most 30% | €13,900 | €18,100 | €23,500 | €55,500 |

Totals unchanged by the checkpoint 4 choice (same €20,000 over 56 days run-rate). Per channel: TLDR AI 65-80%, Reddit 20-35%, no X ads. Gates that release each step: cost per sign-up at or under €67 (€110 outer limit) on at least 100 sign-ups; cost per MQL at or under €1,333 on at least 15 MQLs (read 30 days after); sign-up to credit purchase at least 3% on at least 100 sign-ups; lead quality accepted by Perplexity; each step at most 30% above the month before; a channel that fails its gate loses its money. Capacity (TLDR AI sends a month, assumed 4-6; Reddit and X audience sizes) is `assumption` or: public data only.

## Comparison and gaps between bottom-up and vendor figures

| Channel | Bottom-up | Top-down (vendor) | Difference | Flag |
|---|---|---|---|---|
| TLDR AI effective CPM | €4.8 | €32-€55 (geometric mean about €43) | about 9 times | Yes: slot price is the biggest unknown |
| TLDR AI cost per MQL | €1,040 | €1,140 | -9% | No |
| Reddit cost per MQL | €4,750 | €6,360 | -25% | Yes, borderline; both above ceiling |
| X cost per MQL | €20,800 | €20,900 | 0% | No |

Segment check: the competitor segment (OpenAI, Anthropic, Google, xAI) is light on Google (0 ads on developer domains in 90 days, 06-F1, 03-F4); presence on Reddit, X and TLDR AI: public data only (RV1) and no developer newsletter sponsorship was found for any of the 11 companies (06-F5): possibly light, manual check.

## Assumptions

Rate €1 = $1.0894 [S1]; TLDR slot €2,000-€3,500 (implied by 06-D4); opens 540,000-564,000 (publisher claim); click and sign-up rates as in the table; sign-up to credit purchase 3-8% (free-to-paid proxy, could not be read); €75/h, organic 10 h/week, paid 3-5 h/week, tools €300/month (06-D8 defaults, inputs §8 could not be read); capacity 15 h/week combined. Reserve of €2,000 modelled as added to TLDR AI at day 28 (the simulator has no sign-up gate). All benchmarks are US vendor data.

## Gaps

Could not be read: TLDR AI prices, click rate, lead time; official Reddit minimum page (third-party only); X page fetched 403; search volumes and organic reach; deal value and margin; TLDR AI sends a month and Reddit/X audience sizes. Whole-slot rounding can cost one TLDR slot (about 52 sign-ups). The ECB figure was read through a page summary.

## Sources

1. ECB euro foreign exchange reference rates, daily file, USD 1.0894, 2026-11-30, accessed 2026-11-30. https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml [S1]
2. TLDR advertise, AI engineers audience, undated, accessed 2026-11-30. https://advertise.tldr.tech/audiences/ai-engineers/ [S2]
3. Single Grain, Reddit Ads cost and budget (third-party), 2026, accessed 2026-11-30. https://www.singlegrain.com/blog-posts/reddit-ads-cost-budget/ [S3]
4. X Ads pricing help, undated, accessed 2026-11-30 (search result; fetch 403). https://business.x.com/en/help/overview/ads-pricing [S4]
5. Toolradar, Cost Per Lead Benchmarks for B2B SaaS 2026, 2026-04-23. https://toolradar.com/blog/cost-per-lead-benchmarks-b2b-saas [S5]
6. Idlen, Developer Advertising Benchmarks 2026, 2026-01-20. https://www.idlen.io/blog/developer-advertising-benchmarks-2026/ [S6]
7. daily.dev, Developer Paid Media Benchmarks 2026, 2026-10-29. https://business.daily.dev/resources/developer-paid-media-benchmarks-2026-cpm-cpc-ctr-by-channel/ [S7]
8. Webtonic and Directive Consulting, Reddit CPC (benchmarks/channels.md), 2026-07 [S8]
9. Refine Labs Q1 2026 (benchmarks/channels.md), 2026-04-01 [S9]
10. Lenny's Newsletter with OpenView, free-to-paid, 2023-08-01. https://www.lennysnewsletter.com/p/what-is-a-good-free-to-paid-conversion [S10]
11. Dupple, Best Tech Newsletters to Advertise In, 2026-04-24. https://dupple.com/learn/best-tech-newsletters-to-advertise-in.md [S11]
12. Ahrefs, AI Overviews Reduce Clicks by 58%, 2026-02-04. https://ahrefs.com/blog/ai-overviews-reduce-clicks-update/ [S12]
