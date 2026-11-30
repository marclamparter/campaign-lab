# Step 7: Verify

- Step: 07-verify (verifier, round 2, re-verify after rework round 1)
- Agent: verifier
- Run folder: runs/example-kuka-linear-units
- Written: 2026-11-29 (round 2; round 1 archived in raw/07-verify-r0.json)
- Status: complete
- Company / product / mode: kuka / robot-periphery / paid
- Language checked: German (copy), English (commentary)

## Summary

- **Verdict: ready for checkpoint.** No claim or rule fails. All seven round-1 fails are fixed and re-checked.
- **Counts.** Claims and front-page fields: 22 pass, 0 fail, 3 unknown (25 traced). Rules: 8 pass, 0 fail, 3 unknown (11 checked). Research spot-check (kept from round 1): 4 pass, 0 fail, 1 unknown.
- **Round-1 fails now fixed:** brochure labelled "(Englisch)" in every place it is offered (LinkedIn headline, H7, H10, D4, landing offer and button); the unsourced follow-up sentence is cut; 06 message_why and 07 hook_why attribute the core message to the brand file, not to KUKA; the landing page has one button; the "engineers meet reach first" and "buyers read trade media" sentences are gone or stated as hypothesis; "no rival publishes" is scoped to the channels checked (6 of 11 rivals unscored, confirmed in 02-content).
- **Live check this round:** the KUKA linear-units page lists one brochure only, "KUKA Linear units EN - pdf, 1,1 MB", with no German version and no form fields in view. The download target is not readable, so the gate is still unknown (claim 8).
- **Unknown, not rework:** (8) the brochure is ungated, a checkpoint 2 assumption that needs a live check; (15) LinkedIn job-title targeting is not checked in Campaign Manager; (18) the 06 offer field states "ungated" without the assumption label. Also open: the consent privacy link and the article's advertising label (rules 4 to 6).
- **Measurement:** no front-page field names GA4 as the measuring tool. 06-strategy.md still does in four places (lines 111, 136, 146, 152); the strategist should align the md with the JSON.

## Claim trace

Result key: pass, fail, unknown. Fixes are one line and touch only what breaks a fact, law or brand rule. "Round 1" means the round-1 verifier result. Rows 11 to 26 cover the strategy and copy front-page fields.

| # | Claim | Location | Source | Result | Reason | Fix |
|---|---|---|---|---|---|---|
| 1 | "Bis zu vier Roboter auf einer Lineareinheit" / "Bis 4 Roboter je Lineareinheit" | A.intro; google_A H1; landing sub and benefit 1; article teaser; newsletter line | P5 [S1]; live page [S2] | pass | Matches "Up to four robots can be operated on a single linear unit." Unchanged from round 1. | |
| 2 | "Mehr Reichweite für Ihren KUKA-Roboter" | A.intro; landing headline; article headline | Brand core message [S1]; "a further axis" [S2] | pass | Follows from the further axis and P5. "Reichweite" is the copy's word; the brand file marks the message as its own grouping, not a KUKA quote. | |
| 3 | "KUKA bietet Zusatzmodule für alle Traglastklassen" / "Module für jede Traglastklasse" | B.intro; google_B H1; landing sub and benefit 2 | P1 [S1, S3, S4] | pass | Full sentence is P1 verbatim. The H1 is a shorter paraphrase of "alle Traglastklassen". | |
| 4 | "Zusatzmodule für KUKA-Roboter" | B.intro; google H5, D1; article headline | P1 [S4] | pass | Matches "Additional modules for KUKA robots". The round-1 "passende" wording is gone. | |
| 5 | "für Vollautomation und Mensch-Roboter-Kollaboration" | google D3; landing benefit 2 | P1 [S4] | pass | Verbatim. | |
| 6 | "Wir beraten Sie gerne bei der Auswahl des richtigen Zusatzmoduls" | A and B description; google D2, H8; landing benefit 3 and consultation link; article teaser | P2 [S3] | pass | Verbatim on the de-de page. | |
| 7 | "Broschüre als PDF, 1,1 MB, Englisch" | A and B headline; google H7, H10, D4; landing offer and button | "KUKA Linear units EN - pdf, 1,1 MB" [S2] | pass | Round-1 fail fixed: labelled English in all places. The live page lists only the English brochure. | |
| 8 | "Die Broschüre öffnet sich direkt als PDF. Sie müssen dafür kein Formular ausfüllen." | landing, after the click | Checkpoint 2 assumption [S14]; live page shows no form fields [S2] | unknown | "Ungated" is an assumption. The download target is not readable, so the gate is not confirmed. | Confirm the gate on the live page (or KUKA confirms). If gated, cut the sentence and "kein Formular". Not a rework trigger. |
| 9 | "eine weitere Achse" | landing outcome; article teaser | "you add a further axis to the robot" [S2] | pass | German rendering of KUKA's English wording. | |
| 10 | "Baureihen KL 100, KL 250-3, KL 4000 und KL 5000" | landing proof | Model list on the linear-units page [S2] | pass | Names match. KL 5000 weight and reach (P6) are not used. | |
| 11 | 06 data.message: "a KUKA linear unit adds an axis and can carry up to four robots (P5), with modules for all payload classes (P1) and advice on choosing the right one (P2)" | 06-strategy data.message | P5, P1, P2 [S1]; "a further axis" [S2] | pass | Every part traces. "Carry" reads closer to payload than P5's "operated". The fact is not changed, so this is not a fail. | Optional, wording only: "operate up to four robots". |
| 12 | 06 data.message_why: "The brand file's core message for the line is to extend what the robot can do" | 06-strategy data.message_why | Brand core messages, Robot periphery [S1] | pass | Round-1 fail fixed: attributed to the brand file, not to KUKA. | |
| 13 | 06 data.message_why: "'linearachse roboter' is typed with KUKA in autocomplete" | 06-strategy data.message_why | Autocomplete [S5]; 04-F2 (proxy) | pass | Round-1 spot-check: suggestions "kuka roboter linearachse" and "abb roboter linearachse". Proxy; suggestions change over time. | |
| 14 | 06 data.message_why: "in the channels checked (owned sites, earned trade media, GitHub; LinkedIn, YouTube and X could not be read; 6 of 11 rivals unscored) no rival publishes dated German 7th-axis selection content" | 06-strategy data.message_why | 02-content [S12]: 6 of 11 scores null; content_gaps for the 7th-axis segment | pass | Round-1 fail fixed: scoped to the channels checked, with the unmeasured channels named. Counts match 02-content. | |
| 15 | 06 data.channel_why: "LinkedIn targets engineers and production managers by job title" | 06-strategy data.channel_why | 04-market channels, from benchmark articles [S13] | unknown | Platform targeting options were not checked in Campaign Manager. Benchmark only. | Confirm the job-title options in Campaign Manager before booking. Not a rework trigger. |
| 16 | 06 data.channel_why: "clears its floor at about €384 a day" | 06-strategy data.channel_why; 06-D3 | €21,500 ÷ 56 days = €384 [S6]; playbook §6 floor | pass | Round-1 fail fixed (was €455 on a €25,500 figure). €384 is above the playbook's about $50 a day under-delivery guide. | |
| 17 | 06 data.channel_why: "Trade media publishes issues before the fairs; readership could not be read" | 06-strategy data.channel_why | Vogel MM issues 22 Feb and 22 Mar 2027, before HANNOVER MESSE [S13] | pass | Round-1 fail fixed: the "buyers read" claim is gone and readership is stated as could not be read. The calendar was read for one outlet only (MM); noted in Gaps. | |
| 18 | 06 data.offer: "KUKA linear units brochure ... ungated" | 06-strategy data.offer | Checkpoint 2 assumption [S14]; 06 assumptions list [S6] | unknown | Front-page field states "ungated" as a fact. The brand file marks gating "unknown" [S1]. | Add "(assumption, checkpoint 2)" to the offer field. Confirm as in row 8. |
| 19 | 06 data.hook: "Mehr Reichweite für Ihren KUKA-Roboter: Bis zu vier Roboter auf einer Lineareinheit." | 06-strategy data.hook | As rows 1 and 2 | pass | Same wording as the copy. | |
| 20 | 07 hook_why: "The brand file's core message for the line is more reach and axes with linear units" | 07-copy data.hook_why | Brand core messages [S1] | pass | Attribution correct (round-1 fail fixed). | |
| 21 | 07 hook_why: "P5 gives it a concrete number (up to four robots on one unit)" | 07-copy data.hook_why | P5 [S1] | pass | Matches P5. | |
| 22 | 07 hook_why: "Hypothesis: A (reach, P5) brings new visitors more cheaply than B (all payload classes, P1)" | 07-copy data.hook_why | Labelled hypothesis (07-D1, 06-D8) | pass | Stated as a hypothesis. The round-1 "engineers meet reach first" sentence is removed. | |
| 23 | 07 cta_why: "Awareness is judged on new visitors, so 'Lineareinheiten entdecken' sends people to the page rather than a form" | 07-copy data.cta_why | 06-D1, 06-D5 [S6] | pass | Matches the awareness goal and the CTA. | |
| 24 | 07 cta_why: "The page's one button is the English brochure PDF (ungated is an assumption to confirm)" | 07-copy data.cta_why | Assumption labelled in the same sentence | pass | Round-1 fail fixed: one button; the assumption is labelled. | |
| 25 | 07 cta_why: "the consultation stays as a text link for the MQL path" | 07-copy data.cta_why | inputs §1 MQL definition, labelled assumption [S17] | pass | Matches inputs §1 (a) as an assumption to confirm. | |

Counts for this table: 22 pass, 0 fail, 3 unknown (rows 8, 15, 18).

## Brand fit

- **Address form:** formal "Sie" throughout (A, B, landing, Google, article, newsletter). Pass.
- **Tone:** factual, no hype, no humour, no emoji, no price talk, no superlatives. Matches the brand file's tone section (S1). Pass.
- **Terms:** "Zusatzmodul(e)" and "Roboterperipherie" match KUKA's de-de wording (P2 page, S3). "Lineareinheiten" matches the German page slug the KUKA language selector points to (`/de-de/produkte-leistungen/robotersysteme/roboterperipherie/lineareinheiten`, read from a fetch summary, not opened), so the term looks like KUKA's own. Pass, with that confirmation still open.
- **Brand file fit:** "7. Achse" is out of ad text (keywords only); CAD, prices, competitor names and "kostenlos" are absent. Pass.

No brand fail. No tone change requested.

## Rules check

Result key: pass, fail, unknown.

| Rule | Result | Note |
|---|---|---|
| One CTA per asset | pass | LinkedIn: the intro's "Lineareinheiten entdecken" and the preset button "Mehr erfahren" go to the same page. Google: H9 and H10 both lead to the page. Landing: one button (the brochure); the consultation is a text link, the round-1 fix. |
| A and B differ only in the test variable | pass | LinkedIn: first intro sentence only. Google: pinned headline 1 only. UTM content differs (tracking, not copy). Landing page identical. |
| Character limits | pass | LinkedIn headline 64 (70 recommended); intro A 117, B 111 (150 recommended, 600 max); description 65 (100 recommended). Google pinned H1 A 30/30, B 30/30; shared headlines max 29; descriptions D1 60, D2 83, D3 82, D4 89 (90 max); display path 15/15 and 9/15. All recounted by hand. |
| Consent line on the form (GDPR) | unknown | Consent text present, unticked, with withdrawal stated. The privacy link is the placeholder [PRIVACY_URL]. Needs the KUKA privacy URL and legal review. |
| No misleading claims (UWG DE/AT, Swiss UWG) | unknown | Round-1 fails fixed (English label, follow-up sentence cut). Remaining: "kein Formular" is unconfirmed (row 8). |
| Article labelled as advertising | unknown | The Konradin label is not confirmed. The article runs only with confirmed views per article. |
| No unfair or unverifiable comparisons | pass | No competitor named; "kostenlos" and CAD absent. |
| No superlatives without proof | pass | "Mehr" is a comparative against the robot without the unit; "bis zu vier" is a maximum. |
| Brand: formal Sie and brand terms | pass | See Brand fit. |
| Budget within €30,000 net | pass | LinkedIn €21,500 + Google €4,000 + article up to €4,500 = €30,000 (article list price €3,000 to €4,500 plus VAT; 04-F7). |
| Front-page measurement basis (no GA4) | pass | No front-page field names GA4 as the measuring tool. 06-strategy.md still does: line 111 (§9, "GA4 new users"), line 136 (§11, winning metric), line 146 (new-visitor share), line 152 (law, cookie consent and GA4 counts). Line 163 says GA4 is replaced. The strategist should align the md. |

Counts: 8 pass, 0 fail, 3 unknown.

## Research spot-check

Kept from round 1 (raw/07-verify-r0.json). Nothing in 04-market or 02-content has changed for these claims.

| # | File | Claim | Source | Result | Note |
|---|---|---|---|---|---|
| 1 | 04-market | HANNOVER MESSE runs 5 to 8 April 2027 (04-F9) | S8 | pass | Page lists "05.04.2027 bis 08.04.2027". |
| 2 | 04-market | LinkedIn EMEA CPM €29.23, CPC €4.82, CTR 0.29 to 0.33% (04-F11) | S10 | pass | Figures match. Source says ranges are not comparable (no common period); article dated 2026-02-01. |
| 3 | 02-content | FANUC H-frame positioner launch 2026-02-26 (02-F11) | S11 | pass | Page says "posted 26.02.2026". |
| 4 | 04-market | "linearachse roboter" autocompletes "kuka" and "abb" (04-F2, 06-F3) | S5 | pass | Returned "kuka roboter linearachse" and "abb roboter linearachse". Proxy; suggestions change over time. |
| 5 | 04-market | Sponsored Article PLUS €3,000 to €4,500 plus VAT; newsletter 4,259 recipients (04-F7) | S9 | unknown | Media-kit URL returned 404 after redirect. Confirm with Konradin before booking. Not a rework trigger. |

Counts: 4 pass, 0 fail, 1 unknown.

## Gaps

- Not found: [NEED: German version of the linear-units brochure. Only "KUKA Linear units EN - pdf, 1,1 MB" is listed on the page (S2, round 2). The copy keeps "(Englisch)".]
- Could not be read: [NEED: confirm the brochure is ungated (row 8). The page shows no form fields, but the download target is not readable.]
- Not found: [NEED: German linear-units page URL. The language selector points to `/de-de/produkte-leistungen/robotersysteme/roboterperipherie/lineareinheiten` (fetch summary, not opened). KUKA to confirm, then use it for final URLs and UTMs.]
- Not found: [NEED: privacy URL and legal review of the consent line (GDPR, UWG DE/AT, Swiss UWG).]
- Not found: [NEED: Konradin's article label, current price list, views per article and article facts (rules 5 and 6).]
- Not found: [NEED: LinkedIn job-title options and German preset labels, checked in Campaign Manager (row 15; "Mehr erfahren").]
- Not found: [NEED: analytics tool that reads the UTMs and counts new visitors (no GA4).]
- Not found: [NEED: KUKA's confirmed follow-up text after the consultation form.]
- For the strategist: 06-strategy.md still names GA4 in §9 (line 111), §11 (lines 136, 146) and the law line (152). The JSON and the copy use UTM plus platform data. Front-page fields are clean.
- For the research owners: 04-market data.channels "why" still reads "Buyers read Automationspraxis, MM MaschinenMarkt, VDI-Z; pre-fair issues". It no longer reaches the 06 front-page fields, but readership is unsourced. Source it or drop it.
- Not re-traced this round: 06 data.timing (LogiMAT 16 to 18 March comes from one search snippet, S12 in 04-market); the MM calendar was read for one outlet (row 17).
- From public Google search data. Connect Google Ads Keyword Planner API for more depth.
- Fetches this round: 1 of 10 (linear-units page).

## To create

- **German landing page hero and benefit copy** on the existing German linear-units page. Legal and within the budget (not media spend). Listed in the copy as "to create".
- **Automationspraxis sponsored article** (headline, teaser, newsletter line). Only if Konradin confirms views per article; the €4,500 maximum is inside the €30,000. Not a fail while conditional.

## Sources

1. S1 KUKA brand file, companies/kuka/brand.md (internal, updated 2026-11-29, accessed 2026-11-29)
2. S2 KUKA, Linear units (en-de), https://www.kuka.com/en-de/products/robot-systems/robot-periphery/linear-units (undated; read in round 1 and round 2 as a fetch summary, accessed 2026-11-29)
3. S3 KUKA, Roboterperipherie (de-de), https://www.kuka.com/de-de/produkte-leistungen/robotersysteme/roboterperipherie (undated, accessed 2026-11-29)
4. S4 KUKA, Robot periphery (en-de), https://www.kuka.com/en-de/products/robot-systems/robot-periphery (undated, accessed 2026-11-29)
5. S5 Google autocomplete, hl=de gl=de, https://suggestqueries.google.com/complete/search?client=firefox&hl=de&gl=de&q=linearachse%20roboter (undated, accessed 2026-11-29; round-1 spot-check)
6. S6 06-strategy.json, runs/example-kuka-linear-units (internal, 2026-11-29)
7. S7 07-copy.json, runs/example-kuka-linear-units (internal, 2026-11-29)
8. S8 hannover.de, HANNOVER MESSE 2027, https://www.hannover.de/Wirtschaft-Wissenschaft/Messen-Kongresse/Top-Messen/Hannover-Messe-2027 (undated, accessed 2026-11-29; round-1 spot-check)
9. S9 Automationspraxis media kit, https://automationspraxis.industrie.de/mediadaten (404 after redirect, accessed 2026-11-29; round-1 spot-check)
10. S10 Pettauer, European LinkedIn Advertising Benchmarks 2025-2026, https://pettauer.net/de/linkedin-ads-benchmarks-europa-2025-2026/ (2026-02-01, accessed 2026-11-29; round-1 spot-check)
11. S11 FANUC Europe, H-Frame positioner launch, https://www.fanuc.eu/eu-en/news/launch-fanucs-h-frame-positioner-simplifies-specification-automated-arc-welding-systems (2026-02-26, accessed 2026-11-29; round-1 spot-check)
12. S12 02-content.json, runs/example-kuka-linear-units (internal, 2026-11-29)
13. S13 04-market.json, runs/example-kuka-linear-units (internal, 2026-11-29; calendar from Vogel, its S9)
14. S14 learnings.md, checkpoint 2 notes (internal, 2026-11-29)
15. S15 raw/07-verify-r0.json, round-1 verifier output (internal, 2026-11-29)
16. S16 06-strategy.md, runs/example-kuka-linear-units (internal, GA4 lines, 2026-11-29)
17. S17 inputs.md, companies/kuka/inputs.md (internal, 2026-11-29)
