# Step 7: Verify

- Step: 07-verify (verifier, round 1)
- Agent: verifier
- Run folder: runs/example-kuka-linear-units
- Written: 2026-11-29
- Status: complete
- Company / product / mode: kuka / robot-periphery / paid
- Language checked: German (copy), English (commentary)

## Summary

- **Verdict: rework.** 23 copy and front-page claims traced: 11 pass, 7 fail, 5 unknown. 10 rules checked: 6 pass, 2 fail, 2 unknown. 5 research claims spot-checked: 4 pass, 1 unknown.
- **Biggest fact fail:** the only brochure KUKA lists is "KUKA Linear units EN - pdf, 1,1 MB" [S2]. Every German "Broschüre als PDF" line (LinkedIn headline, Google H7, H10, D4, landing offer and CTA) presents it as German. Fix: label it "(Englisch)" or use a German version once KUKA confirms one.
- **Front-page fields:** "KUKA's own core message" (06 message_why and 07 hook_why) attributes the brand auditor's grouping to KUKA [S1]. Two more front-page claims have no source: "engineers meet the robot's reach first" (07 hook_why) and "buyers read trade media" (06 channel_why). "No rival publishes" (06 message_why) overstates a check that did not cover LinkedIn [S14].
- **Landing page:** two CTAs (download and consultation). The rule is one CTA per asset.
- **Closed gap:** P1, P2 and P5 were re-read on the live KUKA pages and match verbatim [S2, S3, S4]. P6 also matches (KL 5000 "up to 5 t", "Can be extended up to 31 meters") [S2], so the brand file can move P6 from unclear to current. The copy does not use P6.
- **Open:** the Automationspraxis price page returned 404 [S9], so the Sponsored Article PLUS price (3,000 to 4,500 plus VAT) is unconfirmed.

## Claim trace

Result key: pass, fail, unknown. Fixes are one line and touch only what breaks the fact, law or brand rule. The copywriter makes the change.

| # | Claim | Location | Source | Result | Reason | Fix |
|---|---|---|---|---|---|---|
| 1 | "Bis zu vier Roboter auf einer Lineareinheit" | A.intro; google_A H1; landing sub and benefit 1; article teaser | P5 [S2] | pass | Verbatim: "Up to four robots can be operated on a single linear unit." | |
| 2 | "Mehr Reichweite für Ihren KUKA-Roboter" | A.intro; landing headline; article headline | Brand core message [S1]; "you add a further axis" [S2] | pass | KUKA does not use "Reichweite"; "more reach" follows from P5 and the further axis. | |
| 3 | "Zusatzmodule für alle Traglastklassen" | B.intro; google_B H1; landing sub and benefit 2 | P1 [S3, S4] | pass | Matches the de-de page wording. | |
| 4 | "Die passende Erweiterung für Ihren KUKA-Roboter" and "die passende Lineareinheit" | B.intro; article headline | P1 [S3]; "Fits any robot size" is the auditor's inference [S1] | unknown | P1 says modules are for KUKA robots, not that each one fits every robot. "passend" as a fit promise rests on the auditor's inference. | Use P1 wording ("Zusatzmodule für Ihren KUKA-Roboter") or get KUKA's fit statement. |
| 5 | "für Vollautomation und Mensch-Roboter-Kollaboration" | google D3; landing benefit 2 | P1 [S4] | pass | Verbatim. | |
| 6 | "Zusatzmodule / Lineareinheiten für KUKA-Roboter" | google H3, H5, D1 | P1 [S3] | pass | Matches "Additional modules for KUKA robots". | |
| 7 | "Wir beraten Sie gerne bei der Auswahl des richtigen Zusatzmoduls" | A and B description; google D2, H8; landing benefit 3 and secondary CTA | P2 [S4] | pass | Verbatim. | |
| 8 | "Broschüre als PDF" in German, "Broschüre als PDF laden", "(1,1 MB)" | A and B headline; google H7, H10, D4; landing offer and main CTA | "KUKA Linear units EN - pdf, 1,1 MB" [S2]; inputs §6 [S7] | fail | The only listed brochure is English. The German copy presents it as German-language. | Add "(Englisch)" to each line, or use a German brochure once KUKA confirms one. |
| 9 | "Die Broschüre öffnet sich direkt als PDF. Sie müssen dafür kein Formular ausfüllen." | landing, after the click | Checkpoint 2 assumption [S13]; the page mentions no form [S2] | unknown | "Ungated" is a checkpoint 2 assumption. The page does not say whether the download is gated. | Confirm on the live page before launch, or drop "kein Formular". |
| 10 | "Nach dem Absenden meldet sich KUKA zu Ihrer Anfrage." | landing, after the form | None (copywriter flagged [NEED]) | fail | No source says KUKA follows up. The rule needs a source. | Replace with KUKA's confirmed follow-up text, or cut the sentence until KUKA confirms it. |
| 11 | "weitere Achse" (landing outcome, article teaser) | landing outcome; article teaser | "you add a further axis to the robot" [S2] | pass | German rendering of KUKA's English wording; says no more than the source. | |
| 12 | "Baureihen KL 100, KL 250-3, KL 4000 und KL 5000" | landing proof | Model names on the linear-units page [S2] | pass | Names match. | |
| 13 | "Der Beitrag zeigt, welche Fragen Sie vor der Auswahl klären sollten." | article teaser | No article body yet [NEED, S7] | unknown | A promise about content that does not exist yet. The article is conditional on views per article. | Hold until KUKA supplies the facts and the outline. |
| 14 | 06 data.message: "...can carry up to four robots (P5)..." | 06-strategy data.message | P5 [S2] | pass | P5 says "operated". "Carry" can read as payload. | Optional: "operate". |
| 15 | 06 data.message_why: "KUKA's own core message for the line is to extend what the robot can do" | 06-strategy data.message_why | Brand core message, the auditor's grouping, no KUKA quote [S1] | fail | Attributes the auditor's grouping to KUKA. No KUKA page says this. | Change to "The brand file's core message for the line is ...". |
| 16 | 06 data.message_why: "no rival publishes dated German 7th-axis selection content" | 06-strategy data.message_why (also 06-F2) | Content gaps [S14]; LinkedIn, YouTube, X could not be read; 6 of 11 rivals unscored [S14] | fail | Absolute claim. The check covered owned and earned channels only. | "In the owned and earned channels checked, no rival publishes dated German 7th-axis selection content." |
| 17 | 07 data.hook_why: "Engineers who plan robot cells meet the robot's reach first" | copy data.hook_why | None | fail | A buyer-behaviour claim with no source. Same pattern as the lesson in learnings.md (2026-11-28). | Present as the hypothesis: "We test whether reach (P5) or fit (P1) brings new visitors more cheaply." |
| 18 | 07 data.hook_why: "KUKA's own line message is more reach with linear units" | copy data.hook_why | As row 15 [S1] | fail | Same attribution problem as row 15. | "The brand file's core message for the line is more reach with linear units." |
| 19 | 06 data.channel_why: "buyers read DACH trade media such as Automationspraxis before trade fairs" | 06-strategy data.channel_why | Media kits [S9, S15]; calendar [S15]; per-article views could not be read [S15] | fail | Media kits show circulation and a pre-fair issue calendar. Nothing shows that the target role reads these titles. | "Trade media publishes issues before the fairs [S15]; readership of the target role is could not be read." |
| 20 | 06 data.channel_why: "LinkedIn targets engineers and production managers by job title" | 06-strategy data.channel_why | Benchmark articles [S15] | unknown | Platform targeting was not checked in Campaign Manager this run. | Confirm the job-title options in Campaign Manager before booking. |
| 21 | 06 data.channel_why: LinkedIn "clears its floor at about €455 a day" | 06-strategy data.channel_why; 06-D3 | €25,500 ÷ 56 days [S12]; playbook §6 floor | pass | €25,500 ÷ 56 = €455 a day, above the playbook's under-delivery guide of about $50 a day. | |
| 22 | 07 data.cta_why: "the consultation is the MQL path" | copy data.cta_why | MQL definition (a), labelled assumption [S7, §1] | pass | Matches the labelled assumption. | |
| 23 | 07 data.cta_why: "the ungated brochure gives them a reason to stay" | copy data.cta_why | As row 9 | unknown | Depends on the brochure being ungated, which is not confirmed. | As row 9. |

Counts for the claim table: pass 11, fail 7, unknown 5.

## Brand fit

- **Address form:** formal "Sie" in all German copy. The CTAs are imperatives without a pronoun ("Jetzt Lineareinheiten entdecken", "Lineareinheiten entdecken"). No "du" forms found. Pass. KUKA's own CTAs use "Sie" ("Kontaktieren Sie uns"), so "Entdecken Sie die Lineareinheiten" would match the brand file more closely. Style choice, not a fail.
- **Vocabulary:** Lineareinheit, Zusatzmodul, Traglastklasse and Mensch-Roboter-Kollaboration are KUKA's terms [S3, S4]. "7. Achse" stays out of ad text, as the brand file asks [S1]. Pass.
- **Tone:** measured, no hype, no superlatives, no price, no emoji, no em dashes in ad text. Pass.
- **Flag (not a fail):** "passende" in B (rows 4 and the article headline) is not KUKA's word. KUKA says "richtigen Zusatzmoduls" [S4]. "Mehr Reichweite" is the team's phrasing, not KUKA's. Both fit within the brand file's core messages [S1].

## Rules check

| Rule | Result | Note |
|---|---|---|
| One CTA per asset, matched to the goal | fail | Landing page has a main CTA ("Broschüre als PDF laden") and a secondary CTA with a different action ("Beratung anfragen"). Fix: make the consultation a text link below the proof line. LinkedIn intro CTA and the preset button "Mehr erfahren" lead to the same page; pass. Google RSA headlines are one asset; pass. |
| A and B differ only in the test variable | pass | LinkedIn: only the first sentence of the intro differs. Google: only pinned headline 1 differs. Same image, headline, description, CTA, landing page. UTMs differ by variant only. |
| Character limits | pass | LinkedIn intro 117 (A) and 120 (B) against 150 recommended, 600 max. Headline 53 against 70. Description 65 against 100. Google headlines all 30 or fewer (I counted the pinned and shared ones). Descriptions all 90 or fewer (D2 is 83). Display path 15 and 9 of 15. |
| Consent line on the form (GDPR) | unknown | Consent text present and unticked [S7 inputs §5]. The privacy link is a placeholder "[Datenschutzerklärung]" with no URL. Fix: add the privacy URL and have legal review. |
| No misleading claims (UWG DE/AT, Swiss UWG) | fail | Driven by rows 8 (German label on an English brochure) and 10 (unsourced follow-up). Fix as those rows. |
| No unfair or unverifiable comparisons | pass | No competitor named, no "kostenlos", no comparison in ad text. |
| No superlatives without proof | pass | No superlatives. "Mehr Reichweite" is a comparative with no named rival, backed by P5. |
| Article labelled as advertising | unknown | Konradin's label not confirmed. Required for commercial content under UWG. Fix: confirm "Anzeige" or "Sponsored" with Konradin. |
| Budget within €30,000 net of VAT | pass | LinkedIn €21,500 + Google €4,000 + article up to €4,500 = €30,000. Article price is quoted plus VAT, so the net figure is the one to budget. |
| Brand: formal Sie, brand terms | pass | See Brand fit. |

Rules counts: pass 6, fail 2, unknown 2.

## Research spot-check

Five claims from 01 to 05, chosen because the strategy relies on them. Opened the source and checked the quote and date.

| File | Claim | Source | Result | Note |
|---|---|---|---|---|
| 04-market, 04-F9 | HANNOVER MESSE runs 5 to 8 April 2027 | hannover.de [S8] | pass | Page lists "05.04.2027 bis 08.04.2027". Basis of the window's end. |
| 04-market, 04-F11 | LinkedIn EMEA CPM €29.23, CPC €4.82, CTR 0.29 to 0.33% | Pettauer [S10] | pass | All three figures match. Caveat: the article says the ranges have no common measurement period and mixed currencies, and the data is 2025. Research dates it 2026-01; the article is dated 1 Feb 2026. |
| 02-content, 02-F11 | FANUC H-frame positioner launch 2026-02-26 | FANUC Europe [S11] | pass | Page says "posted 26.02.2026". |
| 04-market, 04-F2 and 06-F3 | "linearachse roboter" autocompletes "kuka" and "abb" | Google autocomplete, de [S5] | pass | Returned "kuka roboter linearachse" and "abb roboter linearachse" today. Proxy: suggestions change over time. |
| 04-market, 04-F7 | Sponsored Article PLUS €3,000 to €4,500 plus VAT; newsletter 4,259 recipients | Automationspraxis media kit [S9] | unknown | The media-kit URL returned 404 after the redirect. The PDFs were unreadable in research [S15]. The strategy relies on the €4,500 maximum (06-D3). Fix: confirm the current price list with Konradin before booking. |

Spot-check counts: pass 4, fail 0, unknown 1.

Not spot-checked: the Güdel and igus ad counts (03-F5), the Schunk GitHub count (02-F5), and the KUKA KL 100 page facts (02-F2). Google's ad library is a dynamic page, and the budget here is 15 fetches.

## Gaps

- Not found: [NEED: a German version of the linear-units brochure. Only "KUKA Linear units EN - pdf" is listed [S2]. Rows 8 and 9.]
- Not found: [NEED: the German linear-units URL for the final URLs and UTMs. The brand file has only the en-de path [S1].]
- Not found: [NEED: privacy URL and legal review of the consent line (GDPR, UWG, Swiss UWG).]
- Not found: [NEED: KUKA's follow-up after the consultation form (row 10).]
- Not found: [NEED: KUKA's confirmation that the brochure is ungated (rows 9 and 23).]
- Not found: [NEED: article facts from KUKA, Konradin's label and the current price list (rows 13 and the article label rule; spot-check 5).]
- Not found: [NEED: German LinkedIn preset labels. "Mehr erfahren" was not checked in Campaign Manager.]
- Not found: [NEED: which analytics tool reads the UTMs and counts new visitors (no GA4).]
- From public ad library data. Connect Meta Ad Library API for more depth.
- Brand file update for the brand auditor (not a copy fail): P6 now matches the linear-units page ("Up to 5 t", "Can be extended up to 31 meters") [S2]. P1, P2 and P5 match live pages (rows 3, 5, 7, 1).

## To create

- Hero and benefit copy on the existing German linear-units page (inputs §6). Not a fail; it is an asset the copy offers, not a claim.

## Sources

1. S1 KUKA brand file, companies/kuka/brand.md (internal, 2026-11-29, accessed 2026-11-29)
2. S2 KUKA, Linear units (en-de), https://www.kuka.com/en-de/products/robot-systems/robot-periphery/linear-units (undated, accessed 2026-11-29)
3. S3 KUKA, Robot periphery (en-de), https://www.kuka.com/en-de/products/robot-systems/robot-periphery (undated, accessed 2026-11-29)
4. S4 KUKA, Roboterperipherie (de-de), https://www.kuka.com/de-de/produkte-leistungen/robotersysteme/roboterperipherie (undated, accessed 2026-11-29)
5. S5 Google autocomplete, hl=de gl=de, https://suggestqueries.google.com/complete/search?client=firefox&hl=de&gl=de&q=linearachse%20roboter (undated, accessed 2026-11-29)
6. S6 Konradin Industrie, Content Marketing 2026 (not re-read here; cited in the run as a snippet) (2026-03-31)
7. S7 KUKA inputs file, companies/kuka/inputs.md (internal, 2026-11-29)
8. S8 hannover.de, HANNOVER MESSE 2027, https://www.hannover.de/Wirtschaft-Wissenschaft/Messen-Kongresse/Top-Messen/Hannover-Messe-2027 (undated, accessed 2026-11-29)
9. S9 Automationspraxis media kit, https://www.automationspraxis.de/mediadaten, redirected to https://automationspraxis.industrie.de/mediadaten, which returned 404 (undated, accessed 2026-11-29)
10. S10 Pettauer, European LinkedIn Advertising Benchmarks 2025-2026, https://pettauer.net/de/linkedin-ads-benchmarks-europa-2025-2026/ (article 2026-02-01, graphic compiled 2026-01, accessed 2026-11-29)
11. S11 FANUC Europe, H-Frame positioner launch, https://www.fanuc.eu/eu-en/news/launch-fanucs-h-frame-positioner-simplifies-specification-automated-arc-welding-systems (posted 2026-02-26, accessed 2026-11-29)
12. S12 06-strategy.json, runs/example-kuka-linear-units (internal, 2026-11-29; budget arithmetic and decisions)
13. S13 learnings.md, checkpoint 2 notes (internal, 2026-11-29)
14. S14 02-content.json, runs/example-kuka-linear-units (internal, 2026-11-29; content gaps and unmeasured channels)
15. S15 04-market.json, runs/example-kuka-linear-units (internal, 2026-11-29; channels, calendar, trade media)
