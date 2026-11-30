# Step 7: Copy

- Agent: copywriter
- Run folder: runs/example-kuka-linear-units
- Written: 2026-11-29 (round 2, checkpoint 3 edits; round 1 archived in raw/)
- Status: complete
- Company / product / mode: kuka / robot-periphery / paid
- Round: 2 (user edits at checkpoint 3, approve with changes; only those edits applied)
- Language: German, formal "Sie". No second market language (inputs §5), so no market version. The commentary is in English; the copy is German.

## Summary

- **Test variable: the hook (unchanged).** A = reach (P5: up to four robots on one linear unit). B = payload classes (P1, now in KUKA's own sentence: "KUKA bietet Zusatzmodule für alle Traglastklassen"). Image, headline, CTA, landing page and audience are the same for A and B.
- **German brochure assumed (checkpoint 3, to confirm with KUKA).** The English label is gone everywhere. KUKA's page lists only "KUKA Linear units EN - pdf, 1,1 MB", so this rests on the user's assumption; if KUKA has no German version, round 1's English label comes back.
- **LinkedIn single image ads** (about €21,500): intro 117 (A) and 111 (B), headline 53, description 65 characters. All within LinkedIn's recommended limits.
- **Google Search RSA** (about €4,000): two RSAs that differ only in pinned headline 1 (30/30). 9 shared headlines (≤30) and 4 descriptions (≤90; D4 is now the short version, 62).
- **Landing page:** one button ("Broschüre als PDF laden"). "Kein Formular / ungated" is an assumption to confirm. The consultation is a plain text link, the MQL path. The unsourced follow-up sentence is cut.
- **Automationspraxis article:** the headline, teaser and newsletter line promise only what P1, P2 and P5 support. Use only if Konradin confirms views per article.
- **Left out:** CAD, "kostenlos", competitor names, P6, "7. Achse" in ad text, outcome claims.

## Idea bank

`companies/kuka/ideas.md` has no idea lines yet (KUKA's first run). I considered no banked hooks.

## Test variable and hypothesis

- **Variable:** the hook. On LinkedIn it is the first sentence of the intro text; on Google it is the pinned headline 1. Everything else is identical.
- **Form kept equal:** both hooks follow "<…> für Ihren KUKA-Roboter: <Beleg aus dem Markenfile>." They are 84 (A) and 78 (B) characters on LinkedIn, 30 and 30 on Google.
- **Hypothesis (can lose):** among DACH production and automation engineers, variant A (reach, P5) gets a **lower cost per new visitor** than variant B (all payload classes, P1) on LinkedIn and on Google Search, each judged within its own channel. Ties go to the higher CTR. No effect size is set because there is no baseline. If A costs the same as B or more, the concrete "four robots" number does not pull more visitors than the range message, and the hook for the growth run should move to payload classes.
- **Winning metric, set before launch:** cost per new visitor from UTM-tagged sessions (`utm_content` per variant) plus platform spend. CTR breaks ties. Google's slice is small, so a Google winner may not be clear (06-strategy §11).

## Variant A: reach (LinkedIn single image ad)

| Field | Text | Characters (limit) |
|---|---|---|
| Intro text | Mehr Reichweite für Ihren KUKA-Roboter: bis zu vier Roboter auf einer Lineareinheit. Jetzt Lineareinheiten entdecken. | 117 (150 recommended, 600 max) |
| Headline | KUKA Lineareinheiten: Übersicht und Broschüre als PDF | 53 (70 recommended) |
| Description | Wir beraten Sie gerne bei der Auswahl des richtigen Zusatzmoduls. | 65 (100 recommended) |
| CTA button (LinkedIn preset) | Mehr erfahren | preset |
| Image | [VISUAL 1] (same as B) | |
| Destination | German linear-units page with UTM `utm_content=hook_a_reichweite` | |

## Variant B: payload classes (LinkedIn single image ad)

| Field | Text | Characters (limit) |
|---|---|---|
| Intro text | Zusatzmodule für Ihren KUKA-Roboter: KUKA bietet sie für alle Traglastklassen. Jetzt Lineareinheiten entdecken. | 111 (150 recommended, 600 max) |
| Headline | KUKA Lineareinheiten: Übersicht und Broschüre als PDF | 53 (70 recommended) |
| Description | Wir beraten Sie gerne bei der Auswahl des richtigen Zusatzmoduls. | 65 (100 recommended) |
| CTA button (LinkedIn preset) | Mehr erfahren | preset |
| Image | [VISUAL 1] (same as A) | |
| Destination | German linear-units page with UTM `utm_content=hook_b_traglast` | |

Note on B: the hook now repeats P1 ("KUKA bietet Zusatzmodule für alle Traglastklassen") and drops "passende Erweiterung". The brand file has no KUKA statement that a module fits every robot; "Fits any robot size" is the brand auditor's grouping. The claim stays at module level.

## Google Search: responsive search ads (linear-unit terms)

One ad group, "Lineareinheiten Roboter", with two RSAs. They are identical except for the pinned headline 1. Only position 1 is pinned.

**Pinned headline 1 (the A/B variable)**

| RSA | Headline 1 (pinned to position 1) | Characters (30) | Matches |
|---|---|---|---|
| A | Bis 4 Roboter je Lineareinheit | 30 | LinkedIn hook A (P5) |
| B | Module für jede Traglastklasse | 30 | LinkedIn hook B (P1) |

**Shared headlines (unpinned, angle-neutral)**

| # | Headline | Characters (30) | Type |
|---|---|---|---|
| H2 | KUKA Lineareinheiten | 20 | keyword |
| H3 | Linearachse für KUKA-Roboter | 28 | keyword (buyer term) |
| H4 | Roboter-Verfahrachse von KUKA | 29 | keyword (buyer term) |
| H5 | Zusatzmodule für KUKA-Roboter | 29 | category (P1) |
| H6 | Lineareinheiten im Überblick | 28 | benefit |
| H7 | Broschüre als PDF | 17 | offer (round 2: German brochure assumed) |
| H8 | Beratung zur Modulauswahl | 25 | offer (P2) |
| H9 | Lineareinheiten entdecken | 25 | CTA |
| H10 | Broschüre ansehen | 17 | CTA (round 2: German brochure assumed) |

**Shared descriptions**

| # | Description | Characters (90) |
|---|---|---|
| D1 | KUKA Lineareinheiten als Zusatzmodul für Ihren KUKA-Roboter. | 60 |
| D2 | Wir beraten Sie gerne bei der Auswahl des richtigen Zusatzmoduls für Ihren Roboter. | 83 |
| D3 | Zusatzmodule für Vollautomation und Mensch-Roboter-Kollaboration. Jetzt entdecken. | 82 |
| D4 | Sehen Sie sich die KUKA Lineareinheiten an. Broschüre als PDF. | 62 (round 2: short version, checkpoint 3) |

**Display path:** kuka.com / `Lineareinheiten` (15 of 15) / `Broschüre` (9 of 15)

**Keywords (phrase match, DE/AT/CH, German):**
"linearachse roboter", "roboter linearachse", "7. achse roboter", "roboter siebte achse", "roboter verfahrachse", "lineareinheit roboter", "kuka lineareinheit", "kuka linearachse", "robot 7th axis" (English technical term searched in DE, 04-F2)

**Negative keywords (starting list):** gebraucht, selber bauen, diy, 3d drucker, cnc fräse, schrittmotor, arduino, job, stellenangebot, ausbildung

"7. Achse" stays in keywords only: buyers type it (04-F2), but KUKA's pages say only "a further axis" (brand.md, Inconsistencies).

## Landing page: German linear-units page

New hero and benefit copy, **to create** on the existing page. Both A and B land here.

- **Headline:** Mehr Reichweite für Ihren KUKA-Roboter
- **Subheadline:** Bis zu vier Roboter lassen sich auf einer einzigen Lineareinheit betreiben. Dazu bietet KUKA Zusatzmodule für alle Traglastklassen. (P5, P1)
- **Problem:** Ihre Roboterzelle braucht mehr Arbeitsweg, als der Roboter allein abdeckt?
- **Outcome:** Eine KUKA Lineareinheit ergänzt Ihren Roboter um eine weitere Achse. (S2: "a further axis")
- **Three benefit lines:**
  1. Bis zu vier Roboter auf einer Lineareinheit (P5)
  2. Zusatzmodule für alle Traglastklassen, für Vollautomation und Mensch-Roboter-Kollaboration (P1)
  3. Beratung bei der Auswahl des richtigen Zusatzmoduls für Ihren Roboter (P2)
- **Proof line:** Baureihen KL 100, KL 250-3, KL 4000 und KL 5000 (S2). No specs from P6.
- **Offer:** Broschüre Lineareinheiten als PDF. (Assumption, checkpoint 3: a German version exists; to confirm with KUKA. The 1,1 MB size belongs to the EN file, so it is dropped.)
- **CTA button (the only button on the page):** **Broschüre als PDF laden**
- **What happens after the click (assumption: kein Formular / ungated, to confirm with KUKA):** Die Broschüre öffnet sich direkt als PDF. Sie müssen dafür kein Formular ausfüllen. This rests on the checkpoint 2 note that the brochure stays ungated; the page does not say whether it is gated. Cut "kein Formular" if KUKA gates it.
- **Consultation (plain text link, not a button):** "Wir beraten Sie gerne bei der Auswahl des richtigen Zusatzmoduls für Ihren Roboter. [Beratung anfragen]", where "Beratung anfragen" is an inline text link to the existing consultation form (P2). This is the MQL path.
- **Consultation form fields (minimal):** Name, Unternehmen, Geschäftliche E-Mail, Land, Ihre Anfrage (optional)
- **What happens after the form:** Vielen Dank für Ihre Anfrage. [NEED: KUKA's confirmed follow-up text. There is no promise about a reply or its timing until KUKA confirms one.]
- **GDPR consent line** (checkbox, not ticked in advance): Ich bin einverstanden, dass KUKA meine Angaben zur Bearbeitung meiner Anfrage verarbeitet. Die Einwilligung kann ich jederzeit widerrufen. Details in der Datenschutzerklärung [PRIVACY_URL]. [NEED: privacy URL and legal review (GDPR, UWG, Swiss UWG). KUKA's existing form text takes precedence if it already complies.]
- **Not on the page:** CAD downloads, prices, delivery times, comparisons with competitors.

## Automationspraxis sponsored article: headline and teaser

**Book only if Konradin confirms views per article** (checkpoint 2). The publisher adds the label "Anzeige" or "Sponsored" (UWG). [NEED: confirm how Konradin labels it.]

- **Headline:** Mehr Reichweite in der Roboterzelle: Lineareinheiten für KUKA-Roboter
- **Teaser** (238 characters): Begrenzt die Reichweite des Roboters Ihre Zelle, kann eine Lineareinheit eine weitere Achse ergänzen. Bis zu vier Roboter lassen sich auf einer KUKA Lineareinheit betreiben. Bei der Auswahl des richtigen Zusatzmoduls berät KUKA Sie gerne.
- **Newsletter teaser line:** Lineareinheit für die Roboterzelle: bis zu vier Roboter auf einer Einheit
- **Link:** the German linear-units page with UTM `utm_source=automationspraxis`
- Not found: [NEED: KUKA to supply the facts for the article body. Until then the copy makes no promise about what the article covers, and no claim beyond P1, P2 and P5.]

## CTA buttons

- **Main CTA, matched to awareness (a new visitor to the linear-units page):** **Lineareinheiten entdecken**. It appears in the LinkedIn intro text and as RSA headline H9.
  - Option 2: Lineareinheiten ansehen
  - Option 3: Zu den Lineareinheiten
- **LinkedIn button:** preset **Mehr erfahren**, because the destination is the page. [NEED: check the German preset labels in Campaign Manager.]
- **On the landing page:** one button, "Broschüre als PDF laden". The consultation is a text link.

## UTM scheme (no GA4)

Base: `<DE-Lineareinheiten-URL>?utm_source=<source>&utm_medium=<medium>&utm_campaign=kuka_lineareinheiten_awareness_dach_2027&utm_content=<variant>`. Values are lowercase with no umlauts.

| Channel | utm_source | utm_medium | utm_content | utm_term |
|---|---|---|---|---|
| LinkedIn A | linkedin | paid_social | hook_a_reichweite | none |
| LinkedIn B | linkedin | paid_social | hook_b_traglast | none |
| Google RSA A | google | cpc | hook_a_reichweite | {keyword} (ValueTrack) |
| Google RSA B | google | cpc | hook_b_traglast | {keyword} (ValueTrack) |
| Automationspraxis article | automationspraxis | sponsored_article | artikel | none |
| Automationspraxis newsletter teaser | automationspraxis | newsletter | newsletter_teaser | none |

- If LinkedIn is split into campaigns per country, add `_de`, `_at` or `_ch` to `utm_campaign`.
- Not found: [NEED: which tool reads the UTMs and reports first-time visitors. Cookie consent lowers the count.]
- Not found: [NEED: the German linear-units URL. The brand file has only the en-de path.]

## Visual placeholders

- **[VISUAL 1: LinkedIn single image, the same for A and B. A KUKA linear unit with one mounted KUKA robot in a production cell, from KUKA's own product photos. Text on the image: "KUKA Lineareinheiten" only. One robot, so the image does not favour hook A. JPG/PNG, 1200 × 627 px (1.91:1), plus 1080 × 1080 px (1:1).]**
- **[VISUAL 2: landing page hero. Same motif, wide, about 1920 × 800 px, with space on the left for the headline.]**
- **[VISUAL 3: Automationspraxis lead image, a KUKA linear unit in a cell, about 1200 × 675 px (16:9). [NEED: Konradin's image spec.]]**
- Google RSA: text only.
- Not found: [NEED: image rights and approval for KUKA product photos.]

## Claim map

| # | Claim | Location | Source |
|---|---|---|---|
| 1 | Bis zu vier Roboter auf einer Lineareinheit | A intro, Google A H1, landing sub and benefit 1, article teaser, newsletter line | P5 ("Up to four robots can be operated on a single linear unit.") |
| 2 | Mehr Reichweite (for the robot, through linear units) | A intro, landing headline, article headline | brand.md core message (the brand auditor's grouping), resting on P5 and S2 "a further axis" |
| 3 | KUKA bietet Zusatzmodule für alle Traglastklassen | B intro, Google B H1 ("jede Traglastklasse"), landing sub and benefit 2 | P1 |
| 4 | Zusatzmodule / Lineareinheiten für KUKA-Roboter | B intro, H5, D1, H3, article headline | P1 ("Additional modules for KUKA robots") |
| 5 | für Vollautomation und Mensch-Roboter-Kollaboration | D3, landing benefit 2 | P1 |
| 6 | Wir beraten Sie gerne bei der Auswahl des richtigen Zusatzmoduls | A and B description, D2, H8, landing benefit 3 and consultation link, article teaser | P2 |
| 7 | Broschüre als PDF (German version) | A and B headline, H7, H10, D4, landing offer and button | assumption (checkpoint 3, user): a German brochure exists, to confirm with KUKA. S2 lists only "KUKA Linear units EN - pdf, 1,1 MB" |
| 8 | Kein Formular / ungated, direkt als PDF | landing "after the click" | assumption (checkpoint 2, kept at checkpoint 3), to confirm with KUKA |
| 9 | weitere Achse | landing outcome, article teaser | S2 ("a further axis") |
| 10 | Baureihen KL 100, KL 250-3, KL 4000, KL 5000 | landing proof line | S2 |
| 11 | Linearachse, Verfahrachse, 7. Achse (search terms) | H3, H4, keywords | buyer terms 04-F2 (S5); not a product claim |

Removed in round 1: "passende Erweiterung" (B intro), "passende Lineareinheit" (article headline), "KUKA meldet sich zu Ihrer Anfrage" (after the form), "Der Beitrag zeigt, welche Fragen …" (article teaser), "Worauf es bei der Auswahl ankommt" (newsletter line).

Not used: P6 (still unclear in brand.md, although 07-verify found it on the live page; the brand auditor should update the status first), P11, P12, the inferred USP "from the robot maker", outcome claims, CAD, "kostenlos", competitor names.

## Changes after verifier

### Round 2: checkpoint 3 edits (source: checkpoint 3, user approved with changes)

| Edit | Fix in round 2 |
|---|---|
| 1. German brochure assumed | "(Englisch)", "englischsprachig" and "Englische Broschüre" removed. LinkedIn headline "KUKA Lineareinheiten: Übersicht und Broschüre als PDF" (53/70); H7 "Broschüre als PDF" (17/30); H10 "Broschüre ansehen" (17/30); landing offer "Broschüre Lineareinheiten als PDF" (EN file size dropped); button "Broschüre als PDF laden". Assumption listed under Gaps, to confirm with KUKA. |
| 2. Shorter D4 | "Sehen Sie sich die KUKA Lineareinheiten an. Broschüre als PDF." (62/90) |
| 3. Ungated label | "Kein Formular / ungated" labelled as an assumption to confirm, in the landing page, claim map and Gaps. |
| 4. Open items | Privacy link, Konradin article label, LinkedIn job-title targeting and KUKA's post-form text listed as "to confirm" under Gaps. |

Everything else is unchanged from round 1.

### Round 1: verifier findings (07-verify.json)

| 07-verify finding | Result | Fix in round 1 |
|---|---|---|
| Brochure labelled as German (07v-F1) | fail | "(Englisch)" in the LinkedIn headline (64/70) and landing button; "Englische Broschüre" in H7 (27/30) and H10 (27/30); "englische Broschüre" in D4 (89/90); "englischsprachig" in the landing offer. |
| "Nach dem Absenden meldet sich KUKA zu Ihrer Anfrage." | fail | Cut. After the form there is only "Vielen Dank für Ihre Anfrage." plus [NEED: KUKA follow-up]. |
| hook_why "KUKA's own line message" | fail | Now reads "The brand file's core message for the line is …". |
| hook_why "Engineers who plan robot cells meet the robot's reach first" | fail | Dropped. The test is stated as a hypothesis (A vs B on cost per new visitor). |
| Landing page has two CTAs (07v-F4) | fail (rule) | One button (brochure). The consultation is a plain inline text link. cta_why updated to match. |
| Misleading-claim rule (UWG) | fail (rule) | Fixed by the two rows above (English label, follow-up sentence cut). |
| Hook B "passende Erweiterung" | unknown | The brand file has no KUKA fit statement, so B now repeats P1: "Zusatzmodule für Ihren KUKA-Roboter: KUKA bietet sie für alle Traglastklassen." The article headline drops "passende" and now reads "Lineareinheiten für KUKA-Roboter". |
| Article teaser "Der Beitrag zeigt …" | unknown | Replaced with the P2 advice line. The newsletter line now uses P5 instead of promising selection criteria. |
| Ungated brochure; cta_why "reason to stay" | unknown | Kept, labelled as an assumption to confirm on the live page. |
| Consent privacy link | unknown (rule) | Placeholder [PRIVACY_URL], marked for legal review. |
| 06 message_why, 06 channel_why | fail / unknown | Strategist fields, not copy. 06-strategy.json already uses the brand-file wording for message_why; channel_why is left to the strategist. |
| Article label (Konradin), LinkedIn job-title targeting | unknown | Outside the copy; still listed as [NEED]. |

Kept as they passed: the hook as test variable, the hook A text, Google H1 A and B, the shared keyword headlines, D1 to D3, the landing headline, subheadline, benefits and proof line, the keywords and the UTM scheme.

## Gaps

**To confirm (assumptions):**
- A German linear-units brochure exists (checkpoint 3). KUKA lists only the EN file; without a German version, round 1's English label returns (UWG).
- The brochure opens without a form, kein Formular / ungated (checkpoint 2).

**To confirm (open items):**
- Privacy link [PRIVACY_URL] and legal review of the consent line (GDPR, UWG, Swiss UWG).
- The advertising label for the Automationspraxis article, with Konradin.
- LinkedIn job-title targeting (strategist).
- KUKA's text after the consultation form.

**Other:**
- Not found: [NEED: the German linear-units page URL, for the final URLs and the UTMs.]
- Not found: [NEED: which analytics tool reads the UTMs and counts new visitors (no GA4).]
- Not found: [NEED: German LinkedIn CTA preset labels, checked in Campaign Manager.]
- Not found: [NEED: facts from KUKA for the article body; Konradin views per article; Konradin image spec.]
- Not found: [NEED: rights for the product photos in VISUAL 1 to 3.]
- From public Google search data. Connect Google Ads Keyword Planner API for more depth.
- New asset **to create:** the hero and benefit copy on the existing German linear-units page.
- For the brand auditor: 07-verify re-read P1, P2, P5 and P6 on live pages, and they match. P6 can move to current in brand.md.
- The idea bank is empty; I considered no banked hooks.

## Sources

1. S1 KUKA brand file (companies/kuka/brand.md), internal, 2026-11-29, accessed 2026-11-29
2. S2 KUKA, Linear units, https://www.kuka.com/en-de/products/robot-systems/robot-periphery/linear-units, undated, accessed 2026-11-29
3. S3 KUKA, Robot periphery (en-de), https://www.kuka.com/en-de/products/robot-systems/robot-periphery, undated, accessed 2026-11-29
4. S4 KUKA, Roboterperipherie (de-de), https://www.kuka.com/de-de/produkte-leistungen/robotersysteme/roboterperipherie, undated, accessed 2026-11-29
5. S5 Google autocomplete, hl=de gl=de, https://suggestqueries.google.com/complete/search?client=firefox&hl=de&gl=de&q=linearachse%20roboter, undated, accessed 2026-11-29
6. S6 Konradin Industrie, Content Marketing 2026 (snippet), https://media.industrie.de/wp-content/uploads/Content-Marketing-2026_EN_Konradin-Industrie.pdf, 2026-03-31, accessed 2026-11-29
7. S7 KUKA inputs file (companies/kuka/inputs.md, §5 and §6), internal, 2026-11-29, accessed 2026-11-29
8. S8 07-verify.json and 07-verify.md (runs/example-kuka-linear-units), internal, 2026-11-29, accessed 2026-11-29
