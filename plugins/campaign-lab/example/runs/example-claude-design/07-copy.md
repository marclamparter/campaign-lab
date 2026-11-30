# 07 Copy: Claude Design, mixed (Google Search US, LinkedIn Lead Gen UK, company page, SEO)

- Step: 07-copy · Agent: copywriter · Run: runs/example-claude-design
- Written: 2026-11-28T23:10:00+01:00 · Status: complete · Round 3 (checkpoint 3 edits, after 07-verify round 2; round 1 archived in raw/07-copy-r0.*)
- Company: anthropic · Product: claude-design · Mode: mixed · Language: English (US for Google and the landing page, UK spelling for LinkedIn UK; no word in the LinkedIn copy differs between US and UK spelling). No second market language.

## Summary

- Outcome sold: decks and one-pagers that look like the rest of your brand, without waiting for a designer. Hook test on the strategy's two angles, same form and length: A "Decks from your design system" (29) vs B "Decks on brand from the start" (29).
- Only RSA headline 1 and description 1 (pinned) and the first paragraph of the LinkedIn intro and of the company-page post differ between A and B. Everything else is shared.
- One CTA everywhere: "Book a team demo". The demo is a new asset **to create**: a live team demo by Anthropic's sales team, with no length, scope or response time promised.
- Product claims use only P3, P4, P6, P7, P13, P15, P16, P17, word for word where quoted. No Figma or Canva in ad text, no claude.ai/design link, no usage allowance claim, no customer proof, no "sales material" and no admin lock (P19).
- Round 2: fixed the one verifier fail (07v-C15, unsourced PM line deleted from the landing problem), dropped "or Netlify", replaced H6 so the ad has one CTA, clarified the path counts.
- Round 3 (checkpoint 3 edits): the PM story text now says only "One HN commenter compares Claude Design for a PM with a designer using Figma (S4, one comment)"; "Decks" kept, backed by the PPTX export claim (P7); the Vercel quote is labelled "Partner quote"; consent, unsubscribe and UK/US advertising law marked as assumptions for legal review; vs-Figma rule and guest-post byline added. Ad, landing and post wording unchanged.
- SEO copy from 06b-seo kept as written, plus four H1s; one change: the landing meta drops "on your team's own design system" because it promised demo scope.

## Ideas bank checked

- "From rough idea to working prototype" (banked): not used. Its condition (product page adopts "prototype") does not hold; the page says "first version" (P3).
- Free plan sign-up, "Get Team plan", "Contact sales" as CTA: not used; the approved CTA is "Book a team demo" (06-D5).

## Test variable and hypothesis

- **Variable:** hook (06-strategy §11). A = built from your own design system (P6). B = on brand from the first version (P3). Both are 29-character noun-phrase statements opening with "Decks", so only the angle differs.
- **Where it differs:** Google pinned headline 1 and pinned description 1; LinkedIn intro text; company-page post paragraph 1; landing headline (message match). Nothing else.
- **Hypothesis (can lose):** on US Google Claude Design ad groups, A gets a lower cost per qualified demo request (MQL) than B; tie-break lead-to-MQL share; mirrored on LinkedIn UK from 2027-02-15. B wins if its cost per MQL is lower. At about 4,260 US clicks the result is likely directional only (06-strategy §11).

## Variant A (hook: built from your own design system)

| Field | Text | Chars | Limit |
|---|---|---|---|
| RSA headline 1 (pinned pos. 1) | Decks from your design system | 29 | 30 |
| RSA description 1 (pinned pos. 1) | Import from GitHub or design files so Claude builds with your real components. | 78 | 90 |
| LinkedIn intro text (UK) | Decks from your design system. Import from GitHub or design files so Claude Design builds with your real components. | 116 | 150 rec. |
| Landing headline | Decks from your design system | 29 | none |
| Post paragraph 1 | Decks from your design system. Import from GitHub, design files or your local codebase, and Claude Design builds with your real components. | 139 | none |
| CTA | Book a team demo | 16 | |

## Variant B (hook: on brand from the first version)

| Field | Text | Chars | Limit |
|---|---|---|---|
| RSA headline 1 (pinned pos. 1) | Decks on brand from the start | 29 | 30 |
| RSA description 1 (pinned pos. 1) | Describe a deck or a one-pager and Claude builds a first version, on brand. | 75 | 90 |
| LinkedIn intro text (UK) | Decks on brand from the start. Describe a deck or a one-pager and Claude Design builds a first version, on brand. | 113 | 150 rec. |
| Landing headline | Decks on brand from the start | 29 | none |
| Post paragraph 1 | Decks on brand from the start. Describe a deck, a one-pager or another visual, and Claude Design builds a first version, on brand. | 130 | none |
| CTA | Book a team demo | 16 | |

## Google Search US: shared RSA assets (all three ad groups)

Final URL: the new team-demo landing page on claude.com ([NEED: final URL]); never claude.ai/design (closes 2026-12-14, P8). Paths: `claude-design` (13; 14 shown with the slash) and `team-demo` (9; 10 with the slash), limit 15 each, slash not counted by Google.

**Keywords per ad group** (from 06-strategy §4 and 06b-seo; Figma only as a keyword, never in ad text):

- Pricing and teams: Claude Design pricing; Claude Design team plan; Claude Design for teams; is Claude Design free
- Comparison: Claude Design vs Figma; Claude Design vs Figma Make; Claude Design alternatives
- Core: Claude Design
- Negatives (all groups): login; claude.ai/design; closed; artifacts; help

**Shared headlines** (positions 2–3 rotate; H1 is the variant hook):

| # | Headline | Chars | Source |
|---|---|---|---|
| H2 | Book a team demo | 16 | offer (to create) |
| H3 | Claude Design for teams | 23 | P4 (Team plan) |
| H4 | Included in every Claude plan | 29 | P4 |
| H5 | Use your real components | 24 | P6 |
| H6 | A first version, on brand | 25 | P3 |
| H7 | Comment on any element | 22 | P16 |
| H8 | Links private by default | 24 | P17 |
| H9 | Export to PPTX or PDF | 21 | P7 |
| H10 | Export to Google Slides | 23 | P7 |
| H11 | Hand off to Claude Code | 23 | P7 |
| H12 | See Claude Design live | 22 | offer (to create) |
| H13 | Claude Design by Anthropic | 26 | S1 |
| H14 (pricing and teams group only) | Claude Design plans for teams | 29 | P4 |

**Shared descriptions** (D1 is the variant line):

| # | Description | Chars | Source |
|---|---|---|---|
| D2 | Book a live team demo of Claude Design with Anthropic's sales team. | 67 | offer (to create) |
| D3 | Export to PDF, PPTX or Google Slides, or hand off to Claude Code. | 65 | P7 |
| D4 | Claude Design comes with every Claude plan, Free included. | 58 | P4 |

H5 leans to angle A and H6 to angle B; both rotate in both variants, so they do not bias the test.

## LinkedIn Lead Gen Form ad UK (shared parts)

| Field | Text | Chars | Limit |
|---|---|---|---|
| Intro text | variant line (see A and B) | 116 / 113 | 150 rec. |
| Headline | Book a team demo of Claude Design | 33 | 70 rec. |
| Description | A live demo of Claude Design for your team, run by Anthropic's sales team. | 74 | 100 rec. |
| CTA button | Request Demo | 12 | platform list |
| Form headline | Book a team demo of Claude Design | 33 | 60 |
| Form details | Tell us about your team, and Anthropic's sales team will contact you to arrange a live demo of Claude Design. | 109 | 160 |
| Form fields | Work email; Job title; Company name; Company size; Country/region; custom: "How many people on your team would use Claude Design?" (2–5, 6–20, 21–50, 51–150, 151+) | | |
| Privacy policy link (assumption, legal review) | https://www.anthropic.com/legal/privacy (opened in the earlier run, 07v-F8) | | |
| Consent text (UK GDPR; assumption, legal review) | Anthropic will use the details you submit to arrange your demo and contact you about it. Read our Privacy Policy to see how we process your data and how to use your rights, including withdrawing consent. | | |
| Optional checkbox, unticked (unsubscribe: assumption, legal review) | Send me occasional emails about Claude products. I can unsubscribe at any time. | | |
| Thank-you message (no button) | Thanks. Anthropic's sales team will contact you to arrange your Claude Design demo. | | |

UK spelling checked: no word in the LinkedIn copy has a US/UK difference.

## Landing page: Book a team demo (new asset, to create)

- **Headline (by variant):** A "Decks from your design system" / B "Decks on brand from the start"
- **Subheadline:** Make decks and one-pagers that look like the rest of your brand, without waiting for a designer. Describe a visual and Claude builds a first version, on brand.
- **Problem:** Every deck and one-pager your team makes has to look like the rest of your brand.
- **Outcome sections:**
  1. **Start from your real components.** Import from GitHub, design files, or your local codebase so Claude can build with your real components. (Inline help link: "Set up your design system in Claude Design", support article, ungated; a reading link, not a second CTA.)
  2. **Describe what you need.** Describe a deck, a one-pager or another visual, and Claude builds a first version, on brand.
  3. **Refine it your way.** Comment on any element, edit text directly, or use the adjustment sliders Claude creates to tune spacing and color.
  4. **Share when you're ready.** Every artifact gets a link, private by default until you're ready.
  5. **Take it to the next tool.** Export to PDF, PPTX, Google Slides or standalone HTML, send it to Miro, Wix or Vercel, or hand off to Claude Code.
- **Proof:** Claude Design comes with every Claude plan, Free included. It counts toward the same usage limits as the rest of Claude.
- **Partner quote** (labelled on the page as a partner quote, not customer proof): "Designers and developers can take a first concept all the way to a polished, on-brand interface." Chief of Software, Vercel (P13; undated)
- **Offer:** A live team demo of Claude Design, run by Anthropic's sales team. (New asset, to create.)
- **What happens after the form:** Anthropic's sales team will contact you to arrange the demo. (Step to create; no time promised.)
- **Form fields:** Work email; Role (Product manager, Designer, Engineer, Founder or executive, Marketing, Sales, Other); Company size (1–9, 10–49, 50–199, 200–500, 501+); Country; Team size for Claude Design (2–5, 6–20, 21–50, 51–150, 151+)
- **Consent line (assumption, flagged for legal review; unsubscribe too):** Anthropic uses the details you submit to arrange your demo and follow up about it. Read our Privacy Policy (https://www.anthropic.com/legal/privacy, assumption) to see how we process your data and how to use your rights. Optional, unticked: Send me occasional emails about Claude products. I can unsubscribe at any time.
- **CTA:** Book a team demo
- **Final section:** See your next deck start on brand. [Book a team demo]

## CTA buttons

- Main: **Book a team demo** (growth goal; the demo request is the MQL event, 06-D2).
- Options: "Book my team demo"; "Request a team demo".
- LinkedIn form button: "Request Demo" (closest on LinkedIn's fixed list).

## Company-page posts A and B (Claude showcase page; drafts, nothing is posted)

Format: document carousel (5 slides) or short screen video, same for both. Only paragraph 1 differs.

**Post A**

> Decks from your design system. Import from GitHub, design files or your local codebase, and Claude Design builds with your real components.
>
> Comment on any element, edit text directly, or use the adjustment sliders Claude creates to tune spacing and color. Every artifact gets a link, private by default until you're ready. When it's done, export to PDF, PPTX or Google Slides, or hand off to Claude Code.
>
> Claude Design comes with every Claude plan, Free included. Product teams can book a team demo here: [LINK: team-demo landing page]

**Post B**

> Decks on brand from the start. Describe a deck, a one-pager or another visual, and Claude Design builds a first version, on brand.
>
> Comment on any element, edit text directly, or use the adjustment sliders Claude creates to tune spacing and color. Every artifact gets a link, private by default until you're ready. When it's done, export to PDF, PPTX or Google Slides, or hand off to Claude Code.
>
> Claude Design comes with every Claude plan, Free included. Product teams can book a team demo here: [LINK: team-demo landing page]

Paragraph 1: A 139 characters, B 130. Paragraphs 2 and 3 are identical.

## SEO copy (from 06b-seo; final wording)

**Keywords:** Claude Design pricing; Claude Design team plan; is Claude Design free; Claude Design usage limit; Claude Design weekly limit; Claude Design vs Figma; Claude Design vs Figma Make; AI pitch deck generator; AI presentation maker for product managers; on-brand AI presentation; Claude Design; Claude Design for teams.

| Page | Title (chars) | Meta description (chars) | H1 |
|---|---|---|---|
| Pricing | Claude Design pricing: plans and what's included (48) | Claude Design comes with every plan, Free included. See what each plan costs and how a team of 2 to 150 seats can get started. (126) | Claude Design pricing for every plan |
| Usage limits | Claude Design usage limits: how they work (41) | Claude Design counts toward the same usage limits as the rest of Claude. See how limits apply on Free, Pro and Team plans. (123) | How Claude Design usage limits work |
| vs Figma | Claude Design vs Figma: how they differ for teams (49) | Compare Claude Design and Figma for product teams: starting from a prompt, using your own design system, and handing off to code. (129) | Claude Design vs Figma for product teams |
| Pitch decks | AI pitch deck generator: on-brand decks with Claude (51) | Describe a deck and Claude Design builds a first version on brand, from your own components. Refine it, share it, export to PPTX or Google Slides. (145) | On-brand pitch decks from your own components |
| Landing (paid, noindex not decided) | Book a Claude Design Team Demo \| Anthropic (42) | Decks and one-pagers on your own brand with Claude Design. Book a live team demo with Anthropic's sales team. (108) | variant headline (A or B) |

Change: landing meta rewritten from 06b-seo's "See Claude Design on your team's own design system. Book a live demo: describe a screen, get a first version, hand off to Claude Code." because it promised what the demo shows (standing rule: no demo scope). vs-Figma page: factual, no put-downs. Rule: **source every Figma statement before the page is written.**

**Guest posts (06b-seo backlink targets):** byline "Claude Design product team, Anthropic"; the role is to be named by Anthropic. Not a personal-profile post.

## Visual placeholders

- [VISUAL: RSA, none (text ad)]
- [VISUAL: LinkedIn single image, 1200×627 px: a deck slide and a one-pager side by side in one brand style, Claude Design canvas visible; same image for A and B]
- [VISUAL: landing hero, 1440×800 px: Claude Design canvas with a deck built from a design system; screen capture to create, no customer brand]
- [VISUAL: company-page document carousel, 1080×1350 px, 5 slides: 1 hook line (A or B), 2 import or describe step, 3 refine by comment and sliders, 4 private link, 5 export and "Book a team demo"]
- [VISUAL: short screen video, 1080×1350 px, 30–45 s, captions on: prompt to first version to export; same cut for A and B except the first caption]

## Claim map

| # | Claim | Location | Source |
|---|---|---|---|
| C1 | Describe a visual and Claude builds a first version, on brand | B H1/D1, B intro, B post, landing sub and outcome 2, pitch-deck meta | P3 [S1] |
| C2 | Decks and one-pagers as outputs | B D1, B intro, landing, posts, metas | "Decks": P7 PPTX export (kept at checkpoint 3 on this basis); S3 "one-pagers"; 07v-F9 [S5] "decks and a one-pager" |
| C3 | Import from GitHub, design files or your local codebase so Claude can build with your real components | A H1/D1, A intro, A post, landing outcome 1, H5 | P6 [S1] |
| C4 | Comment on any element, edit text directly, or use sliders to tune spacing and color | H7, landing outcome 3, posts | P16 [S1] |
| C5 | Every artifact gets a link, private by default until you're ready | H8, landing outcome 4, posts | P17 [S1] |
| C6 | Export to PDF, PPTX, Google Slides, standalone HTML; send to Miro, Wix, Vercel; hand off to Claude Code | H9–H11, D3, landing outcome 5, posts | P7 [S1, S3] |
| C7 | Comes with every Claude plan, Free included | H3, H4, H14, D4, landing proof, posts, pricing meta | P4 [S1, S2] |
| C8 | Counts toward the same usage limits as the rest of Claude | landing proof, usage meta | P15 [S3] |
| C9 | Partner quote, Vercel (labelled "Partner quote", not customer proof) | landing partner quote | P13 [S1] (partner, undated) |
| C10 | Team plan for 2 to 150 seats | pricing meta | S2 (brand Audiences, S5 in brand file) |
| C11 | Live team demo by Anthropic's sales team; sales will contact you | H2, H12, D2, LinkedIn description, form, landing offer, thank-you | to create (06-D5); [NEED: sales confirms offer and contact step] |
| C12 | Without waiting for a designer | landing sub | brand narrative "You're the designer, start to finish" (brand file; 07v-C16 pass). Problem line "Every deck and one-pager your team makes has to look like the rest of your brand" is framing, no factual claim; the round-1 PM sentence (07v-C15) is deleted. |
| C13 | Privacy Policy link, consent text, rights and "I can unsubscribe at any time" | consent lines, optional checkbox | [S6] assumption, flagged for legal review; opened in the earlier run (07v-F8) |
| C14 | Claude Design by Anthropic | H13 | [S1] |

## Earlier-run fails not repeated

- "Sales material" as a capability (R2-05): not used anywhere; outputs are decks, one-pagers and mockups.
- A/B posts differing beyond the hook (rule fail): only paragraph 1 differs; paragraphs 2–3 are copied verbatim.
- "Uploads" as a design-system source (R2-08): replaced by the page's list, GitHub, design files or local codebase.
- "PMs, designers and sales build on brand" and the admin lock (R2-04, P19): not used.
- Asset-to-format mapping (R2-13): exports listed plainly.

## Changes after checkpoint 3 (round 3)

- **07v-F18 (fail, story text):** `hook_why` and finding 07-F5 now read "One HN commenter compares Claude Design for a PM with a designer using Figma (S4, one comment)". "PMs frame" and "PMs want" deleted. Text search of 07-copy.md, .json and .evidence.json: no "PMs frame" or "PMs want" left outside these change notes (the archived round-1 files in raw/ keep the old text). (The HN thread is S4 in this file, S5 in 07-verify.)
- **"Decks" (07v-C2):** kept by the user's ruling, backed by the PPTX export claim (P7). Claim map C2 updated.
- **Vercel quote (P13):** its own landing block, labelled "Partner quote", not customer proof.
- **Demo offer:** to create (unchanged). **Consent text, unsubscribe and UK/US advertising law:** marked as assumptions, flagged for legal review.
- **vs-Figma SEO page:** rule added: source every Figma statement before the page is written.
- **Guest posts:** byline "Claude Design product team, Anthropic"; role to be named by Anthropic; not a personal-profile post.
- Ad, landing and post wording otherwise unchanged; A and B still differ only in the hook.

## Changes after verifier (round 2)

- **07v-C15 (fail), fixed:** "Product managers often need a visual before a designer is free, and it still has to look like your brand." deleted. New problem line: "Every deck and one-pager your team makes has to look like the rest of your brand." No claim about what PMs need; the subheadline ("without waiting for a designer", 07v-C16 pass) is unchanged and never carried the deleted phrase. Text search of 07-copy.md, .json and .evidence.json for "designer is free" and "often need": none left in any copy field (only this change note quotes it).
- **07v-C9 (unknown), fixed:** "or Netlify" dropped from landing outcome 5 and claim map C6; the line now reads "send it to Miro, Wix or Vercel" (all on the live connector list). Removed from the JSON claim and finding 07-F3 too.
- **One CTA rule, H6:** "Start by describing a visual" is an imperative that invites the reader to start using the product, a second action next to "Book a team demo". Replaced with "A first version, on brand" (25, P3 word for word), a capability statement that still leans to angle B, so the H5/H6 balance holds.
- **Character counts:** recounted by hand. Paths: the table now shows both readings, 13 and 9 without the slash (what Google counts) and 14 and 10 with it. B D1 ("Describe a deck or a one-pager and Claude builds a first version, on brand.") recounts to 75 (62 letters and punctuation, 13 spaces) and LinkedIn intro B to 113 (31 for the hook sentence and space, plus 82); both kept as written, all within limits. The verifier's 76 and 114 should be rechecked.
- **07v-C2 "Decks" (unknown):** left as is, by instruction. Closed at checkpoint 3: kept, backed by P7 (see round 3).
- Nothing else changed. A and B still differ only in the hook fields (RSA H1 and D1, LinkedIn intro, post paragraph 1, landing headline).

## Gaps

- **"Decks" (07v-C2): kept at checkpoint 3**, backed by the PPTX export claim (P7). The live product page does not say decks; both hooks depend on it.

- To create: the team-demo landing page, form, sales contact step and the live demo itself. [NEED: sales confirms offer, contact step and UK demo staffing]
- Not found: [NEED: final landing URL on claude.com] and whether the page is noindex.
- Assumptions flagged for legal review: consent text and lawful basis (UK GDPR), unsubscribe mechanism, US privacy, UK and US advertising law (not found in inputs §5).
- vs-Figma page: source every Figma statement before the page is written.
- Not found: [NEED: Anthropic names the role behind the guest-post byline "Claude Design product team, Anthropic"].
- Not found: [NEED: re-check] brand quotes (P3, P6, P7, P16, P17) on the live page before launch; pages change often. Partner quote P13 is undated.
- Assumption: privacy URL https://www.anthropic.com/legal/privacy.
- Landing quote P16 keeps US "color"; LinkedIn copy has no spelling-sensitive word.
- C2 "decks" rests on P7 exports (PPTX, Google Slides) and the earlier verifier's page read (07v-F9), not on a brand-file quote; "one-pagers" is quoted from the help center [S3]. The brand auditor could add a proof point for output types. "Mockup" left out: not in any quote.

## Sources

1. S1 Claude Design product page, https://claude.com/product/claude-design, undated, accessed 2026-11-28 (brand file S4)
2. S2 Claude pricing, https://claude.com/pricing, undated, accessed 2026-11-28 (brand file S5)
3. S3 Get started with Claude Design (help center), https://support.claude.com/en/articles/14604416-get-started-with-claude-design, undated, accessed 2026-11-28 (brand file S9)
4. S4 Hacker News thread on Claude Design (mirror), https://hn.nuxt.dev/item/47832366, undated (about April 2026), accessed 2026-11-28 (04-market S16)
5. S5 Earlier run verifier, earlier internal run (07-verify.json), 2026-11-28, accessed 2026-11-28
6. S6 Anthropic Privacy Policy, https://www.anthropic.com/legal/privacy, effective 2026-09-10, accessed 2026-11-28 (earlier run 07-verify S6)
7. S7 Strategy, runs/example-claude-design/06-strategy.md, 2026-11-28, accessed 2026-11-28
8. S8 SEO step, runs/example-claude-design/06b-seo.json, 2026-11-28, accessed 2026-11-28
