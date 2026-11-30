# Step 7: Copy

- Agent: copywriter
- Run folder: runs/example-kuka-linear-units
- Written: 2026-11-29
- Status: complete
- Company / product / mode: kuka / robot-periphery / paid
- Round: 1 (no verifier findings yet)
- Language: German, formal "Sie". No second market language (inputs §5), so no market version. The commentary is in English; the copy is German.

## Summary

- **Test variable: the hook.** A = reach (P5: up to four robots on one linear unit). B = fit (P1: modules for all payload classes). Both hooks use the same sentence form, "<Nutzen> für Ihren KUKA-Roboter: <Beleg>." Image, headline, CTA, landing page and audience are the same for A and B.
- **LinkedIn single image ads** (about €21,500 after checkpoint 2): the intro text is 117 characters for A and 120 for B, the headline 53 and the description 65. Every field is inside LinkedIn's recommended limits.
- **Google Search RSA** (about €4,000) on linear-unit terms: two RSAs that differ only in the pinned headline 1, which matches the LinkedIn hook (A "Bis 4 Roboter je Lineareinheit", 30 characters; B "Module für jede Traglastklasse", 30 characters). They share 9 angle-neutral headlines and 4 descriptions. All headlines are 30 characters or fewer and all descriptions 90 or fewer.
- **Landing page** (the German linear-units page): it leads with P5, then P1 and P2. The main CTA is the ungated brochure PDF. The secondary CTA is the existing module-advice consultation, which is the MQL path.
- **Automationspraxis article:** a headline and teaser only, used only if Konradin confirms views per article. The article body needs facts from KUKA.
- **Left out:** CAD files (none on KUKA's pages), "kostenlos", competitor names, P6 (unclear), "7. Achse" in ad text (KUKA's pages say only "a further axis"), and any outcome or efficiency claim. A UTM scheme is given because GA4 is not connected.

## Idea bank

`companies/kuka/ideas.md` has no idea lines yet, because this is KUKA's first run. I considered no banked hooks.

## Test variable and hypothesis

- **Variable:** the hook. On LinkedIn it is the first sentence of the intro text; on Google it is the pinned headline 1. Everything else is identical.
- **Form kept equal:** both hooks follow "<Nutzen> für Ihren KUKA-Roboter: <Beleg aus dem Markenfile>." They are 84 and 87 characters long on LinkedIn and 30 and 30 on Google.
- **Hypothesis (can lose):** among DACH production and automation engineers, variant A (reach, P5) gets a **lower cost per new visitor** than variant B (fit, P1), on LinkedIn and on Google Search, each judged within its own channel. Ties go to the higher CTR. No size of effect is set because there is no baseline. If A's cost per new visitor is the same as B's or higher, the concrete "four robots" number does not pull more visitors than the range message, and the hook for the later growth run should move to fit.
- **Winning metric, set before launch:** cost per new visitor, measured from UTM-tagged sessions (per variant: `utm_content`) plus platform spend. CTR breaks ties. The volume caveat from 06-strategy §11 applies, and Google's slice is small, so a Google winner may not be clear.

## Variant A: reach (LinkedIn single image ad)

| Field | Text | Characters (limit) |
|---|---|---|
| Intro text | Mehr Reichweite für Ihren KUKA-Roboter: bis zu vier Roboter auf einer Lineareinheit. Jetzt Lineareinheiten entdecken. | 117 (150 recommended, 600 max) |
| Headline | KUKA Lineareinheiten: Übersicht und Broschüre als PDF | 53 (70 recommended) |
| Description | Wir beraten Sie gerne bei der Auswahl des richtigen Zusatzmoduls. | 65 (100 recommended) |
| CTA button (LinkedIn preset) | Mehr erfahren | preset |
| Image | [VISUAL 1] (same as B) | |
| Destination | German linear-units page with UTM `utm_content=hook_a_reichweite` | |

## Variant B: fit (LinkedIn single image ad)

| Field | Text | Characters (limit) |
|---|---|---|
| Intro text | Die passende Erweiterung für Ihren KUKA-Roboter: Zusatzmodule für alle Traglastklassen. Jetzt Lineareinheiten entdecken. | 120 (150 recommended, 600 max) |
| Headline | KUKA Lineareinheiten: Übersicht und Broschüre als PDF | 53 (70 recommended) |
| Description | Wir beraten Sie gerne bei der Auswahl des richtigen Zusatzmoduls. | 65 (100 recommended) |
| CTA button (LinkedIn preset) | Mehr erfahren | preset |
| Image | [VISUAL 1] (same as A) | |
| Destination | German linear-units page with UTM `utm_content=hook_b_traglast` | |

Note on B: the claim stays at module level ("Zusatzmodule für alle Traglastklassen", P1 verbatim). It does not say that the linear units themselves cover every payload class, because the brand file states that only for the module line as a whole.

## Google Search: responsive search ads (linear-unit terms)

One ad group, "Lineareinheiten Roboter", with two RSAs. They are identical except for the pinned headline 1. Only position 1 is pinned.

**Pinned headline 1 (the A/B variable)**

| RSA | Headline 1 (pinned to position 1) | Characters (30) | Matches |
|---|---|---|---|
| A | Bis 4 Roboter je Lineareinheit | 30 | LinkedIn hook A (P5) |
| B | Module für jede Traglastklasse | 30 | LinkedIn hook B (P1) |

**Shared headlines (unpinned, angle-neutral so that they do not blur the test)**

| # | Headline | Characters (30) | Type |
|---|---|---|---|
| H2 | KUKA Lineareinheiten | 20 | keyword |
| H3 | Linearachse für KUKA-Roboter | 28 | keyword (buyer term) |
| H4 | Roboter-Verfahrachse von KUKA | 29 | keyword (buyer term) |
| H5 | Zusatzmodule für KUKA-Roboter | 29 | category (P1) |
| H6 | Lineareinheiten im Überblick | 28 | benefit |
| H7 | Broschüre als PDF | 17 | offer |
| H8 | Beratung zur Modulauswahl | 25 | offer (P2) |
| H9 | Lineareinheiten entdecken | 25 | CTA |
| H10 | Jetzt Broschüre ansehen | 23 | CTA |

**Shared descriptions**

| # | Description | Characters (90) |
|---|---|---|
| D1 | KUKA Lineareinheiten als Zusatzmodul für Ihren KUKA-Roboter. | 60 |
| D2 | Wir beraten Sie gerne bei der Auswahl des richtigen Zusatzmoduls für Ihren Roboter. | 83 |
| D3 | Zusatzmodule für Vollautomation und Mensch-Roboter-Kollaboration. Jetzt entdecken. | 82 |
| D4 | Sehen Sie sich die KUKA Lineareinheiten an und laden Sie die Broschüre als PDF. | 79 |

**Display path:** kuka.com / `Lineareinheiten` (15 of 15) / `Broschüre` (9 of 15)

**Keywords (phrase match, DE/AT/CH, German):**
"linearachse roboter", "roboter linearachse", "7. achse roboter", "roboter siebte achse", "roboter verfahrachse", "lineareinheit roboter", "kuka lineareinheit", "kuka linearachse", "robot 7th axis" (English technical term searched in DE, 04-F2)

**Negative keywords (starting list):** gebraucht, selber bauen, diy, 3d drucker, cnc fräse, schrittmotor, arduino, job, stellenangebot, ausbildung

Why "7. Achse" appears in keywords only: buyers type it (04-F2), but KUKA's pages call it only "a further axis" (brand.md, Inconsistencies). Ad text uses KUKA's own term, "Lineareinheit".

## Landing page: German linear-units page

New hero and benefit copy, **to create** on the existing page. The page itself and the brochure exist (inputs §6). Both A and B land here. The page is the same for both variants, so it does not bias the click-level test.

- **Headline:** Mehr Reichweite für Ihren KUKA-Roboter
- **Subheadline:** Bis zu vier Roboter lassen sich auf einer einzigen Lineareinheit betreiben. Dazu bietet KUKA Zusatzmodule für alle Traglastklassen. (P5, P1)
- **Problem:** Ihre Roboterzelle braucht mehr Arbeitsweg, als der Roboter allein abdeckt?
- **Outcome:** Eine KUKA Lineareinheit ergänzt Ihren Roboter um eine weitere Achse. (brand.md, S2: "a further axis")
- **Three benefit lines:**
  1. Bis zu vier Roboter auf einer Lineareinheit (P5)
  2. Zusatzmodule für alle Traglastklassen, für Vollautomation und Mensch-Roboter-Kollaboration (P1)
  3. Beratung bei der Auswahl des richtigen Zusatzmoduls für Ihren Roboter (P2)
- **Proof line:** Baureihen KL 100, KL 250-3, KL 4000 und KL 5000 (brand.md product list, S2). No specs from P6.
- **Offer (main CTA):** Broschüre Lineareinheiten, PDF, 1,1 MB. Button: **Broschüre als PDF laden**. [NEED: a German version of the brochure; the page lists "KUKA Linear units EN - pdf". If only the English file exists, label the button "Broschüre als PDF laden (Englisch)".]
- **What happens after the click:** Die Broschüre öffnet sich direkt als PDF. Sie müssen dafür kein Formular ausfüllen. (Assumption from checkpoint 2: KUKA keeps the brochure ungated.)
- **Secondary CTA (MQL path):** Wir beraten Sie gerne bei der Auswahl des richtigen Zusatzmoduls für Ihren Roboter. Button: **Beratung anfragen** (the existing consultation form, P2)
- **What happens after the form:** Nach dem Absenden meldet sich KUKA zu Ihrer Anfrage. [NEED: KUKA's actual follow-up, with no response-time promise until KUKA confirms one.]
- **Form fields (minimal):** Name, Unternehmen, Geschäftliche E-Mail, Land, Ihre Anfrage (optional)
- **GDPR consent line** (checkbox, not ticked in advance): Ich bin einverstanden, dass KUKA meine Angaben zur Bearbeitung meiner Anfrage verarbeitet. Die Einwilligung kann ich jederzeit widerrufen. Details in der [Datenschutzerklärung]. [NEED: legal review and the privacy URL. KUKA's existing form text takes precedence if it already meets GDPR.]
- **Not on the page:** CAD downloads (none on KUKA's pages; checkpoint 2), prices, delivery times, comparisons with competitors.

## Automationspraxis sponsored article: headline and teaser

**Book only if Konradin confirms views per article** (checkpoint 2, 06-strategy booking rule). The publisher adds the label "Anzeige" or "Sponsored" (UWG: commercial content must be labelled). [NEED: confirm how Konradin labels it.]

- **Headline:** Mehr Reichweite in der Roboterzelle: So wählen Sie die passende Lineareinheit
- **Teaser** (242 characters): Begrenzt die Reichweite des Roboters Ihre Zelle, kann eine Lineareinheit eine weitere Achse ergänzen. Bis zu vier Roboter lassen sich auf einer KUKA Lineareinheit betreiben. Der Beitrag zeigt, welche Fragen Sie vor der Auswahl klären sollten.
- **Newsletter teaser line:** Lineareinheit für die Roboterzelle: Worauf es bei der Auswahl ankommt
- **Link:** the German linear-units page with UTM `utm_source=automationspraxis`
- Not found: [NEED: KUKA to supply the selection criteria and facts for the article body. The article makes no spec or outcome claim beyond P1, P2 and P5 until KUKA provides sources.]

## CTA buttons

- **Main CTA, matched to awareness (a new visitor to the linear-units page):** **Lineareinheiten entdecken**. It is used in the LinkedIn intro text and as RSA headline H9.
  - Option 2: Lineareinheiten ansehen
  - Option 3: Zu den Lineareinheiten
- **LinkedIn button:** LinkedIn only allows preset labels. I picked **Mehr erfahren** because the destination is the page. "Herunterladen" fits only if the ad links straight to the PDF, which would cut the page visit. [NEED: check the German preset labels in Campaign Manager.]
- **On the landing page:** Broschüre als PDF laden (main) and Beratung anfragen (secondary, MQL path). There is one main CTA per asset.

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
- New visitors are counted in whatever web analytics kuka.com runs, filtered on `utm_campaign`. [NEED: which tool reads the UTMs and whether it reports first-time visitors. Cookie consent lowers the count.]
- Not found: [NEED: the German linear-units URL. The brand file has only the en-de path, /en-de/products/robot-systems/robot-periphery/linear-units.]

## Visual placeholders

- **[VISUAL 1: LinkedIn single image, the same for A and B. It shows a KUKA linear unit with one mounted KUKA robot in a production cell, taken from KUKA's own product photos. Text on the image: "KUKA Lineareinheiten" only. It shows one robot, so the image does not favour hook A's "four robots". Format JPG/PNG, 1200 × 627 px (1.91:1), plus 1080 × 1080 px (1:1).]**
- **[VISUAL 2: landing page hero. The same motif as VISUAL 1, wide format, about 1920 × 800 px, with space on the left for the headline.]**
- **[VISUAL 3: Automationspraxis article lead image, a KUKA linear unit in a cell, about 1200 × 675 px (16:9). [NEED: Konradin's image spec.]]**
- Google RSA: text only; no image assets planned.
- Not found: [NEED: image rights and approval for KUKA product photos.]

## Claim map

| # | Claim | Location | Source |
|---|---|---|---|
| 1 | Bis zu vier Roboter auf einer Lineareinheit | A intro, Google A H1, landing sub and benefit 1, article teaser | P5 ("Up to four robots can be operated on a single linear unit.") |
| 2 | Mehr Reichweite (for the robot, through linear units) | A intro, landing headline, article headline | brand.md core message "more reach and axes with linear units" (P5) |
| 3 | Zusatzmodule für alle Traglastklassen | B intro, Google B H1 ("jede Traglastklasse"), landing sub and benefit 2 | P1 |
| 4 | "passende" Erweiterung für Ihren KUKA-Roboter | B intro | P1 ("Additional modules for KUKA robots"); brand.md core message "Fits any robot size" |
| 5 | für Vollautomation und Mensch-Roboter-Kollaboration | D3, landing benefit 2 | P1 |
| 6 | Zusatzmodule / Lineareinheiten für KUKA-Roboter | H5, D1, H3 | P1 |
| 7 | Wir beraten Sie gerne bei der Auswahl des richtigen Zusatzmoduls | A and B description, D2, H8, landing benefit 3 and secondary CTA | P2 |
| 8 | Broschüre als PDF (1,1 MB) | A and B headline, H7, H10, D4, landing offer | S2 / inputs §6 ("KUKA Linear units EN - pdf, 1,1 MB"); language [NEED] |
| 9 | Ohne Formular / direkt als PDF | landing "after the click" | assumption, checkpoint 2 (brochure ungated) |
| 10 | weitere Achse | landing outcome, article teaser | brand.md Inconsistencies, S2 ("a further axis") |
| 11 | Baureihen KL 100, KL 250-3, KL 4000, KL 5000 | landing proof line | brand.md product list, S2 |
| 12 | KUKA meldet sich zu Ihrer Anfrage | landing after form | P2 (consultation offered); follow-up [NEED] |
| 13 | Linearachse, Verfahrachse, 7. Achse (search terms) | H3, H4, keywords | buyer terms: 04-F2 (S5) and the checkpoint 2 brief; not a product claim |

Not used: P6 (unclear), P11 and P12 (unclear), the inferred USP "from the robot maker", outcome or efficiency claims, CAD, "kostenlos", and competitor names (UWG and Swiss UWG).

## Gaps

- Not found: [NEED: a German version of the linear-units brochure. Only "KUKA Linear units EN - pdf" is listed.]
- Not found: [NEED: the German linear-units page URL, used for the final URLs and the UTMs.]
- Not found: [NEED: KUKA must set the brochure ungated, as approved at checkpoint 2. Gating is "unknown" in inputs §6.]
- Not found: [NEED: which analytics tool reads the UTMs and counts new visitors, since GA4 is not connected.]
- Not found: [NEED: the German LinkedIn CTA preset labels, checked in Campaign Manager.]
- Not found: [NEED: legal review of the consent line, the privacy URL and the article label (UWG, Swiss UWG, GDPR).]
- Not found: [NEED: facts from KUKA for the article body; Konradin views per article before booking; Konradin's image spec.]
- Not found: [NEED: rights for the product photos in VISUAL 1 to 3.]
- From public Google search data. Connect Google Ads Keyword Planner API for more depth.
- New asset **to create:** the hero and benefit copy on the existing German linear-units page.
- The quotes in the brand file were read through a summarising fetch. Re-check P1, P2 and P5 on the live pages before launch (brand.md method note).
- The idea bank is empty (KUKA's first run); I considered no banked hooks.

## Sources

1. S1 KUKA brand file (companies/kuka/brand.md), internal, 2026-11-29, accessed 2026-11-29
2. S2 KUKA, Linear units, https://www.kuka.com/en-de/products/robot-systems/robot-periphery/linear-units, undated, accessed 2026-11-29
3. S3 KUKA, Robot periphery (en-de), https://www.kuka.com/en-de/products/robot-systems/robot-periphery, undated, accessed 2026-11-29
4. S4 KUKA, Roboterperipherie (de-de), https://www.kuka.com/de-de/produkte-leistungen/robotersysteme/roboterperipherie, undated, accessed 2026-11-29
5. S5 Google autocomplete, hl=de gl=de, https://suggestqueries.google.com/complete/search?client=firefox&hl=de&gl=de&q=roboter%20greifer, undated, accessed 2026-11-29
6. S6 Konradin Industrie, Content Marketing 2026 (snippet), https://media.industrie.de/wp-content/uploads/Content-Marketing-2026_EN_Konradin-Industrie.pdf, 2026-03-31, accessed 2026-11-29
7. S7 KUKA inputs file (companies/kuka/inputs.md, §5 and §6), internal, 2026-11-29, accessed 2026-11-29
