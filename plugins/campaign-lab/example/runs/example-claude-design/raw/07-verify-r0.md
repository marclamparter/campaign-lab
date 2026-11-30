# 07 Verify: Claude Design, run 2 (copy round 1)

- Step: 07-verify · Agent: verifier · Run: runs/example-claude-design
- Written: 2026-11-28 · Status: complete · Round 1 of up to 2
- Company: anthropic · Product: claude-design · Mode: mixed · Markets: US first (Google, landing), then UK (LinkedIn)
- Checked: 07-copy.md and .json, 07-copy.evidence.json, 06-strategy.json, 06b-seo.json, 01 to 05 JSON, companies/anthropic/brand.md and inputs.md, playbook §4 and §7, learnings.md, the earlier run's 07-verify.json.
- Fetches used: 11 of 15. Live pages were read through a summarising fetch: a quote counts as found only where the fetch returned it word for word. Re-check on the live pages before launch.

## Summary

- **Verdict: rework.** One claim fails and one rule fails for the same sentence: "Product managers often need a visual before a designer is free" (landing subheadline and problem line, 07v-C15). The one buyer comment in the source does not say this, and no other source does.
- **Claims (25 traced):** 17 pass, 1 fail, 7 unknown. **Rules (22):** 14 pass, 1 fail, 7 unknown. **Research spot-checks (5):** 5 pass.
- **Brand-file quotes hold on the live page:** P3, P4, P6, P8, P13, P15, P16 and P17 were found word for word. Offer, pricing and export wording is current except Netlify (07v-C9).
- **Open facts (unknown, not fails):** "decks" as a Claude Design output (07v-C2): the April launch post says it, the live product page does not, and it lists Claude Slides as a separate product. Netlify (07v-C9): not on the live connector list. The consent sentence about form data (07v-C17): the privacy policy has no section on demo or form data.
- **A/B isolation holds:** only the hook differs. The earlier run's fails are not repeated (no "sales material", no "uploads", no admin lock, no usage allowance, no post paragraph 3 difference).
- **Law:** US and UK advertising law are not found in inputs §5, so those rules are unknown by instruction. UK GDPR: the consent line is present; the notice's coverage and the lawful basis need legal review.

## Fix for the copywriter (fails only)

1. 07v-C15: delete "often need a visual before a designer is free" from the landing problem line (and from the landing subheadline if it repeats it). Keep only what the brand file supports.

## Claim trace

Result key: pass, fail, unknown. "Where" uses the copy's field names. Source IDs are in Sources below.

| ID | Claim (as in copy) | Where | Source | Result | Reason | Fix |
|---|---|---|---|---|---|---|
| 07v-C1 | Describe a visual and Claude builds a first version, on brand. | B H1 and D1, B intro, post B, landing sub and outcome 2 | P3 [S1] | pass | Word for word on the live product page. | none |
| 07v-C2 | Decks as an output (both hooks, B D1, landing, posts, pitch-deck meta) | Hooks, B D1, landing, posts, metas | Launch post [S2]; live page [S1] | unknown | The April launch post lists pitch decks and says 'on-brand deck in minutes'. The live product page does not say decks; its only 'deck' is a customer testimonial about another tool. The live page lists Claude Slides as a separate plan product [S1, S4]. | Confirm on the live page or with Anthropic that Claude Design (not Claude Slides) makes decks. Until then, do not launch the 'Decks' hooks without that check. |
| 07v-C3 | One-pagers as an output | B D1, landing, posts, metas | Help center [S3]; live page [S1] | pass | Help center: 'one-pagers, and other visual work'. Live page heading: 'Turn a proposal into a one-pager'. | none |
| 07v-C4 | Import from GitHub, design files or your local codebase so Claude builds with your real components | A H1 and D1, A intro, post A, landing outcome 1 | P6 [S1] | pass | Word for word: 'Import from GitHub, design files, or your local codebase'. The copy's 'or' list is shorter, so it says no more than the source. | none |
| 07v-C5 | Comment on any element, edit text directly, or use the adjustment sliders to tune spacing and color | H7, landing outcome 3, posts | P16 [S1] | pass | Word for word on the live page. 'color' is US spelling inside the quote (see brand fit). | none |
| 07v-C6 | Every artifact gets a link, private by default until you're ready | H8, landing outcome 4, posts | P17 [S1] | pass | Word for word on the live page. | none |
| 07v-C7 | Export to PDF, PPTX, Google Slides or standalone HTML; hand off to Claude Code | Landing outcome 5, posts, D3 | P7 [S1, S3] | pass | Live page: 'Export to PPTX, PDF, or HTML, hand off to Claude Code'. Help center: 'Export to Google Slides'. | none |
| 07v-C8 | Send it to Miro, Wix or Vercel | Landing outcome 5 | P7 [S1] | pass | Live page: 'Claude Design connects with ... Miro ... Vercel, and Wix'. The page says 'connects with', so the copy's 'send to' says the same thing in plainer words. | none |
| 07v-C9 | Send it to Netlify | Landing outcome 5 | P7 (brand file) [S1, S11] | unknown | The brand file's P7 quote includes Netlify. The live connector list read this round (Adobe, Canva, Gamma, Lovable, Miro, Replit, Vercel, Wix) does not. The two sources disagree. | Drop 'or Netlify' unless the live page confirms it. Miro, Wix and Vercel stay. |
| 07v-C10 | Comes with every Claude plan, Free included | H4, D4, landing proof, posts, pricing meta | P4 [S1, S4] | pass | Word for word: 'Claude Design, Claude Slides, and Claude Docs come with every plan, Free included.' | none |
| 07v-C11 | Counts toward the same usage limits as the rest of Claude | Landing proof, usage meta | P15 [S3] | pass | Word for word on the help center. No allowance or figure is claimed (standing rule met). | none |
| 07v-C12 | Partner quote (Chief of Software, Vercel): 'Designers and developers can take a first concept all the way to a polished, on-brand interface.' | Landing proof | P13 [S1] | pass | Word for word on the live page; labelled as a partner, undated. Whether a partner quote counts as customer proof is in rule R13. | none |
| 07v-C13 | Team plan for 2 to 150 seats | Pricing meta, SEO copy | Pricing page [S4] | pass | Pricing page: 'For teams of 2 to 150'. | none |
| 07v-C14 | Live team demo by Anthropic's sales team; sales will contact you | H2, H12, D2, LinkedIn description and form, landing offer and after-form step, thank-you, post | To create (06-D5) [S13] | unknown | To create, so not a fail under the brief. Sales has not confirmed the offer, the contact step or UK staffing (copy [NEED]). | List under To create. Sales confirms the offer, contact step and UK staffing before launch. |
| 07v-C15 | Product managers often need a visual before a designer is free, and it still has to look like your brand. | Landing subheadline and problem line | HN comment [S5] | fail | The one HN comment reads: 'Me and my product manager using Claude Design vs. A designer using Figma.' It does not say PMs need visuals before a designer is free, and 'often' has no source. No other source in the run says it. | Delete 'often need a visual before a designer is free' from the problem line (and from the subheadline if it repeats it). |
| 07v-C16 | Without waiting for a designer (landing subheadline) | Landing subheadline | Brand narrative quote 'You're the designer, start to finish.' [S11] | pass | Same meaning as the brand file's own quote. The line itself was not re-read on the live page this round. | none |
| 07v-C17 | Anthropic uses the details you submit to arrange your demo and follow up about it (consent line) | Landing consent line, LinkedIn consent | Privacy policy [S6] | unknown | The policy (effective 2026-09-10) has no section on form-submitted data or demo requests. The processing sentence has no source, and the lawful basis is [NEED]. | Legal confirms that the notice covers demo-request data. No copy change until then. |
| 07v-C18 | Privacy Policy link and your right to withdraw consent | Landing consent line, LinkedIn consent | Privacy policy [S6] | pass | The link opens the Anthropic Privacy Policy; it states 'you have the right to withdraw your consent.' | none |
| 07v-C19 | Send me occasional emails about Claude products. I can unsubscribe at any time. (optional, unticked) | LinkedIn form, landing | none checked | unknown | The unsubscribe mechanism was not checked this round (same as the earlier run). | Confirm the unsubscribe link in the email flow before launch. Wording can stay. |
| 07v-C20 | Claude Design by Anthropic | H13 | Launch post title [S2] | pass | 'Introducing Claude Design by Anthropic Labs' (launch post, 2026-04-17). | none |
| 07v-C21 | Is Claude Design free (keyword); Free included | Pricing keyword, SEO pricing page | Pricing page [S4] | pass | Pricing page lists Claude Design on Free. | none |
| 07v-C22 | Claude Design vs Figma: how they differ for teams (SEO title, meta, H1) | SEO vs-Figma page | None for Figma | unknown | The Claude Design side is sourced (P3, P6). 'How they differ' implies a difference from Figma, and no Figma statement is written or sourced. The copy's own note says every Figma statement needs a source. | Before the page is written, every Figma statement needs a Figma source. Keep no Figma claim without one. |
| 07v-C23 | Help link: 'Set up your design system in Claude Design' (inline, landing outcome 1) | Landing outcome 1 | Brand file offers list [S11] | unknown | Listed as current in the brand file. Not opened this round. | Open the article before launch. No copy change. |
| 07v-C24 | See how limits apply on Free, Pro and Team plans (usage-limits meta) | SEO usage-limits meta | Help center [S3]; pricing [S4] | pass | The meta promises an explanation of limits, with no figure. The help center confirms the shared limits. The page must not state numbers (usage figures not found). | none |
| 07v-C25 | Claude Design for teams (H3, keyword) | H3, keyword | P4 [S1]; pricing [S4] | pass | Claude Design is in every plan, and the Team plan covers 2 to 150 seats. | none |

Counts: pass 17, fail 1 (07v-C15), unknown 7 (07v-C2, C9, C14, C17, C19, C22, C23).

## Brand fit

Brand file used: companies/anthropic/brand.md, Brand and Products sections.

- **Address form:** 'you' throughout, as the brand file's tone section requires. Pass.
- **Product name and vocabulary:** 'Claude Design' is used consistently. 'first version' and 'on brand' are the brand's own terms (P3). Pass.
- **Brand flag, not a fail: sentence length.** The brand file asks for short sentences (5 to 12 words) on product pages. The landing subheadline's first sentence (17 words), the landing proof and several post lines are longer. This is structure, so it is noted, not failed.
- **Brand flag: 'decks'.** Not in the brand's own product vocabulary (designs, prototypes, one-pagers, visual work). See 07v-C2.
- **Brand flag: competitor naming.** The brand file records no competitor naming on the pages seen. The vs-Figma SEO title, meta and H1 name Figma under the standing ruling (07-D5). Flagged for the user, not failed.
- **Brand flag: price talk.** The pricing meta says 'See what each plan costs'. The brand file records no price talk on the pages seen. The copy has no prices. Pass with the note.
- **Brand flag: spelling.** 'color' is inside the verbatim P16 quote on a page aimed at a UK audience. The quote is kept word for word; the copywriter's open item is answered.
- **Tone:** no superlatives, no exclamation marks, no emoji. Pass.

## Rules check

| Rule | Result | Note |
|---|---|---|
| R1 One CTA per asset | unknown | Each ad, post and form has one action ('Book a team demo' or 'Request Demo'). 'Start by describing a visual' (H6) is an imperative that could read as a second CTA. 'See Claude Design live' (H12) points to the demo. Copywriter to judge H6. |
| R2 One CTA on the landing destination | unknown | The landing page is not built and its URL is [NEED]. The inline help link is a reading link, not a CTA button. The label variants ('Book my team demo', 'Request a team demo') are the same action. |
| R3 CTA matched to the goal | pass | 'Book a team demo' is the demo request, the MQL event in 06-D2 and inputs §1. |
| R4 A and B differ only in the test variable | pass | Checked field by field: RSA H1 and D1, LinkedIn intro, post paragraph 1 and the landing headline differ. Post paragraphs 2 and 3 are identical. All other lines are shared. |
| R5 Character limits | pass | Recounted by hand. RSA headlines max 29 (limit 30). RSA D1 A 78, B 76 (limit 90). LinkedIn intro A 116, B 114 (limit 150). LinkedIn headline 33 (limit 70). LinkedIn description 74 (limit 100). Form headline 33 (limit 60). Titles max 51 (limit 60). Metas max 145 (limit 155). Four counts in the copy's own table are one character off (D1 B 75, LinkedIn intro B 113, paths 13 and 9). No limit is affected. |
| R6 Consent line on the form (UK GDPR) | pass | Present on the LinkedIn form and the landing page. The optional marketing box is unticked. The privacy link opens. |
| R6b Notice covers demo-form data (UK GDPR) | unknown | See 07v-C17. Legal review. |
| R7 No misleading claims | fail | 07v-C15 overstates a single buyer comment. |
| R8 No unfair competitor comparison | unknown | Ad text names no competitor (pass). The vs-Figma page has no Figma statement yet and no Figma source (07v-C22). |
| R9 No competitor named in ad text | pass | Figma appears only in keywords (grep of 07-copy.md). Canva is not in ad text. |
| R10 No superlatives without proof | pass | No superlatives. 'every plan' and 'any element' are the sourced wording (P4, P16). |
| R11 Advertising law (UK) | unknown | not found in inputs §5. No UK rule is sourced in the run. Unknown by instruction. |
| R12 Advertising law (US) | unknown | not found in inputs §5. Unknown by instruction. |
| R13 No customer proof (standing rule) | unknown | The only quote is a partner quote (Vercel, P13), labelled partner, not a customer. The rule's scope for partner quotes needs the user's answer. |
| R14 No usage allowance claims (standing rule) | pass | P15 is used with no figure and no weekly allowance. |
| R15 Figma never in ad text (standing rule) | pass | Keywords and the SEO page only. |
| R16 Demo is to create, no length or response promises (standing rule) | pass | No minutes, hours, days or response time in the copy. |
| R17 Nothing points to claude.ai/design (standing rule) | pass | Only as a negative keyword. The final URL is [NEED] and is not claude.ai/design. |
| R18 Earlier-run fails not repeated | pass | See the check below. |
| R19 Brand address form | pass | 'you'. |
| R20 Brand tone and terms | pass | Flags in Brand fit; none is a fail. |
| R21 Copy language and market | pass | US English for Google and the landing page; UK spelling for LinkedIn, where no word differs. The quoted 'color' is the open item above. |

**Earlier run (07-verify.json of earlier internal run) not repeated:** R2-05 'sales material' (absent); R2-08 'uploads' (absent); R2-04 'designers and sales' and admin lock (absent); R2-13 asset-to-format mapping (absent); R2-23 'websites, decks and sales material' (absent); A/B post paragraph 3 (identical). Carried open: R2-18 and R2-19 demo and sales step (now 07v-C14); R2-20 processing sentence (now 07v-C17); R2-22 unsubscribe (now 07v-C19). R2-24 'rough idea' is not in this copy.

## Research spot-check

Five claims from 01 to 05, chosen where the strategy relies on them. Each source was opened (fetch) and the quote and date checked.

| File | Claim | Source | Result | Note |
|---|---|---|---|---|
| 04-market | LinkedIn B2B SaaS median CPC $11.04; CPL $193 on Lead Gen Forms, $346 on landing pages; click-to-lead 5.9% | S7 | pass | Page shows all three figures. The CPL pair is Metadata 2025 data cited by the page; the step does not date it. Page dated 2026-01-30, updated 2026-11-14. |
| 04-market | UX Design Weekly sells a sponsored link for $500 to 35,000+ subscribers | S8 | pass | Page: 'Sponsored links cost $500 per sponsorship'; 'Reach 35,000+ subscribers'. No open rate or per-issue reach is shown, as the step says. |
| 04-market | Position 1 CTR 3.6% with an AI answer vs 22.6% without | S9 | pass | Page dated 2026-09-22. The step's '81.6% of US queries' figure was not checked. |
| 01-competitors | UK is Figma's largest European market by weekly active users | S10 | pass | Page (2026-09-29): 'the UK ranking number one in Europe' as of Q2 2026. The step's wording is a fair paraphrase. |
| 05-brand | Standalone claude.ai/design stays open until December 14, 2026 | S1 | pass | Word for word on the live product page. The strategy's timing (06-F6) relies on it. |

Result: 5 pass, 0 fail, 0 unknown.

## Gaps

- Not found: US and UK advertising law (inputs §5). Rules R11 and R12 stay unknown.
- Not found: unsubscribe mechanism (07v-C19); form-data processing notice and lawful basis (07v-C17, R6b).
- NEED: decks check on the live page or with Anthropic (07v-C2); Netlify (07v-C9).
- NEED: sales confirms the demo offer, the contact step and UK staffing (To create).
- NEED: landing final URL on claude.com; the landing page is not built, so R1 and R2 cannot be fully checked.
- NEED: a Figma source for every Figma statement on the vs-Figma page (07v-C22).
- NEED (user): whether partner endorsements count under 'no customer proof' (R13).
- NOT OPENED: help article 14604397 (07v-C23); ad text on Google and LinkedIn (not visible to the verifier); LinkedIn platform limits (only the limits in the copy's table and the brief were applied).
- Fetch note: live pages were read through a summarising fetch. Exact wording was checked only where the summary gave it word for word. Re-check P3, P4, P6, P7, P13, P15, P16 and P17 on the live pages before launch.
- To create (not fails, listed for sales and the build): team-demo landing page on claude.com (final URL [NEED]); demo request form; sales contact step; the live demo; a privacy notice that covers demo requests (legal); the unsubscribe link.

## Sources

- S1 Claude Design product page, https://claude.com/product/claude-design, undated, accessed 2026-11-28 (live fetch, summarised, two reads)
- S2 Introducing Claude Design by Anthropic Labs (launch post), https://www.anthropic.com/news/claude-design-anthropic-labs, 2026-04-17, accessed 2026-11-28
- S3 Get started with Claude Design (help center), https://support.claude.com/en/articles/14604416-get-started-with-claude-design, undated, accessed 2026-11-28
- S4 Claude pricing, https://claude.com/pricing, undated, accessed 2026-11-28
- S5 Hacker News thread on Claude Design (mirror), https://hn.nuxt.dev/item/47832366, undated (about April 2026, relative dates on page), accessed 2026-11-28
- S6 Anthropic Privacy Policy, https://www.anthropic.com/legal/privacy, effective 2026-09-10, accessed 2026-11-28
- S7 SaaS Hero, 2026 LinkedIn Ads CPA benchmarks, https://www.saashero.net/strategy/2026-linkedin-ads-cpa-benchmarks/, published 2026-01-30, updated 2026-11-14, accessed 2026-11-28
- S8 UX Design Weekly sponsorship, https://uxdesignweekly.com/?p=270, undated, accessed 2026-11-28
- S9 First Page Sage, Google CTR by ranking position, https://firstpagesage.com/seo-blog/reports/google-click-through-rates-ctrs-by-ranking-position/, 2026-09-22, accessed 2026-11-28
- S10 Figma blog, London office expansion, https://www.figma.com/blog/london-office-expansion/, 2026-09-29, accessed 2026-11-28
- S11 Anthropic brand file, companies/anthropic/brand.md, 2026-11-28, accessed 2026-11-28
- S12 Anthropic inputs file, companies/anthropic/inputs.md, 2026-11-28, accessed 2026-11-28
- S13 Copy, runs/example-claude-design/07-copy.md and .json, 2026-11-28, accessed 2026-11-28
- S14 Playbook, playbook.md (§4, §6, §7), undated (repository), accessed 2026-11-28
- S15 Project rules, CLAUDE.md, undated (repository), accessed 2026-11-28
- S16 Earlier run verifier, earlier internal run (07-verify.json), 2026-11-28, accessed 2026-11-28
- S17 Learnings, learnings.md, 2026-11-28, accessed 2026-11-28
- S18 Market research, runs/example-claude-design/04-market.json, 2026-11-28, accessed 2026-11-28
- S19 Competitors, runs/example-claude-design/01-competitors.json, 2026-11-28, accessed 2026-11-28
- S20 Strategy, runs/example-claude-design/06-strategy.json, 2026-11-28, accessed 2026-11-28
- S21 SEO step, runs/example-claude-design/06b-seo.json, 2026-11-28, accessed 2026-11-28
- S22 Output format, .claude/reference/output-format.md, undated (repository), accessed 2026-11-28
