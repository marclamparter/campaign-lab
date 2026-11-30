# Step 5: Brand audit

- Agent: brand-auditor
- Run: runs/example-perplexity-search-api
- Written: 2026-11-30
- Status: partial (LinkedIn, YouTube, X, Reddit skipped under RV1; homepage unreadable; no newsroom found)
- Full file: `companies/perplexity/brand.md`

## Summary

- Product: Perplexity Search API (`search-api`) on the Perplexity API Platform (Agent API, Search API and five more behind one key). Note: Sonar was retired on 27 Sep 2026 [S7] (05-F1).
- Positioning: "Real-time, web-wide research and Q&A capabilities for your products." Tone is confident, technical and benchmark-led [S1] (05-F2, 05-F8).
- Proof strength for the product: mixed. Pricing and tooling are current; performance claims are vendor benchmarks against the earlier API (dated); no customer quote or case study; sign-up credit amount and startup program unconfirmed (05-F4, 05-F5, 05-F6).
- 16 developer offers found, all self-serve and in English (no language gap); only the console sign-up, Stripe and AWS routes involve an account or payment (05-F7).
- MQL risk: an MQL is a sign-up that buys credits (a lead is an API sign-up with an API key); sign-up credits do not unlock the Agent API, so the purchase step needs a clear path (05-F5).
- Competitor line is filled (all 10 competitors, by segment).

## Findings

Under Brand and Products in `companies/perplexity/brand.md`; each carries its source and quote in `05-brand.evidence.json`.

- 05-F1 Earlier API retired, replaced by Agent API [S7], [S15]. Observed.
- 05-F2 Positioning and "seven APIs, one key" [S1], [S2]. Observed.
- 05-F3 Narrative: fixed tiers of the earlier API, stitched stacks → one effort-based surface → primitives [S15], [S9]. Observed (summarised by the fetch tool).
- 05-F4 Benchmarks (vendor-published) Agent API vs the earlier API [S8], [S17]. Observed; vendor claim; dated (P4, P5).
- 05-F5 Pricing and billing: pay as you go, Search API $5.00 per 1K, sign-up credits unlock nothing paid, usage tiers [S4], [S6], [S9], [S11]. Observed.
- 05-F6 Customers shown as logos only [S3]. Observed; weak as proof.
- 05-F7 Developer offers list [S3], [S10], [S12], [S13], [S14], [S22], [S23], [S24]. Observed.
- 05-F8 Tone examples [S1], [S3], [S16], [S17]. Observed.
- 05-F9 Startup program unconfirmed; hackathons not current [S26], [S27], [S28], [S30]. Inferred from conflicting sources.
- 05-F10 Community channels: GitHub 63 repos (SPACE 2,166 stars), Hugging Face 31 models [S20], [S21]. Observed.
- 05-F11 Inconsistencies: earlier-tier-to-effort mapping differs across pages; retirement wording differs [S7], [S15], [S25]. Observed.
- 05-F12 Blog cadence active, latest 2026-11-25; no newsroom [S18]. Observed.

## Gaps

- Consumer homepage unreadable; perplexity.ai/about 404; no newsroom.
- LinkedIn, YouTube, X, Reddit: From public data. Connect LinkedIn Community Management API, YouTube Data API v3, X API and Reddit Data API for more depth. Links saved in the brand file.
- Sign-up credit amount; startup program terms; whether sign-up credit works on the Search API.
## Sources

See `companies/perplexity/brand.md` Sources (S1 to S30) and `05-brand.json`.
