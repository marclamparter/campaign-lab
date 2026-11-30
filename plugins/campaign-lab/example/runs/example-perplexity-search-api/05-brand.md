# Step 05: brand audit (quick update)

- Agent: brand-auditor
- Run: runs/example-perplexity-search-api
- Written: 2026-11-30
- Status: complete (quick scope: changes since the brand file's last update; LinkedIn, YouTube, X, Reddit skipped under RV1)
- Brand file: companies/perplexity/brand.md (edited in place)

## Summary

- Fast Search at $1.00 per 1K requests next to the $5.00 standard is real but not new: the changelog lists it from Sep 2026 and moved the Agent API presets to it in Oct 2026 [S9]. It is now its own proof point, P23.
- Added P24 (billing per successful request) and P25 (Context API $1.00 per 1,000 URLs). P1 to P22 unchanged.
- Fast Search is not a separate offer: it is a price point of the pay-as-you-go offer. All 16 offers re-listed, English, no language gap (copy language not set in inputs §5, English assumed).
- No developer post after 2026-11-25; no other change found. Proof strength stays mixed.
- Competitor line reset to pending (RV5). Industry and category carried over with sources.

## Findings

- **05-F1 Fast Search price (observed):** "Search API with Fast Search: $1.00 per 1K requests" next to Standard $5.00 [S4]; "Fast Search costs $1.00 per 1,000 Search API requests." (September 2026) [S9]. Not new.
- **05-F2 Billing unit (observed):** charged per successful `POST /search` request, not per query in the request [S4].
- **05-F3 Context API price (observed):** $1.00 per 1,000 fetched URLs, failed URLs free [S9].
- **05-F4 No newer posts (observed):** newest developer post is 2026-11-25 [S19].
- **05-F5 Sign-up credit unchanged (observed):** "Sign-up credits alone do not unlock the Agent API." [S9]; amount still not stated.
- **05-F6 Industry (inferred):** AI search and developer APIs [S2], [S3]. Category: search-grounded AI API for developers [S2], [S3], [S7].

## Reused

From the earlier full run (2026-11-30) (2026-11-30): positioning, narrative, tone, CTAs, audiences, P1 to P22, 16 offers, channel presence (GitHub, Hugging Face, blog), inconsistencies. Not re-checked this run: blog, GitHub, Hugging Face, docs pages other than pricing and changelog.

## Gaps

- From public LinkedIn data. Connect LinkedIn Community Management API for more depth.
- From public YouTube data. Connect YouTube Data API v3 for more depth.
- From public X data. Connect X API for more depth.
- From public Reddit data. Connect Reddit Data API for more depth.
- The console page returned only its title through the fetch tool, so the sign-up credit amount and Playground gating stay unverified.
- The date Fast Search was added is known only to the month (Sep 2026).
- Offers status is partial: most offers were not re-opened this run.

## Sources

S4 Pricing, https://docs.perplexity.ai/docs/getting-started/pricing.md (undated, accessed 2026-11-30)
S9 Changelog, https://docs.perplexity.ai/docs/resources/changelog.md (Nov 2026, accessed 2026-11-30)
S19 API platform resources, https://www.perplexity.ai/api-platform/resources (2026-11-25, accessed 2026-11-30)
S2, S3, S7 as in the brand file's Sources list.
