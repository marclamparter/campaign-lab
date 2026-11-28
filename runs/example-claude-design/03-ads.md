# Step 3: Ads (ads analyst)

- Agent: ads-analyst. Run: runs/example-claude-design. Written: 2026-11-28. Status: **partial** (no country split on LinkedIn, no first-seen or run length for competitor ads, Google 30-day split not read, Meta excluded).
- Company anthropic, product claude-design, mode mixed. Region: US first, then UK. Libraries read in Claude in Chrome, read only: LinkedIn Ad Library (last 90 days), Google Ads Transparency Center (US, any time).

## Summary

- Gaps from step 1 filled: Adobe, Bolt, Lovable (Google), v0 (Google), Stitch (Google and LinkedIn) now have first-hand library reads.
- Adobe pushes a team bundle on LinkedIn: Acrobat plus Adobe Express Premium, "Save 31%" [S2]. Its account runs 16,692 ads in 90 days across all products (proxy, name match) [S1].
- Bolt.new runs 147 LinkedIn ads aimed at non-developers (business owners, PMs, agencies) with "Sign Up" and "Book a 1:1" CTAs [S3]. About 300 Google US ads under StackBlitz, Inc. (any time) [S10].
- Lovable has about 2K Google US ads (any time), video among them [S8]. v0.app and Google Stitch show 0 Google US ads [S9, S11]; no Google-owned Stitch ad on LinkedIn [S14].
- Anthropic's own Claude Design ads: 22 LinkedIn matches in 90 days. The one detail page read ran 2026-04-17 to 2026-06-30 [S6, S7].
- Still no competitor ad found that sells "on-brand from your own codebase and design system" to non-designers (inferred opening).

## Reused from the baseline (earlier internal run (03-ads.json), same day)

Figma LinkedIn (3,123 name matches; code-to-canvas, Weave, Sydney Makeathon), Canva LinkedIn (Cut Through report, Canva MCP), Lovable LinkedIn (431; "Be campaign ready, faster"; Zendesk/Workday/adidas message ad), Vercel LinkedIn (227; enterprise security, re:Invent), Figma Google US ~600 and Canva Google US ~20K [S17-S22]. Not re-read this run.

## Ad activity table

LinkedIn counts are name or keyword matches for the last 90 days, all countries (a country filter could not be applied; see Gaps). Google counts are approximate ads for the domain, US, any time. All are proxies. "New in 30 days", "longest run" and formats beyond what is stated: unknown.

| Segment | Competitor | LinkedIn (90d) | Google US (any time) | Formats seen | New 30d / longest run |
|---|---|---|---|---|---|
| Design platforms | Figma | 3,123 (reused) [S17] | ~600 (reused) [S21] | single image/video, event | unknown |
| Design platforms | Canva | not counted (reused) [S18] | ~20K (reused) [S22] | document, single image | unknown |
| Design platforms | Adobe | 729 US-keyword "Express" matches [S2]; 16,692 whole account [S1] | express.adobe.com 0 [S13] (Express sits on adobe.com, so weak) | single image, document carousel, event, thought-leader posts | unknown |
| AI builders | Lovable | 431 (reused) [S19] | ~2K, video seen [S8] | single image, message ad, video | unknown |
| AI builders | Google Stitch | none attributable [S14] | 0 [S11] | none | n/a |
| AI builders | v0 (Vercel) | 227 under Vercel (reused) [S20] | v0.app 0 [S9] | single image | unknown |
| AI builders | Bolt | 147 [S3] | ~300 [S10] | single image, video, message, job ad | job ad ran 2026-05-22 to 2026-11-28 (not a product ad) [S15] |
| Context | Anthropic (Claude Design) | 22 keyword matches of 1,209 account ads [S5, S6] | claude.com ~2K [S12] | video, single image | detail page: ran 2026-04-17 to 2026-06-30 [S7] |

## What each competitor promotes

- **Adobe (US keyword set) [S2]:** team bundle "Get Acrobat AI Assistant, Adobe Express Premium, PDF Spaces, and admin controls in one cost-effective plan." Headlines "Save More, Create More" and "Empower Teams to Do More" with "Save 31%". Offer: discount. Audience: teams and small businesses. Also "A smarter way for teams to work with documents. Try now." Observed.
- **Adobe brand governance [S1]:** executive post "How Adobe stays on brand across 36 languages": Adobe Brand Intelligence, "57,000+ Black Friday assets in 36 languages" (paraphrase). Aimed at enterprise marketing; closest rival message to Claude Design's on-brand claim. Observed.
- **Bolt.new [S3]:** "Still stitching together CRMs, booking tools, and websites that don't fit how you work? Describe what you need and Bolt.new builds it." CTA Sign Up ("Start free"). Other angles: "Take on more client work without adding headcount" (agencies), "Ship the next quarter's roadmap this sprint" and "Validation cycles kill roadmaps" (PMs), enterprise "One flat rate. Unlimited tokens. Dedicated CSM." with "Book a 1:1 with our team". Heavy repetition of 4 creatives. Observed.
- **Lovable, Vercel, Figma, Canva:** see reused baseline.
- **Anthropic (context) [S6, S7]:** "Describe what you want, and Claude builds the first version." and "Introducing Claude Design by Anthropic Labs". CTA "Learn more". Detail page: video ad, 300k-500k impressions, UK 50%, France 28%, Germany 22%; targeting English, Germany, France and others (US not listed). Anthropic's other LinkedIn ads are brand and customer stories (science, nonprofits, SoFlo Solar) [S5].

## Longest-running ads

Run length is a proxy for performance, and I read dates for only two ads: Anthropic Claude Design video (2026-04-17 to 2026-06-30, 74 days) [S7] and a Bolt job ad (2026-05-22 to 2026-11-28, 190 days, not a product ad) [S15]. The Anthropic ad ended outside the 90-day window yet was listed; treat the filter as loose. Competitor product ads: MISSING run length.

## Sponsored trade media

One search; no sponsored article, banner or newsletter placement found for Claude Design, Figma, Lovable or Stitch. Design newsletters cover these tools editorially [S16]. Not measured beyond that.

## Openings (observations only)

1. No competitor ad found that sells on-brand output built from the buyer's own codebase or design system to non-designers; Adobe's brand message is enterprise-only [S1].
2. Offers are thin: Adobe uses a price discount (31%), Bolt "Start free" and "Book a 1:1"; none found offers a team demo for 2-5 seats.
3. Google Stitch and v0 are absent from Google US paid search [S9, S11].
4. Lovable is the only AI builder with large Google US volume (~2K) [S8], so Google design-intent terms there are contested by it, Canva and Figma.
5. Anthropic's own Claude Design LinkedIn ads targeted the UK and EU, not the US [S7] (one ad read).

## Changes since baseline

New: Adobe and Bolt reads; Lovable Google ~2K; v0.app 0; Stitch Google 0; Anthropic own ads; Adobe bundle offer found (baseline had none). Unchanged: Figma, Canva, Vercel LinkedIn content.

## Retry pass 2026-11-28 (UK vs US, partial)

- Google UK (region GB, any time, ads per domain, approximate): figma.com ~400 vs US ~600 [S23]; canva.com ~5K vs US ~20K [S24]; lovable.dev ~2K vs US ~2K [S25]. Proxy counts. Reading: Lovable is equally heavy in both markets; Figma and Canva run roughly a quarter to two thirds of their US volume in the UK.
- LinkedIn country filter works with `countries=GB` (earlier pass used a form the page dropped). Figma, United Kingdom, last 30 days: 242 ads [S26]. Proxy; US figure for the same filter not read.
- Google creative detail pages (e.g. Lovable UK) show only "Last shown" and format (Text); no first-seen date and no text, which sits in an embedded frame the browser read cannot extract [S27]. So Google run length and ad text stay unreachable here.

## Gaps

- MISSING: UK split for Canva, Adobe, Lovable, Bolt on LinkedIn, and US 30-day counts for Figma (retry ran out of turns). Manual check: https://www.linkedin.com/ad-library/search?accountOwner=<name>&countries=GB (or US)&dateOption=last-30-days. Google UK for Bolt not read (https://adstransparency.google.com/?region=GB&domain=bolt.new).
- MISSING: first-seen date and run length for competitor ads (Google shows only "Last shown"; LinkedIn detail pages not opened for Figma, Canva, Adobe, Bolt, Lovable in the retry); 30-day new-ad counts except Figma UK 242 (30-day window, not "new").
- MISSING: ad text for Google ads (Figma, Canva, Lovable, Bolt, Anthropic): creative text not extractable from the page. Manual check: open the creative links from the domain pages above.
- Adobe Express on Google not isolated (express.adobe.com returned 0, but the product runs on adobe.com).
- LinkedIn counts are name matches and include look-alike advertisers; Bolt.new counts as one account.
- Meta excluded by instruction. Sponsored trade media: one search only.

## Sources

| ID | Title | URL | Published | Accessed |
|---|---|---|---|---|
| S1 | LinkedIn Ad Library, Adobe | https://www.linkedin.com/ad-library/search?accountOwner=Adobe&dateOption=last-90-days | undated | 2026-11-28 |
| S2 | LinkedIn Ad Library, Adobe + keyword Express, US | https://www.linkedin.com/ad-library/search?accountOwner=Adobe&keyword=Express&countries=US&dateOption=last-90-days | undated | 2026-11-28 |
| S3 | LinkedIn Ad Library, Bolt.new | https://www.linkedin.com/ad-library/search?accountOwner=Bolt.new&dateOption=last-90-days | undated | 2026-11-28 |
| S4 | LinkedIn Ad Library, StackBlitz (no results) | https://www.linkedin.com/ad-library/search?accountOwner=StackBlitz&dateOption=last-90-days | undated | 2026-11-28 |
| S5 | LinkedIn Ad Library, Anthropic | https://www.linkedin.com/ad-library/search?accountOwner=Anthropic&dateOption=last-90-days | undated | 2026-11-28 |
| S6 | LinkedIn Ad Library, Anthropic + keyword Claude Design | https://www.linkedin.com/ad-library/search?accountOwner=Anthropic&keyword=Claude%20Design&dateOption=last-90-days | undated | 2026-11-28 |
| S7 | LinkedIn ad detail 1392207856 (Claude Design video) | https://www.linkedin.com/ad-library/detail/1392207856 | 2026-04-17 | 2026-11-28 |
| S8 | Google Ads Transparency, lovable.dev US | https://adstransparency.google.com/?region=US&domain=lovable.dev | undated | 2026-11-28 |
| S9 | Google Ads Transparency, v0.app US | https://adstransparency.google.com/?region=US&domain=v0.app | undated | 2026-11-28 |
| S10 | Google Ads Transparency, bolt.new US | https://adstransparency.google.com/?region=US&domain=bolt.new | undated | 2026-11-28 |
| S11 | Google Ads Transparency, stitch.withgoogle.com US | https://adstransparency.google.com/?region=US&domain=stitch.withgoogle.com | undated | 2026-11-28 |
| S12 | Google Ads Transparency, claude.com US | https://adstransparency.google.com/?region=US&domain=claude.com | undated | 2026-11-28 |
| S13 | Google Ads Transparency, express.adobe.com US | https://adstransparency.google.com/?region=US&domain=express.adobe.com | undated | 2026-11-28 |
| S14 | LinkedIn Ad Library, keyword Google Stitch | https://www.linkedin.com/ad-library/search?keyword=Google%20Stitch&dateOption=last-90-days | undated | 2026-11-28 |
| S15 | LinkedIn ad detail 1270780573 (Bolt job ad) | https://www.linkedin.com/ad-library/detail/1270780573 | undated | 2026-11-28 |
| S16 | Web search: sponsored design-tool placements (no hits) | https://www.toools.design/newsletter/issues/figma-design-agent-ai-in-design-2026-motion-meditations-in-color-just-a-design-list | undated | 2026-11-28 |
| S17 | LinkedIn Ad Library, Figma (reused) | https://www.linkedin.com/ad-library/search?accountOwner=Figma&dateOption=last-90-days | undated | 2026-11-28 |
| S18 | LinkedIn Ad Library, Canva (reused) | https://www.linkedin.com/ad-library/search?accountOwner=Canva&dateOption=last-90-days | undated | 2026-11-28 |
| S19 | LinkedIn Ad Library, Lovable (reused) | https://www.linkedin.com/ad-library/search?accountOwner=Lovable&dateOption=last-90-days | undated | 2026-11-28 |
| S20 | LinkedIn Ad Library, Vercel (reused) | https://www.linkedin.com/ad-library/search?accountOwner=Vercel&dateOption=last-90-days | undated | 2026-11-28 |
| S21 | Google Ads Transparency, figma.com US (reused) | https://adstransparency.google.com/?domain=figma.com&region=US | undated | 2026-11-28 |
| S22 | Google Ads Transparency, canva.com US (reused) | https://adstransparency.google.com/?domain=canva.com&region=US | undated | 2026-11-28 |
| S23 | Google Ads Transparency, figma.com UK | https://adstransparency.google.com/?region=GB&domain=figma.com | undated | 2026-11-28 |
| S24 | Google Ads Transparency, canva.com UK | https://adstransparency.google.com/?region=GB&domain=canva.com | undated | 2026-11-28 |
| S25 | Google Ads Transparency, lovable.dev UK | https://adstransparency.google.com/?region=GB&domain=lovable.dev | undated | 2026-11-28 |
| S26 | LinkedIn Ad Library, Figma, UK, last 30 days | https://www.linkedin.com/ad-library/search?accountOwner=Figma&countries=GB&dateOption=last-30-days | undated | 2026-11-28 |
| S27 | Google creative detail, Lovable UK (Last shown Nov 28, 2026; format Text) | https://adstransparency.google.com/advertiser/AR00393402838056697857/creative/CR07702441284601905153?region=GB | undated | 2026-11-28 |
