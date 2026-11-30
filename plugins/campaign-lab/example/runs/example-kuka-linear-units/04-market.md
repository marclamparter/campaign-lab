# 04 Market research: KUKA robot periphery, DACH

- **Step:** 04-market · **Agent:** market researcher · **Run:** runs/example-kuka-linear-units
- **Company / product / mode:** kuka / robot-periphery / paid (awareness, €30,000 fixed, launch 2027-02-15)
- **Written:** 2026-11-29 · **Status:** partial (see Gaps: no Google Trends index, no readable trade-media price lists, no buyer verbatims)
- **Read first:** rules, playbook, learnings, `companies/kuka/inputs.md`, `benchmarks/channels.md`, output-format. `companies/kuka/brand.md` is an empty template (brand auditor runs in parallel), so no product claims are used here.
- **Connections:** public research only (no ad account, no GA4, no SEO tool). Fetched pages came through a page summary, so figures are `observed` only where a quote is on file; the rest are labelled snippet or proxy.

## Summary

- **Language:** DACH buyers search in German for the product words (Roboter, Greifer, Linearachse, Roboterzelle, Cobot-Zubehör) and in English for niche technical terms ("robot 7th axis", "robot gripper design"). Trade media are German-language. Recommend German as main copy language; English technical terms in keywords. Proxy only [S6].
- **Demand cycle:** Germany installed 24,800 industrial robots in 2025 (41% of the EU) but domestic production fell 24%; demand is expected to fall again in 2026 and recover from 2027 [S7]. A 2027-02-15 launch lands at the expected turn.
- **Calendar:** LogiMAT 16-18 Mar and HANNOVER MESSE 5-8 Apr 2027 sit inside an 8-week window from launch; Easter school holidays and Good Friday/Easter Monday dip the middle of it. **Proposed window: 2027-02-15 to 2027-04-11 (8 weeks, 56 days), about €536 a day.** Inferred, see decision 04-D1.
- **Awareness cost evidence (none for DACH industrial):** LinkedIn CPM €29.23 and CPC €4.82 (EMEA, B2B, 2025) [S1]; Western Europe broad B2B CPM $50-80, DACH reported dearest [S2]; Google Display DACH CPM €0.40-2.50 [S4]. Cost per new visitor has no public benchmark: floor is CPC ÷ new-visitor share (share not found).
- **Online trade media:** MM MaschinenMarkt publishes 684,891 page impressions and 24,521 newsletter subscribers per month [S8]; Automationspraxis newsletter has 4,259 recipient addresses [S15] and Sponsored Article PLUS packages of €3,000-4,500 [S14]. Per-article reach and open rates are not published: effective CPM: public data only.
- **Cost per MQL:** only derived US figures ($280-568 LinkedIn, $297-331 Google, $1,148-1,281 all channels industrial). Target cost per MQL is not found in the inputs file, so no comparison is possible.

## Search demand (proxy)

Source for every row: Google autocomplete, queried 2026-11-29 with `hl`/`gl` set to the country (logged out) [S6]. **Autocomplete shows what people type, not how often. Trend direction is could not be read** (Google Trends needs a browser session with scripts; the page returned no readable text). Absolute volume: not found for every term.

| Term (suggestions seen) | Language | Country | Trend direction | Proxy source |
|---|---|---|---|---|
| roboter greifer (arten, wechselsystem, elektrisch, hersteller, finger) | de | DE | public data only | autocomplete [S6] |
| roboter greifer kaufen | de | DE | public data only | autocomplete [S6] |
| cobot greifer (schunk, zimmer, schmalz) | de | DE, CH | public data only | autocomplete, same list for gl=de and gl=ch [S6] |
| linearachse roboter (kuka, abb) | de | DE | public data only | autocomplete [S6] |
| roboter siebte achse | de | DE | public data only | autocomplete, one suggestion [S6] |
| schweißpositionierer (gebraucht, pro 08, rotation) | de | DE | public data only | autocomplete [S6] |
| roboterzelle (gebraucht, kaufen, hersteller, kuka, zaun, tür) | de | DE | public data only | autocomplete [S6] |
| cobot zubehör | de | DE | public data only | autocomplete [S6] |
| robot 7th axis (rail, track, slide, fanuc, abb, vention, universal) | en | DE | public data only | autocomplete [S6] |
| robot gripper (design, mechanism, types, fingers) | en | DE | public data only | autocomplete; reads as student and hobby intent, low commercial value [S6] |
| robot linear axis (universal robot) | en | DE | public data only | autocomplete [S6] |
| roboter dresspack, roboter positionierer, robot positioner, roboter sicherheit zelle | de/en | DE | public data only | no or one suggestion: low typed demand for these exact words [S6] |

Reading (inferred): "Linearachse" and "Roboterzelle" suggestions name KUKA and ABB, so brand-plus-category searches exist. "Dress pack" has almost no typed demand under that word; the German trade term (Energiezuführung, Schlauchpaket) was not tested: not found. "Roboter greifer kaufen" is the only price-and-buy intent term found.

Market context [S7]: Germany 24,800 installations in 2025 (41% of EU), 23,700 produced (-24%), 2026 expected lower, 2027 expected higher (search snippet of computer-automation.de, citing IFR World Robotics 2026). Global end-effector market about $5.46 billion in 2025, no DACH split (vendor report, Straits Research) [S34].

## Buyer language by role

**Honest finding: no buyer verbatims were found.** Forum and Reddit searches returned vendor and trade articles only; the one forum thread found (mikrocontroller.net) was off-topic and unused. Quotes below are **editorial or vendor**, not buyers, and are labelled so. The typed queries in the table above are the nearest buyer words.

| Role | Words and questions (source type) | Theme |
|---|---|---|
| Engineer / integrator | "mit der Anwendung beginnen" before choosing a gripper: shape, weight, material, cycle time (Festo and SMC advice, vendor) [S25, S26] | Application first, then gripper |
| Engineer / safety | Cobot grippers fall under ISO/TS 15066; closing force of clamping grippers must be monitored (Audi experts quoted by trade media, editorial) [S26] | Safety of end effectors |
| Production manager (welding shop) | A 7th axis on a 5.5 m track widened the work area of a welding cobot (trade article, editorial) [S31] | Reach and multi-station use |
| Management / Mittelstand | Labour shortage named first by 50% of SMEs; 67% see automation as the remedy (survey, undated) [S27] | Fachkräftemangel as trigger |
| Purchasing | Not found: no source found | |

## Channels and trade media

Relevance is inferred from buyer roles and the sources above. Unverified channel fit is marked.

| Channel | Relevance | Why |
|---|---|---|
| LinkedIn (Sponsored Content, Document Ads, Thought Leader ads) | high | Job-title and company targeting for engineers, production managers, purchasing in DE/AT/CH; dearest CPM (see benchmarks) |
| Online trade media (sponsored articles, newsletters, banners) | high | Trade titles serving the segment (Automationspraxis, MM MaschinenMarkt, VDI-Z, Industrieanzeiger); buyer readership: public data only (unsourced; media-kit figures only); pre-fair issues timed to HANNOVER MESSE |
| Google Search | medium | Captures existing demand (Roboter greifer, Linearachse); weak fit for pure awareness; low volume terms |
| Google Display / YouTube | medium-low | Cheap CPM (DACH €0.40-2.50) but no B2B industrial data; use for retargeting and reach top-up |
| Meta | low | Cheap reach, no industrial evidence: not tested |
| Reddit, X | low | No DACH industrial buyer evidence found |

### Online trade media (DACH): price and reach

List price per 1,000 recipients is derived and is **not** an effective CPM. Effective CPM (price ÷ real opens × 1,000) needs publisher open rates: public data only for every outlet below. As a scenario only (inferred): at a generic 25-40% open rate for B-to-B newsletters (BASIC thinking, undated, from the earlier benchmark file), €935-1,100 on 4,259 recipients would be about €550-1,030 per 1,000 opens. Not publisher data.

| Outlet | Format | Price | Reach published | Basis | Source |
|---|---|---|---|---|---|
| MM MaschinenMarkt (Vogel, DE) | banner, advertorial, MM Daily/Weekly newsletter, dossier, whitepaper and webinar campaigns | could not be read (PDF price list) | 684,891 page impressions, 582,849 visits, 24,521 newsletter subscribers per month (site level) | observed on page | [S8] |
| Automationspraxis (Konradin, DE) | Sponsored Article PLUS (min. 4 weeks on homepage, LinkedIn teaser) | €3,000 / €3,750 / €4,500 packages, plus VAT, valid from 2025-10-01 (title mapping unclear) | article reach could not be read | snippet, unverified | [S14] |
| Automationspraxis | online advertorial + newsletter teaser "Highlights 2026" | €4,300 and €6,550 (labels unclear) | newsletter 4,259 recipient addresses | snippet | [S33, S15] |
| Automationspraxis | newsletter ad, RobotX-Radar, 2x per month | about €935-1,100 (2025 kit) | 4,259 recipients (H1 2025 Matomo) | snippet, mixed years | [S18, S15] |
| Automationspraxis | websession with GDPR leads, 2026-11-03 | €3,200 plus VAT; recording +€500 | lead count not stated | snippet | [S17] |
| Industrieanzeiger (Konradin) | "Industrie-Insights" newsletter | €1,150 text ad, €1,750 banner (2025) | 7,700 recipients | earlier benchmark rows | benchmarks/channels.md |
| VDI-Z / VDI Verlag | newsletter banner | €730 | 942 recipients (Aug 2025) | snippet | [S19] |
| messtec drives Automation (GIT/Wiley) | newsletter | not found | 40,000 contacts incl. e-paper | snippet | [S22] |
| at - aktuelle Technik (Vogel, CH) | online, newsletter | not found (CHF) | 5,000 visits and 4,000 newsletter recipients per month | snippet | [S21] |
| SMM/MSM (Vogel, CH) | company profile | CHF 5,500 (2,000 characters), CHF 8,500 (4,500) | print run 12,500 (SMM) | snippet | [S23] |
| Digital Manufacturing Sonderheft Robotik (Vogel) | print advertorial | €7,200 (1/1), €5,300 (junior) | about 25,251 copies print and ePaper, 2026-06-08 | snippet | [S20] |
| Technische Rundschau (CH), Industrie Magazin (AT) | all | could not be read | could not be read | kits not readable or not found | |

## Timing calendar (launch 2027-02-15)

| Date | Event | Why it matters | Source |
|---|---|---|---|
| 2026-11-24 to 26 | SPS Nürnberg 2026 (just ended) | Baseline attention; follow-up content in trade press through Dec | [S13] |
| 2027-01-27 to 28 | all about automation, Berlin | Pre-launch; a regional automation fair | [S12] |
| 2027-02-15 | Launch. AT Semesterferien 15-20 Feb (western states); CH Sportferien until about 22 Feb | Week 1 is soft in parts of AT and CH: use as learning week | Setup brief |
| 2027-02-22 | MM MaschinenMarkt issue 1-2/27 (theme Defense; handling technology) | Early trade-press slot | [S9] |
| 2027-03-02 to 05 | intec, Leipzig | Machine tools and automation | [S9] |
| 2027-03-16 to 18 | LogiMAT, Stuttgart | Intralogistics and handling; end-of-arm tooling audience | [S9, S12] |
| 2027-03-22 | MM issue 3/27 (Artificial Intelligence), timed for HANNOVER MESSE | Pre-fair issue plus dossier and special newsletter | [S9] |
| 2027-03-22 to 04-02 | DE Easter school holidays (about, varies by state); AT 20-29 Mar | Lower B2B attention mid-window | Setup brief |
| 2027-03-26 and 03-29 | Good Friday, Easter Monday (DE, AT; CH varies by canton, Zürich counts both) | Pause or low weight | Setup brief, [S24] |
| 2027-04-05 to 08 | HANNOVER MESSE (hannover.de gives 5-8; Vogel lists 5-9: use 5-8). Themes: automation and digitalization, AI; partner country Spain | Peak trade attention for automation; window's last week | [S10] |
| 2027-04-12 | MM issue 4/27 (Medical technology; safety) | After the window | [S9] |
| 2027-05-03 | MM issue 5/27 (AI in quality assurance; **end effectors**) | Topic match for grippers | [S9] |
| 2027-05-06 | Auffahrt (CH, all cantons) | Holiday | [S24] |
| 2027-05-11 to 14 | Control, Stuttgart; 05-12 to 13 all about automation, Heilbronn | Later in the year | [S9, S12] |
| 2027-05-26 | MM special issue Robotics and Automation (cobots, humanoids) | Pre-automatica | [S9] |
| 2027-06-22 to 25 | automatica, Munich (themes: physical AI, humanoids) | Biggest robotics fair of 2027; outside this window and budget | [S11] |
| 2027-11-23 to 25 | SPS 2027 (provisional, one aggregator) | | [S13] |

Seasonality of search demand: public data only (no Trends access). IFR cycle: 2026 trough, 2027 recovery [S7].

### Proposed campaign duration window (inferred)

**8 weeks: 2027-02-15 to 2027-04-11** (56 days, €30,000 fixed, about €536 per day on average). Why: (1) awareness needs repeated exposure, and LinkedIn's own frequency control works over 7-day periods [S28]; 8 weeks gives 8 such periods; (2) it ends the Sunday after HANNOVER MESSE (5-8 Apr), so pre-fair and fair attention are both inside; (3) LogiMAT (16-18 Mar) and the 22 Mar MM issue fall in weeks 5-6. **Weighting:** lighter in week 1 (Semesterferien, Sportferien), heaviest in weeks 2-5 (22 Feb-21 Mar) and week 8 (5-11 Apr); light during Easter (22 Mar-2 Apr) except fixed trade-media placements. **Alternative:** 6 weeks (15 Feb-28 Mar) ends before the fair and the Easter dip; fewer holidays, but misses the fair. Not recommended: extending to automatica (22-25 Jun): needs about 18 weeks, which €30,000 cannot cover at a useful frequency.

## Benchmarks changed (`benchmarks/channels.md`, 2026-11-29)

Added four tables: DACH awareness (LinkedIn, Display, Search, Meta, Reddit, frequency, cost per new visitor: public data only), online trade media DACH (11 outlets), derived cost per MQL (5 rows), each with region and segment tags. US and global rows are flagged; DACH figures replace the US ones only where a DACH source exists (Display CPM, Search CPC for non-industrial rows). Older rows untouched.

### Awareness benchmarks for the strategist

| Metric | DACH or EU figure | US or global figure | Adjustment |
|---|---|---|---|
| LinkedIn CPM | €29.23 EMEA [S1]; $50-80 W. Europe broad B2B, DACH dearest [S2] | $42.29 awareness [S3]; $63.19 global B2B [S2] | Plan with a DACH range of about €30-70 (inferred); real value not found until a campaign runs |
| LinkedIn CTR | 0.29-0.33% EMEA [S1] | 0.38% awareness [S3]; 0.67% [S2] | Use EMEA |
| LinkedIn CPC | €4.82 EMEA [S1] | $9.39 global [S2], $11.24 awareness [S3] | Use EMEA, flag as not DACH |
| Google Display CPM | €0.40-2.50 DACH [S4] | $0.50-2 (vendor, snippet) | DACH; B2B industrial premium unknown |
| Search CPC | non-industrial DACH rows only [S4] | industrial $5.26 (2024) [S5] | Industrial DACH not found |
| Frequency | LinkedIn control 3-30 per 7 days [S28]; agency claims 1 per 7 days to 2-3 per week [S29] | | Claim only |
| Reach | no DACH-specific audience size found | | Compute from budget ÷ CPM |
| Cost per new visitor | not found | not found | See below |

### Evidence for max cost per new visitor (strategist proposes the ceiling)

No source publishes cost per new visitor. Cost per new visitor ≥ cost per click ÷ share of clicks from new users (share not found: GA4 not connected; assume 0.6-1.0 for a brand-new campaign, **assumption**). Arithmetic from the figures above (inferred):

- LinkedIn: €4.82 ÷ 1.0-0.6 = about €5-8 per new visitor (EMEA CPC, not DACH).
- Google Search: DE average CPC €1.32 (unverified snippet) up to US industrial $5.26 [S5]: about €1.3-5, industrial DACH not found.
- Display: CPM €0.40-2.50 with a CTR of 0.2-0.5% (metric unclear) gives a click cost of about €0.08-1.25; weak evidence.
- Trade newsletters: list price per 1,000 recipients about €149-258; clicks not found.
- Scenario: €30,000 at €2 / €5 / €8 per new visitor = 15,000 / 6,000 / 3,750 new visitors. Pick the ceiling on the channel mix, not on one number.

## Cost per MQL by channel (typical, for the industry)

All inputs are US except the trade-media row. **Derived** = cost per lead ÷ lead-to-MQL rate; both inputs are in the table and in `04-market.json`. Target cost per MQL in the inputs file: not found, so no comparison is possible. Awareness run: judged on new visitors; this table is the path-to-MQL view.

| Channel | Cost per MQL | Cost per lead | Lead-to-MQL | Region | Basis | Source, date |
|---|---|---|---|---|---|---|
| LinkedIn | $280-568 | $84-125 | 22-30% | US, manufacturing | derived | Webtonic (2026-07-31), First Page Sage (2025-08-01) |
| Google Search | $297-331 | $86 | 26-29% | US, industrial | derived | LOCALiQ via Webtonic (2026), First Page Sage |
| All channels, industrial | $1,148-1,281 | $333 | 26-29% | US | derived | WebFX (2025-09-10) |
| Meta | $400-553 | $120-166 | 30% | US-weighted, B2B | derived | Metadata (2026, snippet) |
| Trade-media lead products | €208-368 | €50-70 | 19-24% | DACH | derived | Vogel (2023-09-01), Konradin (2024-10-01); rate is a US proxy |
| Display, YouTube, Reddit, X, sponsored articles | not found | | | | | No source |

## Demand gaps (inferred, thin evidence)

- Dress pack and positioner words show almost no typed demand; coverage by buyers' own terms (Energiezuführung, Schweißpositionierer) is untested.
- "Roboter greifer" results are dominated by hobby and student intent in autocomplete ("3d druck", "kinder"); commercial intent sits in "wechselsystem", "elektrisch", "hersteller", "kaufen".
- Trade-press editorial plans (MM 5/27 end effectors) match the product but come after the window.
- Switzerland: only German-speaking media found; Romandy and Ticino coverage not found.

## Changes since baseline

No earlier KUKA `04-market.json`. Benchmark file rows from the earlier internal run (LinkedIn US manufacturing, Konradin newsletter) were reused; the new tables add DACH and awareness rows.

## Gaps

- Could not be read: Google Trends index and seasonality (page returned no readable text to the browser tool). Next step: a manual Trends export for the terms above.
- From public Google search data. Connect Google Ads Keyword Planner API for more depth.
- Could not be read: prices and reach in Konradin, Vogel, VDI, Wiley and Medienart kits are image-based or compressed PDFs that could not be read; figures above are search snippets and need a written quote. Open rates: public data only everywhere.
- From public publisher data. Connect Publisher media kits and written terms for more depth.
- From public social data. Connect LinkedIn Community Management API for more depth.
- Not found: DACH industrial CPC, LinkedIn CPM and cost per new visitor; no DACH industrial benchmark exists in public sources found.
- Not found: Swiss cantonal public holidays beyond those in the brief and Sportferien 2027 dates by canton (brief's ~30 Jan-22 Feb used). Good Friday 26 Mar and Easter Monday 29 Mar are cantonal; Auffahrt 6 May national [S24].
- Konradin sponsored article tiers (€3,000 / €3,750 / €4,500) and Highlights (€4,300 / €6,550): which title or format each belongs to is unclear.
- Possible prompt injection: none seen.

## Sources

See `04-market.json` `sources` (S1-S34). All accessed 2026-11-29.
