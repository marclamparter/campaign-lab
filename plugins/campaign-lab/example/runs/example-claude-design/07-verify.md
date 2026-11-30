# 07 Verify: Claude Design, run 2 (post-checkpoint check, round 3)

- Step: 07-verify · Agent: verifier · Run: runs/example-claude-design
- Written: 2026-11-28 · Status: complete · Post-checkpoint check after the checkpoint 3 edits (round 3). Round 2 kept in 07-verify.json history (see round-2 notes below); round 1 archived in raw/07-verify-r0.*
- Company: anthropic · Product: claude-design · Mode: mixed · Markets: US first (Google, landing), then UK (LinkedIn)
- Inputs: 07-copy.md and .json (round 3), 07-verify round 2 (json), 06-strategy.json and .md, the round 1 and 2 evidence. Fetches this round: 0 (brief: no fetches). Unchanged items carried from earlier rounds.

## Summary

- **Verdict: ready.** No claim or rule fails. The round-2 fail (07v-F18, story text) is fixed.
- **Counts:** claims 29: 22 pass, 0 fail, 7 unknown. Rules 22: 17 pass, 0 fail, 5 unknown. Spot-checks: 5 of 5 pass (carried).
- **Unknown, not fails:** Decks (closed by user ruling, not a pass); demo offer (to create); consent on form data; unsubscribe; vs-Figma statements; help link; guest-post byline role. Legal items (consent, unsubscribe, UK and US advertising law) are assumptions flagged for legal review and stay unknown.
- **Outside copy, unknown:** 06-strategy.md line 67 still says PMs need decks, one-pagers and mockups (labelled inferred). Not a copy fail; see Gaps.

## Round 3 checks (asked after checkpoint 3)

| Check | Result | Note |
|---|---|---|
| 07v-F18 fixed in 07-copy.json hook_why and finding 07-F5 | pass | Now: "One HN commenter compares Claude Design for a PM with a designer using Figma (S4, one comment)". Matches the one comment quoted (S5). "PMs frame" and "PMs want" gone from copy fields (grep). |
| 06-strategy.json data.message_why and 06-D3 restated the same way | pass | Both now say "one HN commenter compares ... (04-F10, one comment)". |
| 06-strategy.md line 67 | unknown | Still "PMs need decks, one-pagers and mockups ... without waiting for a designer", labelled inferred from one comment. Outside copy. |
| Decks kept by user ruling, backed by P7 PPTX export | unknown (closed by ruling) | Not a pass: the live page does not say decks. The P7 export supports the format. |
| Vercel quote labelled "Partner quote (not customer proof)" | pass | R13 resolved by user ruling; rule "no customer proof" moves to pass. |
| Demo offer "to create" | unknown (to create) | Listed under To create; sales confirms before launch. Not a fail. |
| Consent, unsubscribe, UK and US ad law as assumptions for legal review | unknown (flagged) | Stay unknown. Consent line is present on form and landing (rule pass). |
| vs-Figma sourcing rule and guest-post byline added | rule added; byline unknown | Figma statements still unsourced (row 22, unknown). Byline role not sourced (row 29, unknown). |
| Ad, landing and post wording otherwise unchanged; A and B differ only in the hook | pass | Grep for "PMs", "Netlify", "Start by describing", "sales material", "uploads", "mockup" in copy fields: only in change notes or the copy's "earlier fails" list. A/B variant fields differ only in RSA H1 and D1, LinkedIn intro, landing headline and post paragraph 1; post paragraphs 2 and 3 identical. |

## Claim trace

| # | Claim | Location | Source | Result | Reason | Fix |
|---|---|---|---|---|---|---|
| 1 | Describe a visual and Claude builds a first version, on brand | B H1/D1, intro B, post B, landing | P3; S1 | pass | Word for word on the live page. | none |
| 2 | Decks as an output | both hooks, B D1, landing, posts, metas | S2; S1; P7 | unknown | Closed by user ruling at checkpoint 3: kept, backed by the P7 PPTX export. The export supports the format; the live page does not say decks. Left unknown, not a pass. | none (user ruling). If Anthropic says Claude Design does not make decks, both hooks and B D1 need a new line. |
| 3 | One-pagers as an output | B D1, landing, posts, metas | S3; S1 | pass | Help center names one-pagers. | none |
| 4 | Import from GitHub, design files or local codebase, real components | A H1/D1, A intro, post A, landing, H5 | P6; S1 | pass | Word for word on the live page. | none |
| 5 | Comment on any element; edit text; adjustment sliders | H7, landing, posts | P16; S1 | pass | Word for word. | none |
| 6 | Every artifact gets a link, private by default until you're ready | H8, landing, posts | P17; S1 | pass | Word for word. | none |
| 7 | Export to PDF, PPTX, Google Slides, HTML; hand off to Claude Code | H9–H11, D3, landing, posts | P7; S1; S3 | pass | Live page and help center. | none |
| 8 | Send it to Miro, Wix or Vercel | landing outcome 5, claim map | P7; S1 | pass | Live connector list. | none |
| 9 | Send it to Netlify | removed in round 2 | P7; S1 | pass | Not in any copy field. | none |
| 10 | Comes with every Claude plan, Free included | H4, D4, landing, posts, pricing meta | P4; S1; S4 | pass | Word for word; pricing page lists Free. | none |
| 11 | Counts toward the same usage limits as the rest of Claude | landing proof, usage meta | P15; S3 | pass | Word for word; no allowance figure. | none |
| 12 | Partner quote, Vercel | landing partner quote | P13; S1 | pass | Word for word. Labelled "Partner quote (not customer proof)" per the user ruling (R13). | none |
| 13 | Team plan for 2 to 150 seats | pricing meta, SEO copy | S4 | pass | Pricing page: For teams of 2 to 150. | none |
| 14 | Live team demo by Anthropic's sales team; sales will contact you | H2, H12, D2, LinkedIn, form, landing, thank-you | to create (06-D5) | unknown | To create, not a fail. Sales has not confirmed offer, contact step or UK staffing. | List under To create; sales confirms before launch. |
| 15 | Round-1 line "Product managers often need a visual before a designer is free" | removed in round 2 | S5 | pass | Deleted; no copy field carries it. | none |
| 16 | Without waiting for a designer | landing sub | brand file narrative "You're the designer, start to finish" (S11) | pass | Same meaning as the brand file. | none |
| 17 | Anthropic uses the details you submit to arrange your demo and follow up | landing and LinkedIn consent | S6 | unknown | Privacy policy has no section on form data or demo requests. Assumption flagged for legal review (UK GDPR lawful basis). | Legal review confirms the notice; no copy change until then. |
| 18 | Privacy Policy link; right to withdraw consent | landing and LinkedIn consent | S6 | pass | Link opens; right stated. | none |
| 19 | Optional checkbox: occasional emails; "I can unsubscribe at any time" | optional box, LinkedIn and landing | none checked | unknown | Unsubscribe mechanism not checked. Assumption flagged for legal review. | Confirm the unsubscribe link in the email flow and legal review before launch. |
| 20 | Claude Design by Anthropic | H13 | S1 | pass | Product name as on the live page. | none |
| 21 | Is Claude Design free; Free included | pricing keyword, SEO pricing page | S4 | pass | Pricing page lists Claude Design on Free. | none |
| 22 | Claude Design vs Figma: how they differ for teams | SEO vs-Figma title, meta, H1 | none for Figma | unknown | Implies a difference; no Figma statement sourced yet. Checkpoint 3 rule added: source every Figma statement before the page is written. | Source each Figma statement before the vs-Figma page is written. |
| 23 | Help link: Set up your design system in Claude Design | landing outcome 1 | S11 (offers list) | unknown | Not opened in rounds 2 or 3. | Open the article before launch; no copy change. |
| 24 | See how limits apply on Free, Pro and Team plans | usage meta | S3; S4 | pass | Promises an explanation, no figure. | none |
| 25 | Claude Design for teams | H3, keyword | P4; S1; S4 | pass | In every plan; Team plan 2 to 150 seats. | none |
| 26 | Problem line: "Every deck and one-pager your team makes has to look like the rest of your brand." | landing problem line | none needed (framing) | pass | No product fact, competitor, buyer or number. | none |
| 27 | H6 "A first version, on brand" | shared RSA headlines | P3; S1 | pass | Fragment of P3, word for word. | none |
| 28 | hook_why and 07-F5: one HN commenter compares Claude Design for a PM with a designer using Figma (one comment) | 07-copy.json data.hook_why and key_findings 07-F5 (story text, not ad text) | S5 (HN comment: "Me and my product manager using Claude Design vs. A designer using Figma."); 04-F10 | pass | Round 2 fail (07v-F18) fixed: the sentence now says what the one comment shows. The second sentence of hook_why ("No competitor ad sells decks from the buyer's own design system") is an inference from 06-F5 and was not re-checked this round (see Gaps). | none |
| 29 | Guest-post byline "Claude Design product team, Anthropic" | 07-copy.md guest posts; SEO rules in copy.json | none (role to be named by Anthropic) | unknown | Role not sourced; not a personal profile. New in round 3, not yet checked against a source. | Anthropic names the role before any guest post is pitched. |

## Brand fit

- Address form: "you" throughout. Pass.
- Tone and terms: plain product-page register; no superlatives, emoji or exclamation marks. Pass.
- Flags carried (not fails): the landing problem and sub run longer than the brand's usual sentence length; "decks" is open (row 2); US spelling inside the P16 quote is kept.
- Round 3 changes add no new brand issue.

## Rules check

| Rule | Result | Note |
|---|---|---|
| One CTA per asset | pass | Only action is "Book a team demo". H6 is a noun phrase; H12 names the same offer. |
| One CTA on the landing page | unknown | Page not built; final URL NEED; inline help link is a reading link (row 23). |
| CTA matched to goal | pass | Demo request = MQL event (06-D2). |
| A and B differ only in the test variable | pass | Hook fields only (see Round 3 checks). |
| Character limits | pass | D1 A 78, B 75; LinkedIn intro A 116, B 113; H1 29; H6 25; paths 13/9 (14/10 with slash). |
| Consent line on the form (UK GDPR) | pass | On LinkedIn form and landing; box unticked; link opens. |
| Privacy notice covers demo-form data | unknown | No form section in the policy (row 17). Legal review. |
| No misleading claims | pass | Round 2 fail cleared (row 28). Published ad, landing and post text was clean. |
| No unfair competitor comparison | unknown | No competitor in ad text; vs-Figma page has no sourced Figma statement (row 22). |
| No competitor named in ad text | pass | Figma only in keywords and the vs-Figma SEO copy. Canva not in copy. |
| No superlatives without proof | pass | None. |
| Advertising law (UK) | unknown | not found in inputs §5. Assumption flagged for legal review; not checked. |
| Advertising law (US) | unknown | not found in inputs §5. Assumption flagged for legal review; not checked. |
| No customer proof (standing) | pass | User ruling R13 at checkpoint 3: the only quote is a partner quote, labelled as such. |
| No usage allowance claim (standing) | pass | P15, no figure. |
| Ads never name Figma (standing) | pass | Keywords and SEO only. |
| Demo: no length or response promise | pass | None in copy. |
| Nothing points to claude.ai/design | pass | Negative keyword only. |
| Earlier-run fails not repeated | pass | No sales material, uploads, admin lock, allowance or paragraph 3 difference. |

## Research spot-check

Carried from round 1 (research files unchanged; no refetch):

| File | Claim | Source | Result | Note |
|---|---|---|---|---|
| 04-market | LinkedIn B2B SaaS median CPC $11.04; CPL $193 / $346; click-to-lead 5.9% | S7 | pass | Page shows all three. |
| 04-market | UX Design Weekly sponsored link $500 to 35,000+ subscribers | S8 | pass | Sponsorship price shown; no open rate. |
| 04-market | Position 1 CTR 3.6% with AI answer vs 22.6% without | S9 | pass | Dated 2026-09-22. |
| 01-competitors | UK is Figma's largest European market by weekly active users | S10 | pass | Q2 2026, dated 2026-09-29. |
| 05-brand | claude.ai/design stays open until December 14, 2026 | S1 | pass | Word for word. |

## Gaps

- **Outside copy, unknown:** 06-strategy.md line 67 still says PMs need decks, one-pagers and mockups without waiting for a designer. It is labelled inferred from one comment, but the strategist should reword it to that comment's basis before the front page shows it. Not a copy fail.
- **Strategy wording:** 06-strategy.json data.message still lists mockups; the copy dropped mockup (07-D3). Not a copy fail; the strategist may align.
- **Story text not re-checked:** the second sentence of hook_why ("No competitor ad sells decks from the buyer's own design system") rests on 06-F5 and was not re-checked this round.
- **Evidence trail:** 07-copy.evidence.json 07-F3 keeps the P7 Netlify text as background (snippet_unverified). Not in any copy field.
- **Open, not fails:** Decks (closed by user ruling, unknown); consent on form data; unsubscribe; US and UK advertising law (assumptions for legal review); Figma statements (rule added, sourcing pending); help link; guest-post byline role; landing page not built.
- **NEED:** sales confirms demo offer, contact step and UK staffing; landing final URL; legal review of consent, unsubscribe and advertising law.
- **Live pages:** no refetch in rounds 2 or 3. Re-check P3, P4, P6, P7, P13, P15, P16 and P17 on the live pages before launch.

## Round 2 (history, superseded)

Round 2 verdict was rework on one fail (row 28, story text). Round 2 counts were 21 pass, 1 fail, 6 unknown (claims) and 15 pass, 1 fail, 6 unknown (rules). Round 3 changes: row 28 fail to pass; the rule "no misleading claims" fail to pass; "no customer proof" unknown to pass (user ruling R13); new row 29 (byline) unknown. Recounts of 75 and 113 were confirmed in round 2 and still hold.

## Sources

1. S1 Claude Design product page, https://claude.com/product/claude-design, undated, accessed 2026-11-28
2. S2 Introducing Claude Design by Anthropic Labs, https://www.anthropic.com/news/claude-design-anthropic-labs, 2026-04-17, accessed 2026-11-28
3. S3 Get started with Claude Design (help center), https://support.claude.com/en/articles/14604416-get-started-with-claude-design, undated, accessed 2026-11-28
4. S4 Claude pricing, https://claude.com/pricing, undated, accessed 2026-11-28
5. S5 Hacker News thread on Claude Design (mirror), https://hn.nuxt.dev/item/47832366, undated (about April 2026), accessed 2026-11-28 (one buyer comment)
6. S6 Anthropic Privacy Policy, https://www.anthropic.com/legal/privacy, effective 2026-09-10, accessed 2026-11-28
7. S7 SaaS Hero: 2026 LinkedIn Ads CPA benchmarks, https://www.saashero.net/strategy/2026-linkedin-ads-cpa-benchmarks/, 2026-01-30 (updated 2026-11-14), accessed 2026-11-28
8. S8 UX Design Weekly sponsorship, https://uxdesignweekly.com/?p=270, undated, accessed 2026-11-28
9. S9 First Page Sage: Google CTR by ranking position, https://firstpagesage.com/seo-blog/reports/google-click-through-rates-ctrs-by-ranking-position/, 2026-09-22, accessed 2026-11-28
10. S10 Figma blog: London office expansion, https://www.figma.com/blog/london-office-expansion/, 2026-09-29, accessed 2026-11-28
11. S11 Anthropic brand file, companies/anthropic/brand.md, 2026-11-28
12. S13 Copy, runs/example-claude-design/07-copy.md and .json (round 3), 2026-11-28
13. S16 Round 1 verifier, runs/example-claude-design/raw/07-verify-r0.json, 2026-11-28
14. S18 Market research, runs/example-claude-design/04-market.json, 2026-11-28
15. S20 Strategy, runs/example-claude-design/06-strategy.json and .md, 2026-11-28
