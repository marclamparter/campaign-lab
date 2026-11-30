# Step 7: Verify

- Step: 07-verify (verifier, post-checkpoint-3 re-check of round 2)
- Agent: verifier
- Run folder: runs/example-kuka-linear-units
- Written: 2026-11-29 (re-check after checkpoint 3; round 2 archived in raw/07-verify-r1.*; round 1 in raw/07-verify-r0.json)
- Status: complete
- Company / product / mode: kuka / robot-periphery / paid
- Language checked: German (copy), English (commentary)
- Scope this pass: only what changed since round 2 (07-copy changes_after_verifier with source "checkpoint 3"; 06-strategy ungated label, GA4 removal, 'operate'). No fetches.

## Summary

- **Verdict: ready.** No claim or rule fails. The checkpoint 3 edits are applied; the German brochure, the ungated gate and the open items are labelled as assumptions or 'to confirm', not as observed facts.
- **Counts (claims and front-page fields):** 21 pass, 0 fail, 4 unknown (25 traced). Rules: 8 pass, 0 fail, 4 unknown (12 checked). Research spot-check (unchanged): 4 pass, 0 fail, 1 unknown.
- **Checkpoint 3 changes checked:**
  - German brochure: the copy offers 'Broschüre als PDF' without a language label. The only brochure on KUKA's page is 'KUKA Linear units EN - pdf, 1,1 MB' (S2). The German version is the user's assumption, so the claim is `unknown` (row 7), not `pass`.
  - '(Englisch)', 'englischsprachig' and 'Englische Broschüre' are gone from the copy. The 1,1 MB size is dropped. Checked: no English label remains in any copy field.
  - Google D4 shortened to 'Sehen Sie sich die KUKA Lineareinheiten an. Broschüre als PDF.' (62/90). Fits.
  - Ungated is labelled as an assumption in the landing field, the cta_why, the claim map and needs (rows 8, 18).
  - Open items (privacy link, Konradin article label, LinkedIn job-title targeting, KUKA's post-form text) are listed as 'to confirm' in the copy needs and gaps.
  - 06-strategy: the offer field now labels 'ungated' and 'German' as assumptions (row 18); the JSON names no GA4; the message says 'operate' (row 11).
- **UWG risk (flag, not a fail):** if no German brochure exists, the German ads and landing page offer a PDF that is English without the English label. That is a misleading offer under the UWG (and the Swiss UWG for CH). The same applies to 'kein Formular' if the brochure turns out to be gated. Fallback in 07-D7 (restore '(Englisch)') is listed under row 7. Confirm with KUKA before launch.
- **Limits recounted:** LinkedIn headline 53/70, H7 17/30, H10 17/30, D4 62/90 (was 89). Other limits unchanged: intro A 117 and B 111; the largest description is now D2 at 83/90; headlines max 29; H1 30/30 each.
- **Measurement:** the 06-strategy.json names no GA4. 06-strategy.md was not in this re-check's input list and was not re-read; round 2 cited its lines 111, 136, 146 and 152, so the md still needs aligning (see Gaps).

## Claim trace

Result key: pass, fail, unknown. Assumptions are labelled as assumptions and are never shown as observed. Fixes are one line and touch only what breaks a fact, law or brand rule.

| # | Claim | Location | Source | Result | Reason | Fix |
|---|---|---|---|---|---|---|
| 1 | "Bis zu vier Roboter auf einer Lineareinheit" / "Bis 4 Roboter je Lineareinheit" | A.intro; google_A H1; landing sub and benefit 1; article teaser; newsletter line | P5 [S1]; live page [S2] | pass | Matches "Up to four robots can be operated on a single linear unit." Unchanged. | |
| 2 | "Mehr Reichweite für Ihren KUKA-Roboter" | A.intro; landing headline; article headline | Brand core message [S1]; "a further axis" [S2] | pass | Follows from the further axis and P5. The brand file marks the message as its own grouping, not a KUKA quote. Unchanged. | |
| 3 | "KUKA bietet Zusatzmodule für alle Traglastklassen" / "Module für jede Traglastklasse" | B.intro; google_B H1; landing sub and benefit 2 | P1 [S1, S3, S4] | pass | Full sentence is P1 verbatim. Unchanged. | |
| 4 | "Zusatzmodule für KUKA-Roboter" | B.intro; google H5, D1; article headline | P1 [S4] | pass | Matches "Additional modules for KUKA robots". Unchanged. | |
| 5 | "für Vollautomation und Mensch-Roboter-Kollaboration" | google D3; landing benefit 2 | P1 [S4] | pass | Verbatim. Unchanged. | |
| 6 | "Wir beraten Sie gerne bei der Auswahl des richtigen Zusatzmoduls" | A and B description; google D2, H8; landing benefit 3 and consultation link; article teaser | P2 [S3] | pass | Verbatim on the de-de page. Unchanged. | |
| 7 | "Broschüre als PDF" (German version assumed): LinkedIn headline, H7, H10, D4, landing offer and button | A and B headline; google H7, H10, D4; landing offer and button | User assumption, checkpoint 3 (to confirm with KUKA). S2 lists only "KUKA Linear units EN - pdf, 1,1 MB". | unknown | Changed at checkpoint 3 from a labelled English brochure to an unlabelled German one. The German file is not on the page; the user's assumption is not a fail. If no German version exists, the offer is misleading (UWG; Swiss UWG for CH). Labelled here as an assumption, not as observed. | Confirm the German brochure with KUKA before launch. If none exists, restore '(Englisch)' in the five places (headline 64/70, H7 28/30, H10 28/30, D4 73/90, landing offer and button), as in 07-D7. |
| 8 | "Die Broschüre öffnet sich direkt als PDF. Sie müssen dafür kein Formular ausfüllen." | landing, after the click | Checkpoint 2 assumption, kept at checkpoint 3 (to confirm with KUKA); live page shows no form fields [S2] | unknown | "Ungated" is an assumption, labelled in the landing field, cta_why, claim map and needs. The download target is not readable, so the gate is not confirmed. | Confirm the gate with KUKA (or on the live page). If gated, cut the sentence and "kein Formular". Not a rework trigger. |
| 9 | "eine weitere Achse" | landing outcome; article teaser | "you add a further axis to the robot" [S2] | pass | German rendering of KUKA's wording. Unchanged. | |
| 10 | "Baureihen KL 100, KL 250-3, KL 4000 und KL 5000" | landing proof | Model list on the linear-units page [S2] | pass | Names match. Unchanged. | |
| 11 | 06 data.message: "a KUKA linear unit adds an axis and can operate up to four robots (P5), with modules for all payload classes (P1) and advice on choosing the right one (P2)" | 06-strategy data.message | P5, P1, P2 [S1]; "a further axis" [S2] | pass | 'Operate' now matches P5's "operated". Wording fix from round 2 applied. | |
| 12 | 06 data.message_why: "The brand file's core message for the line is to extend what the robot can do" | 06-strategy data.message_why | Brand core messages, Robot periphery [S1] | pass | Attributed to the brand file, not KUKA. Unchanged. | |
| 13 | 06 data.message_why: "'linearachse roboter' is typed with KUKA in autocomplete" | 06-strategy data.message_why | Autocomplete [S5]; 04-F2 (proxy) | pass | Round-1 spot-check. Proxy; suggestions change over time. Unchanged. | |
| 14 | 06 data.message_why: "in the channels checked (...; 6 of 11 rivals unscored) no rival publishes dated German 7th-axis selection content" | 06-strategy data.message_why | 02-content [S12]: 6 of 11 scores null | pass | Scoped to the channels checked; counts match 02-content. Unchanged. | |
| 15 | 06 data.channel_why: "LinkedIn targets engineers and production managers by job title" | 06-strategy data.channel_why | 04-market channels, from benchmark articles [S13] | unknown | Platform targeting options not checked in Campaign Manager. | Confirm the job-title options in Campaign Manager before booking. Not a rework trigger. |
| 16 | 06 data.channel_why: "clears its floor at about €384 a day" | 06-strategy data.channel_why; 06-D3 | €21,500 ÷ 56 days = €384; playbook §6 | pass | Above the playbook's about $50 a day under-delivery guide. Unchanged. | |
| 17 | 06 data.channel_why: "Trade media publishes issues before the fairs; readership: public data only" | 06-strategy data.channel_why | Vogel MM issues 22 Feb and 22 Mar 2027 [S13] | pass | Readership stated as: public data only. One outlet's calendar read. Unchanged. | |
| 18 | 06 data.offer: brochure "ungated" and "in German" | 06-strategy data.offer | Checkpoint 2 and checkpoint 3 assumptions [S14, S18]; 06 assumptions list | unknown | Fix applied: both are now labelled as assumptions in the field. The gate and the German file are still unconfirmed. | Confirm as in rows 7 and 8. |
| 19 | 06 data.hook: "Mehr Reichweite für Ihren KUKA-Roboter: Bis zu vier Roboter auf einer Lineareinheit" | 06-strategy data.hook | As rows 1 and 2 | pass | Same wording as the copy. Unchanged. | |
| 20 | 07 hook_why: "The brand file's core message for the line is more reach and axes with linear units" | 07-copy data.hook_why | Brand core messages [S1] | pass | Attribution correct. Unchanged. | |
| 21 | 07 hook_why: "P5 gives it a concrete number (up to four robots on one unit)" | 07-copy data.hook_why | P5 [S1] | pass | Matches P5. Unchanged. | |
| 22 | 07 hook_why: "Hypothesis: A (reach, P5) brings new visitors more cheaply than B (all payload classes, P1)" | 07-copy data.hook_why | Labelled hypothesis (07-D1, 06-D8) | pass | Stated as a hypothesis. Unchanged. | |
| 23 | 07 cta_why: "Awareness is judged on new visitors, so 'Lineareinheiten entdecken' sends people to the page" | 07-copy data.cta_why | 06-D1, 06-D5 | pass | Matches the awareness goal and CTA. Unchanged. | |
| 24 | 07 cta_why: "The page's one button is the brochure PDF (German version and ungated access are assumptions to confirm with KUKA)" | 07-copy data.cta_why | Assumptions labelled in the same sentence | pass | The English label is gone; both assumptions are labelled. | |
| 25 | 07 cta_why: "the consultation stays as a text link for the MQL path" | 07-copy data.cta_why | inputs §1 MQL definition, labelled assumption [S17] | pass | Matches inputs §1 (a) as an assumption to confirm. Unchanged. | |

Counts for this table: 21 pass, 0 fail, 4 unknown (rows 7, 8, 15, 18).

## Brand fit

- **Address form:** formal "Sie" throughout (A, B, landing, Google, article, newsletter). Pass.
- **Tone:** factual, no hype, no humour, no emoji, no price talk, no superlatives. Matches the brand file's tone section (S1). Pass.
- **Terms:** "Zusatzmodul(e)" and "Roboterperipherie" match KUKA's de-de wording (S3). "Lineareinheiten" matches the German page slug from the language selector (read from a fetch summary in round 1, not opened). Pass, with that confirmation open.
- **Brand file fit:** "7. Achse" is out of ad text (keywords only); CAD, prices, competitor names and "kostenlos" are absent. Pass.

No brand fail. No tone change requested.

## Rules check

Result key: pass, fail, unknown.

| Rule | Result | Note |
|---|---|---|
| One CTA per asset | pass | LinkedIn: intro "Lineareinheiten entdecken" and preset button "Mehr erfahren" go to the same page. Google: H9 and H10 lead to the page. Landing: one button (the brochure); the consultation is a text link. |
| A and B differ only in the test variable | pass | LinkedIn: first intro sentence only. Google: pinned headline 1 only. UTM content is tracking. Landing page identical. |
| Character limits (recounted this round) | pass | LinkedIn headline 53 (70 recommended; was 64 with the English label); intro A 117, B 111; description 65. Google: H1 A 30/30, B 30/30; H7 "Broschüre als PDF" 17/30; H10 "Broschüre ansehen" 17/30; D4 62/90 (was 89); largest description now D2 83/90; headlines max 29; display path 15/15 and 9/15. |
| Consent line on the form (GDPR) | unknown | Consent text present, unticked, withdrawal stated. Privacy link is [PRIVACY_URL]. Needs KUKA's privacy URL and legal review. |
| No misleading claims (UWG DE/AT, Swiss UWG) | unknown | Risk flagged: if no German brochure exists, the German offer misleads (row 7). 'Kein Formular' is unconfirmed (row 8). Not a fail on the user's assumptions. |
| Offer as labelled (German brochure, ungated) | unknown | Both are labelled assumptions in copy and 06. Confirm with KUKA and on the live page before launch (rows 7, 8, 18). |
| Article labelled as advertising | unknown | Konradin label not confirmed. The article runs only with confirmed views per article. |
| No unfair or unverifiable comparisons | pass | No competitor named; no 'kostenlos'; no CAD. |
| No superlatives without proof | pass | "Mehr" is a comparative against the robot alone; "bis zu vier" is a maximum. |
| Brand: formal Sie and brand terms | pass | See Brand fit. |
| Budget within €30,000 net | pass | LinkedIn €21,500 + Google €4,000 + article up to €4,500 = €30,000. |
| Front-page measurement basis (no GA4) | pass | 06-strategy.json and the copy name no GA4 (UTM plus platform data). 06-strategy.md not re-read this round; see Gaps. |

Counts: 8 pass, 0 fail, 4 unknown.

## Research spot-check

Unchanged from round 1 (raw/07-verify-r0.json) and round 2. No fetches this round.

| # | File | Claim | Source | Result | Note |
|---|---|---|---|---|---|
| 1 | 04-market | HANNOVER MESSE runs 5 to 8 April 2027 (04-F9) | S8 | pass | Page lists "05.04.2027 bis 08.04.2027". |
| 2 | 04-market | LinkedIn EMEA CPM €29.23, CPC €4.82, CTR 0.29 to 0.33% (04-F11) | S10 | pass | Figures match; source says ranges are not comparable; article dated 2026-02-01. |
| 3 | 02-content | FANUC H-frame positioner launch 2026-02-26 (02-F11) | S11 | pass | Page says "posted 26.02.2026". |
| 4 | 04-market | "linearachse roboter" autocompletes 'kuka' and 'abb' (04-F2, 06-F3) | S5 | pass | Proxy; suggestions change over time. |
| 5 | 04-market | Sponsored Article PLUS €3,000 to €4,500 plus VAT; newsletter 4,259 recipients (04-F7) | S9 | unknown | Media-kit URL returned 404. Confirm with Konradin before booking. Not a rework trigger. |

Counts: 4 pass, 0 fail, 1 unknown.

## Gaps

- Not found: [NEED: German linear-units brochure. Assumed at checkpoint 3 (user); only "KUKA Linear units EN - pdf, 1,1 MB" is listed on the page (S2). Without it the English label returns (07-D7).]
- Could not be read: [NEED: confirm the brochure is ungated (assumption, checkpoint 2; row 8). The page shows no form fields, but the download target is not readable.]
- Not found: [NEED: German linear-units page URL. Language selector candidate `/de-de/produkte-leistungen/robotersysteme/roboterperipherie/lineareinheiten`, not opened. KUKA to confirm, then use for final URLs and UTMs.]
- Not found: [NEED: privacy URL [PRIVACY_URL] and legal review of the consent line (GDPR, UWG DE/AT, Swiss UWG).]
- Not found: [NEED: Konradin's article label, current price list, views per article and article facts (rules 'article labelled' and spot-check 5).]
- Not found: [NEED: LinkedIn job-title options and German preset labels, checked in Campaign Manager (row 15; "Mehr erfahren").]
- Not found: [NEED: analytics tool that reads the UTMs and counts new visitors (no GA4).]
- Not found: [NEED: KUKA's confirmed text after the consultation form (copy has a neutral thank-you plus this placeholder).]
- For the strategist: 06-strategy.json names no GA4 now (checkpoint 3). 06-strategy.md was not re-read in this pass; round 2 cited its lines 111, 136, 146 and 152 for GA4. Confirm the md is aligned.
- For the research owners: 04-market data.channels "why" still says buyers read the trade titles; readership unsourced. Not on the front page now.
- Not re-traced: 06 data.timing (LogiMAT 16 to 18 March from one snippet); MM calendar read for one outlet only.
- From public Google search data. Connect Google Ads Keyword Planner API for more depth.
- Open items to confirm (checkpoint 3): privacy link, ad label for the Konradin article, LinkedIn job-title targeting, KUKA's post-form text. All listed as 'to confirm'; none is a fail.
- Fetches this re-check: 0 (none needed).

## To create

- **German landing page hero and benefit copy** on the existing German linear-units page. Legal and within the budget (not media spend). Listed in the copy as "to create".
- **Automationspraxis sponsored article** (headline, teaser, newsletter line). Only if Konradin confirms views per article; the €4,500 maximum is inside the €30,000. Not a fail while conditional.

## Sources

1. S1 KUKA brand file, companies/kuka/brand.md (internal, updated 2026-11-29)
2. S2 KUKA, Linear units (en-de), https://www.kuka.com/en-de/products/robot-systems/robot-periphery/linear-units (undated; round-1 and round-2 fetch summary, accessed 2026-11-29)
3. S3 KUKA, Roboterperipherie (de-de), https://www.kuka.com/de-de/produkte-leistungen/robotersysteme/roboterperipherie (undated, accessed 2026-11-29)
4. S4 KUKA, Robot periphery (en-de), https://www.kuka.com/en-de/products/robot-systems/robot-periphery (undated, accessed 2026-11-29)
5. S5 Google autocomplete, hl=de gl=de (undated, accessed 2026-11-29; round-1 spot-check)
6. S6 06-strategy.json, runs/example-kuka-linear-units (internal, 2026-11-29)
7. S7 07-copy.json, runs/example-kuka-linear-units (internal, 2026-11-29)
8. S8 hannover.de, HANNOVER MESSE 2027, https://www.hannover.de/Wirtschaft-Wissenschaft/Messen-Kongresse/Top-Messen/Hannover-Messe-2027 (round-1 spot-check)
9. S9 Automationspraxis media kit, https://automationspraxis.industrie.de/mediadaten (404 after redirect; round-1 spot-check)
10. S10 Pettauer, European LinkedIn Advertising Benchmarks 2025-2026, https://pettauer.net/de/linkedin-ads-benchmarks-europa-2025-2026/ (2026-02-01; round-1 spot-check)
11. S11 FANUC Europe, H-Frame positioner launch, https://www.fanuc.eu/eu-en/news/launch-fanucs-h-frame-positioner-simplifies-specification-automated-arc-welding-systems (2026-02-26; round-1 spot-check)
12. S12 02-content.json, runs/example-kuka-linear-units (internal)
13. S13 04-market.json, runs/example-kuka-linear-units (internal; calendar from Vogel)
14. S14 learnings.md, checkpoint 2 notes (internal, 2026-11-29)
15. S15 raw/07-verify-r0.json, round-1 verifier output (internal)
16. S16 06-strategy.md, GA4 lines (round 2; not re-read this pass)
17. S17 inputs.md, companies/kuka/inputs.md (internal)
18. S18 checkpoint 3 notes from the user (2026-11-29): German brochure assumed; small fixes; open items as to confirm. Assumptions, not verified facts.
