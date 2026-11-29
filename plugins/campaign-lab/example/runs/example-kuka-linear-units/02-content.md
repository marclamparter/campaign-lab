# 02 Content analysis: KUKA Robot periphery, DACH

- Step: 02-content, agent: content analyst, run: runs/example-kuka-linear-units
- Written: 2026-11-29, status: **partial**
- Mode: paid, region DACH (wins over inputs §5), company kuka, product robot-periphery

## Summary

- **Shared channels (LinkedIn, YouTube, X) were not measured.** Chrome read-only: every LinkedIn company URL tried (kuka, kuka-ag, schunk) redirected to "This LinkedIn Page isn't available"; the YouTube channel page returned no text [S21]. Links for a manual check are in Gaps. X was not tried (no login, same block expected).
- **Scores are lower bounds from owned, earned and GitHub only.** A competitor with no score has "none dated found [2026-11-29]", not zero effort. Never compare these totals as full PESO totals. Engagement, pickup and cadence are proxies.
- **Scored:** Schunk 10.49 (GitHub-led), KUKA 3.44 (baseline, company-level magazine only), igus 1.33, FANUC 0.32, Güdel 0.28. ABB 0.36 and Yaskawa 0.36 were added in a gap-fill pass (company-level dated releases, 12-month window, no periphery item). Six others stay unscored (Rollon, Cloos, Murrplastik, Tsubaki Kabelschlepp, Zimmer Group, Schmalz: no dated owned or earned piece readable; Cloos and Schmalz show paid signals only).
- **KUKA periphery baseline: no dated periphery content found** in 90 days or 12 months. The KL 100 page has no downloads, CAD or configurator [S4]. Its only dated owned output is company-level (iiMagazine), which spiked in the last 30 days (3 vs 1.3 per month) on Physical AI and a podcast, not periphery [S3].
- **Most active in DACH-relevant periphery:** igus in dress packs (two robotics releases May and July 2026 [S6, S7]); FANUC in positioners (H-frame launch 2026-02-26 [S5]); Schunk in grippers (GitHub, MCP server, ROS 2 [S1]).
- **Community:** only Schunk has an active official GitHub. KUKA has no official org verified; Hugging Face has no official presence for any competitor.

## Activity score table (by segment)

Score = log2(1+V) × Q + T. V = original pieces per month (90 days for owned and GitHub, 12 months for earned). Q = mean of depth, proof, format, relevance, response. "Response" is 1 where engagement was not readable (so Q is conservative). Shared: not measured for all. n/s = not scored.

### Segment: Robot tracks and linear units (7th axis)

| Competitor | Owned | Earned (12 m) | Community | Shared | Total | Spike |
|---|---|---|---|---|---|---|
| Güdel | n/s (newsroom 404) | 0.28 | none: org has 0 public repos [S13] | not measured | 0.28 | no |
| ABB (also positioners) | 0.36 (12 m, company level) [S23] | none dated found | not checked | not measured | 0.36 | no |
| Rollon | n/s | none dated found (trade items undated) [S18] | not checked | not measured | n/s | |
| igus (also dress packs) | 1.33 | none dated found | not relevant [S12] | not measured | 1.33 | no |

### Segment: Robot positioners

| Competitor | Owned | Earned (12 m) | Community | Shared | Total | Spike |
|---|---|---|---|---|---|---|
| Yaskawa | 0.36 (12 m, company level) [S24] | none dated found | not checked | not measured | 0.36 | no |
| FANUC | 0 in 90 d (1 launch in 12 m: 2026-02-26) | 0.32 | not checked | not measured | 0.32 | no |
| ABB (see tracks) | n/s | none dated found | not checked | not measured | n/s | |
| Cloos | n/s | none dated found; one sponsored piece 2026-04 (paid signal, see step 3) [S19] | not checked | not measured | n/s | |

### Segment: Robot energy supply and dress packs

| Competitor | Owned | Earned (12 m) | Community | Shared | Total | Spike |
|---|---|---|---|---|---|---|
| igus (see tracks) | 1.33 | none dated found | not relevant | not measured | 1.33 | no |
| Murrplastik | n/s | none found | org created 2026-05-14, 0 repos, ownership unverified [S13] | not measured | n/s | |
| Tsubaki Kabelschlepp | n/s | none dated found (Robotrax items undated) [S17] | not checked | not measured | n/s | |

### Segment: End effectors and grippers

| Competitor | Owned | Earned (12 m) | Community | Shared | Total | Spike |
|---|---|---|---|---|---|---|
| Schunk | 3.40 | 0.49 | 6.60 | not measured | 10.49 | no |
| Zimmer Group | n/s (site 403) | none dated found [S20] | not checked | not measured | n/s | |
| Schmalz | n/s | none dated found [S20]; 2 paid advertorials 2026-05-20 and 2026-07-01 (paid signal, step 3) [S25] | no official org verified | not measured | n/s | |

### Baseline: KUKA (company level; periphery-specific = no dated pieces)

| Channel | V | Q (depth/proof/format/relevance/response) | T | Score | Spike |
|---|---|---|---|---|---|
| Owned: iiMagazine (company level, 4 in 90 d, 3 in 30 d) | 1.33/month | 2.0 (3/2/3/1/1) | +1 | 3.44 | yes: 2.25× average, Physical AI and podcast season 2, not periphery |
| Owned: periphery pages | 0 dated | n/a | 0 | n/s | |
| Earned: periphery, 12 m | 0 found | n/a | 0 | none found | |
| Community: GitHub, Hugging Face | none official | | | none | |
| Shared | not measured | | | | |

## Per-competitor PESO findings

IDs refer to the evidence file. Labels: observed, inferred, proxy.

- **02-F1 KUKA owned (observed, proxy for cadence).** iiMagazine lists 4 articles from 2026-08-30 to 2026-11-29 (16 Sep, 3 Nov, 4 Nov, 18 Nov), 12 since April; none on periphery [S3]. Quote: "Past. Present. Robot.: KUKA's award-winning podcast is back for Season 2".
- **02-F2 KUKA periphery page (observed).** KL 100 page: short spec table, one video, no downloads, CAD, configurator, case study or date [S4]. Quote: "The KR AGILUS on the KUKA linear unit KL 100 in action."
- **02-F3 KUKA earned (observed, search-limited).** A German search for periphery news returned only undated product pages and non-periphery 2026 news (KR AGILUS ultra, February 2026) [S22]. "None found 2026-11-29" for periphery.
- **02-F4 Schunk owned (observed).** News list shows 5 items in 90 days (Sep to Nov 2026) and 2 in November [S2]. Topics: humanoid hands, Bosch cooperation, vise automation, SPS direct axes. Proof is thin (cooperations, no customer numbers).
- **02-F5 Schunk GitHub (observed).** 18 repositories; 7 pushed in the last 90 days, 3 in the last 30. Top: SVH ROS driver 22 stars, 3 forks; gripper ROS 2 driver 14 stars, 11 forks; an MCP server for grippers pushed 2026-11-17 [S1]. Quote: "MCP server for controlling EGU, EGK, and EZU grippers".
- **02-F6 Schunk earned (observed via search, snippet).** Spin-off renamed Tactilia Robotics, 2026-11-18, covered by produktion.de and ingenieur.de [S9]. Mostly press-release pickup.
- **02-F7 Hugging Face (observed).** No official Schunk or KUKA account found. Third-party models and datasets mention Schunk grippers (up to 59 downloads) or KUKA stacking (up to 5), all 2022 to 2026 [S14, S15].
- **02-F8 igus (observed).** Press release 2026-05-06, self-supporting twisterchain, 600° rotation; it names KUKA KR AGILUS as an example robot [S6]. Quote: "Expensive guide troughs and complicated alignments are superfluous". Also a DeviceNet robot cable release 2026-07-30 and an IMTS 2026 triflex promotion [S7]. Owned depth: configurator, CAD, free samples (from step 1).
- **02-F9 igus press listing (observed).** press.igus.eu showed only 4 items, none of the May or July releases, so listings undercount [S10]. Treat igus owned volume as a lower bound.
- **02-F10 igus GitHub (observed).** igusdev has 6 repos (API client, GitHub actions, a CAD CLI), 2 stars at most, none robotics [S12]. Not a developer channel for periphery.
- **02-F11 FANUC (observed).** H-frame positioner launch posted 2026-02-26 on FANUC Europe; 500 and 1,500 kg versions [S5]. Quote: "End users and system integrators no longer need to source a third-party positioner." Pickup on a German-language platform 2026-04-11 (from step 1, S16).
- **02-F12 Güdel (snippet, unverified).** Business Wire release dated 2026-06-08 for Automate 2026 (US fair): grinding with a FANUC robot on vertical and floor motion [S8]. Page fetch returned 403; date and content are from the search result. The org on GitHub has 0 repos [S13].
- **02-F13 Others (not found).** No dated 2026 item readable for Yaskawa, ABB, Rollon, Cloos, Murrplastik, Tsubaki Kabelschlepp, Zimmer Group, Schmalz; their trade-media hits are undated [S17 to S20]. Not observed is not absent.
- **02-F17 ABB (observed via search result; page fetches timed out).** Dated company-level releases: 2026-05-05 PickMaster Lite (picking software) and 2026-03-16 automotive automation survey; none on positioners, tracks or dress packs [S23]. Two dated items in 12 months gives V 0.167/month; Q 1.6 (2/2/2/1/1); score 0.36. Other 2026 ABB releases (PoWa cobots, AI Robot Trainer, iF award) could not be dated and are not counted. Lower bound, owned 12-month window used because no dated item fell in the 90 days.
- **02-F18 Yaskawa (observed via snippets, date inconsistency).** Heavy-payload GP215L/GP400L/GP700 listed as new product 2026-06-10; HC35 cobot page shows 2026-07-21 as release date but 2026-05-11 as sale date, so counted as one uncertain item [S24]. Same scoring as ABB: 0.36. Nothing on positioners.
- **02-F19 Schmalz (observed, paid).** ingenieur.de advertorials marked "Anzeige", 2026-07-01 (gripping and motion for robots) and 2026-05-20 (finger gripper); paid, not earned, so Schmalz stays unscored [S25]. GitHub name matches (SchmalzHaus, schmalzgroup and others) are unverified, not an official org.
- **02-F20 Tsubaki Kabelschlepp, Rollon, Zimmer Group (not found).** Robotrax items are undated or from SPS 2025 [S26]; Rollon seventh-axis trade items are from 2016-era coverage [S27]; Zimmer's newest dated material is the Neuheiten 2025 PDF [S27]. A Tsubaki LinkedIn snippet dated 2026-10-07 is a European reorganisation notice, not content. Unscored.
- **02-F16 Cloos (observed, paid).** A produktion.de piece in April 2026 is sponsored material, so a paid signal for step 3, not earned [S19].

## Community and developer

| Company | GitHub | Hugging Face |
|---|---|---|
| KUKA | No official org verified. Name matches are community projects (OpenKuka, lbr-stack, kuka-isir) [S11] | none official [S15] |
| Schunk | SCHUNK-SE-Co-KG: 18 repos, updated 2026-11-29; ROS 1/2 drivers, MCP server [S1] | none official; third-party datasets [S14] |
| igus | igusdev: 6 repos, not robotics [S12] | not checked |
| Güdel | Gudel-AG: 0 public repos (created 2024-01-10) [S13] | not checked |
| Murrplastik | org created 2026-05-14, 0 repos, ownership not verified [S13] | not checked |
| Others | not checked | not checked |

"None found" is a finding: in tracks, positioners and dress packs no competitor has a developer presence, so GitHub is not a contested channel for periphery. Grippers are the exception.

## Content gaps (observations, per segment)

- **Tracks and linear units:** no competitor had a dated DACH-language piece in the window; Güdel's 2026 coverage is US-fair driven [S8]. KUKA's KL page has no CAD, download or configurator [S4]. Opening: application and selection content in German (payload, travel, robot type), where igus sells a configurator-led 7th axis for cobots.
- **Positioners:** FANUC states a one-source welding message with dated launch [S5]; Yaskawa and ABB have no dated item. KUKA has nothing dated on positioners.
- **Energy supply and dress packs:** igus is the only active voice, with releases, CAD and samples [S6, S7]. KUKA's energy supply page shows no equivalent content (observed in step 1). Opening: service and exchange proof (the brand file's 10-minute package exchange) as video or how-to.
- **Grippers:** Schunk leads on developer content [S1]; Zimmer and Schmalz have none found. KUKA's periphery page names no grippers, so KUKA is not present in this segment's content.
- Compared with KUKA's owned output (brand file): its dated content is company-level (Physical AI, AMR, podcast) and not periphery.

## Changes since baseline

No earlier 02-content.json in runs/ was found. This run is the baseline (2026-11-29).

## Gaps

- MISSING: LinkedIn, YouTube and X for all 11 companies and KUKA (not measured). Manual links: https://www.linkedin.com/company/kuka/posts/ , https://www.youtube.com/@KUKARobotGroup/videos , plus the equivalent company pages for each competitor.
- MISSING: owned newsrooms for KUKA (press list renders client-side, 0 results), Güdel, Schmalz, Zimmer (404 or 403), Yaskawa, ABB (timeout). Guessed URLs were wasted fetches.
- MISSING: dated trade-media coverage in DACH outlets for most competitors; search results lacked dates. No `teardown.mjs hero` or `adoption` run: sitemap-growth for kuka.com returned no history, and star history needs a token.
- MISSING: engagement for every channel, so Response is 1 or 2 everywhere and Q is conservative.
- Several facts are search snippets (S8, S9, S17 to S20). No prompt-injection text seen.
- Gap-fill pass (8 searches, 6 fetches; 4 ABB fetches timed out): ABB, Yaskawa scored from search-result dates only; GitHub checked for Schmalz only, other rivals' orgs not checked (Bash blocked for API calls).
- ABB and igus are listed in two segments each; scored once.
- Caps: about 9 searches and 22 fetches used; turn budget the limit.

## Sources

See `02-content.json` sources S1 to S27 (all accessed 2026-11-29).
