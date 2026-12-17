# Channel benchmarks (baseline)

Ranges only, each with source, date and region. **US** = US-based or unspecified-global vendor data; **EU/DACH** = Europe or DACH data. Most numbers are vendor or agency secondary sources, not audited: treat them as planning ranges. Older rows stay with their dates. Source IDs refer to the market research of the run that added each row (accessed 2026-11-20 unless dated otherwise). Money in the currency the source used (USD rows are not converted).

Last updated: 2026-11-20 (first fill, market researcher)

## Paid channels

| Channel | Metric | Range | Region | Industry | Source (date) | Note |
|---|---|---|---|---|---|---|
| LinkedIn | CPM | $27–40 | US | Manufacturing | Webtonic citing AdLibrary (2026-07-31) [S1] | Sample not stated |
| LinkedIn | CTR | 0.52–0.78% | US | Manufacturing | Webtonic citing Ryze AI (2026-07-31) [S1] | Document Ads median 0.62% |
| LinkedIn | Lead Gen Form conv. | 10–18% of clicks | US | Manufacturing | Webtonic (2026-07-31) [S1] | Conservative agency data 6–10% |
| LinkedIn | CPQL (cost per qualified lead) | $400–1,200 | US | Manufacturing | Webtonic citing papaverAI (2026-07-31) [S1] | Not the same as MQL: see 04-market.md |
| LinkedIn | CPM | $50–80 | EU (UK, DE, FR, NL), broad B2B | not industrial | Smarketers 2026 benchmark, search snippet only [S11] | Low confidence: page not fetched. DACH is reported as the dearest EU market |
| LinkedIn | CPC | €4–5 | EU | SaaS | Pettauer, citing Perfomato (2026-02-01) [S10] | Not industrial. NA comparison $8–12 |
| Google Search | CPC | $4.28–7.70 (avg $5.70) | US | Industrial | Webtonic citing LOCALiQ 2025 (2026) [S2] | Search snippet, primary not seen |
| Google Search | CPL | ~$86 | US | Industrial | Webtonic citing LOCALiQ 2025 [S2] | |
| Google Search | CTR | 1.30% (MDMPPC) | US | Manufacturing | Webtonic [S2] | The source gives MDMPPC's 1.30% as a CTR (checked 2026-12-17) |
| Google Search | Conversion rate | 0.50% (MDMPPC) vs 7.17% (LOCALiQ) | US | Manufacturing | Webtonic [S2] | Sources conflict strongly; plan with the low end |
| Google Search | CPC | $5.16 avg; industrial $5.26; heavy industrial $8–12 | US | Manufacturing | WebFX (2025-09-10) [S3] | Page internally inconsistent on one value |
| Google Search | CPC | €2–5 | EU | B2B keywords, generic | Search result summary, source not verified [S27] | No DE/DACH industrial or "Cobot" CPC found: MISSING. Use Keyword Planner |
| Manufacturing, all channels | CPL (B2B) | $103 aerospace / $294 automotive / $333 industrial / $779 construction | US | Manufacturing | WebFX (2025-09-10) [S3] | Website conversion rate industrial 1.32% |
| Google Display, Meta, X, Reddit, YouTube | CPC, CPM, CTR, CPL | MISSING | | | | No industrial-specific public data found in this run; fill in a later run |

Removed 2026-12-17: LinkedIn manufacturing CPC $4.80–7.90 and CPL $84–125 (Ryze AI withdrew those ranges because it could not document them).

**Toolradar** (toolradar.com, "cost per lead benchmarks B2B SaaS"): its LinkedIn, Meta, Reddit and X ranges are **cost per MQL**, as the page labels them. Use them as cost per MQL, never as cost per lead or sign-up (checked 2026-12-17).

## Awareness benchmarks (added 2026-11-23)

| Channel | Metric | Range | Region | Source (date) | Note |
|---|---|---|---|---|---|
| LinkedIn | CPM | €34.33 (2025; 2024 €26.62) | Europe? region not stated | Dreamdata via ppc.land (2026-03-10) | Vendor proxy |
| LinkedIn | CPM / CTR / CPC, awareness | $42.29 / 0.38% / $11.24 | not specified | Refine Labs (2026-04-01) | Thought leader + single image |
| Meta | CPM / CPC | €9.18 / €1.60 (2025) | Europe? not stated | Dreamdata via ppc.land (2026-03-10) | |
| Meta | CPM / CTR / CPC, awareness | $4.19 / 0.20% / $2.06 | not specified | Refine Labs (2026-04-01) | |
| Reddit | CPM / CTR / CPC | $9.33 / 0.30% / $3.11 | not specified | Refine Labs (2026-04-01) | |
| Google Display | CPC; CTR | about €0.34; 0.42% prospecting | DE | braverytechnology.com (2026, snippet) | Not B2B-specific |
| YouTube | CPV | $0.12-0.15 | US, B2B SaaS | Directive Consulting (2026, snippet) | DACH B2B CPM MISSING |
| Frequency, awareness | impressions | about 1 per account per 7 days (vendor claim) | B2B | singlegrain (undated, snippet) | Cost per landing-page visitor: MISSING, use CPC |

## Lead-gen benchmarks without LinkedIn (added 2026-11-23)

| Channel | Metric | Range | Region | Source (date) | Note |
|---|---|---|---|---|---|
| Reddit | CPC / CPM / CTR, B2B-leaning | $0.60-2.50 / $8-15 / 0.2-1.2% | not specified (US audience data) | Webtonic (2026-07-31) | Secondary, internally inconsistent; B2B tech CTR 0.2-0.5% in same page |
| Reddit | CPL B2B | $120-250 (days 1-30), $80-150 (60-90), $50-100 (mature) | not specified | Webtonic (2026-07-31) | Vendor claim, not measured |
| Reddit | CPC, B2B | $0.50-4.00 | not specified | Directive Consulting (2026-07-21) | Cites Aimers/Stackmatix |
| Meta | CPC lead gen / CPM, manufacturing | $1.50-3.00 / $2.40; Europe CPC $1.00-2.20, CPM $3.00-5.50 | US and Europe | Webtonic (2026-07-24) | Secondary; $1.50-3.00 lacks direct citation |
| Meta | CPL, manufacturing | $4.83-15.65 | not specified | Webtonic citing Spilno Agency (2026-07-24) | Single roofing-materials case; outlier, do not plan with it |
| Meta | CPL, 153 B2B advertisers | $166 prospecting; $120 retargeting | US-weighted | Metadata 2026 benchmark (search summary, snippet) | Not manufacturing-specific |
| YouTube | CPL / cost per MQL | MISSING | | | No B2B or DACH source found |

## Funnel rates (for deriving cost per MQL)

| Rate | Range | Region | Source (date) |
|---|---|---|---|
| Lead-to-MQL, manufacturing | 26% | US | First Page Sage (2025-08-01) [S4] |
| Lead-to-MQL, by channel | PPC 29%, social 30%, email 38%, SEO 41%, webinar 19%, trade shows 24% | US, 30 industries, SEO-heavy sample | First Page Sage (2025-08-01) [S4] |
| Lead-to-MQL, LinkedIn manufacturing | 22% (median, no sample named) | US | Webtonic (2026-07-31) [S1] |
| Lead-to-qualified-lead, B2B manufacturing | 10–25% | US | Webtonic [S2] |

## Online trade media (DACH)

| Outlet / format | Metric | Value | Source (date) | Note |
|---|---|---|---|---|
| Industrieanzeiger "Industrie-Insights" newsletter (Konradin) | Recipients | 7,700, weekly Tuesday | Konradin Newsletter 2026 catalogue (2026-03-31) [S5] | Open rate MISSING: ask the publisher |
| same | Price 2025 | €1,150 text/image ad; €1,750 full banner in content | Konradin Newsletter 2025 [S6] | 2026 price not found. List-based €149 / €227 per 1,000 recipients. Effective CPM needs real opens |
| Konradin whitepaper lead product | Price per lead | from €70 (price list 2024-10-01); 2026 offer states no lead guarantee | Konradin Pay per Lead 2025/2026 [S7] | |
| Vogel lead sponsoring dossier | Fixed price | €6,000 for 3 months incl. 120 leads (about €50/lead) | Vogel price list (2023-09-01) [S8] | Old list |
| Generic newsletter ads (not industrial) | Typical CPM | banner €10–30; native €20–50 | BASIC thinking (undated) [S9] | Table ambiguous; far below the industrial list price per recipient |
| Fachnewsletter | Open rate | 25–40% | BASIC thinking, citing Inxmail (undated) [S9] | Generic, not publisher data |

## Online trade media (design/UX, English; added 2026-11-28, anthropic run; sources in earlier internal run (04-market.md))

| Outlet / format | Metric | Value | Region / segment | Source (date) | Note |
|---|---|---|---|---|---|
| Smashing Magazine sponsored article | Price | EUR 5,000 per article | Global English, web design/dev | smashingmagazine.com/advertise (Oct 2026) [S4] | Reach: 240K monthly uniques, 514K monthly pageviews (site, not per article). Per-article reach MISSING |
| Smashing Magazine newsletter placement | Price | EUR 1,500; 175,000 subscribers | same | same [S4] | List price per 1,000 recipients EUR 8.57 (derived); effective CPM needs real opens: MISSING |
| UX Design Weekly sponsored link + image | Price | $500 per issue; 35,000+ subscribers | Global English, UX design | uxdesignweekly.com/?p=270 (undated, accessed 2026-11-28) | List $14.29 per 1,000 subscribers (derived); open rate MISSING |
| Hack Design featured newsletter placement | Reach | 400,000+ subscribers, 20% open rate (site-stated) | Global English, design | hackdesign.org/sponsorship (undated, accessed 2026-11-28) | Price MISSING (contact); about 80,000 opens (derived) |

## B2B SaaS, US (added 2026-11-28, anthropic run2; sources in runs/example-claude-design/04-market.md)

| Channel | Metric | Range | Region | Source (date) | Note |
|---|---|---|---|---|---|
| Google Search non-brand | CPC / landing-page CVR / CPL | $8.50-14.00 / 2.5-4.0% / $180-350 | US, SaaS | GrowthSpree (2026-04-01) [S9] | Vendor aggregate; no UK split |
| LinkedIn | CPC median / CTR median | $11.04 / 0.69% (ZenABM, 211 B2B companies); range $10.48-15.72 (HockeyStack, 2025) | US, B2B SaaS | SaaS Hero (2026-11-13) [S10] | Secondary compilation |
| LinkedIn | CPL: Lead Gen Forms / landing pages / click-to-lead | $193 / $346 / 5.9% | US-weighted, B2B | Metadata via SaaS Hero (2026-11-13) [S10] | Not demo-specific |
| Google Search (UK, not SaaS) | avg CPC / B2B services CPC | about £0.95 / £3.00-6.00 | UK | Whitehat SEO (2024 data, updated 2026-05-21) [S20] | Weak: B2B services, sector ranges unsourced |
| Demo request form | Visitor-to-demo median | 1-3% (top quartile 8-15%) | US, B2B SaaS | SaaS Hero citing Naoma (2026) [S13] | Page dates inconsistent |
| Demo request form | Qualified form lead to booked meeting | median 62% | B2B SaaS, 1M+ submissions | RevenueHero (2026-04-08) [S12] | Vendor |

Funnel rates added: lead-to-MQL B2B SaaS, PPC 36%, LinkedIn 38%, SEO 41%, email 43%, webinar 44% (First Page Sage via Prospeo, 2026, no date on page); cross-industry average 31%.

## Organic (added 2026-11-28, anthropic run2)

| Metric | Value | Region | Source (date) | Note |
|---|---|---|---|---|
| Organic CTR, position 1 / 3 / 10 | 3.6% / 0.8% / 0.1% with an AI answer; 22.6% / 5.8% / 0.5% without | US-weighted | First Page Sage (2026-09-22) [S18] | Vendor panel; AI answers on 81.6% of US queries; other studies give higher position-1 CTR |
| Position 1 CTR, informational, desktop | 1.6% with AI Overview vs 3.9% without (Dec 2025) | not stated | Ahrefs (2026-02-04) [S5] | 300,000 keywords |
| LinkedIn median impressions per post | personal 1,006; company page 659 | not stated | AuthoredUp (2026-09-08, data Jul 2025-Jun 2026) [S19] | Vendor, no sample size |
