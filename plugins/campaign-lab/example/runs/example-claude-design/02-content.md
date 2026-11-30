# Step 2: Content analyst

- Agent: content-analyst | Run: runs/example-claude-design | Written: 2026-11-28 | Status: **partial**
- Company: anthropic | Product: claude-design | Mode: mixed | Region: US first, then UK
- Method: activity score per `.claude/reference/activity-score.md` (V = pieces per month, Q = 1-5 rubric, T = last 30 days vs 90-day monthly average). The score is a **proxy** for visible effort, not reach or results. Scores are lower bounds: unmeasured channels are not zero.

## Summary

- Figma (14.0), Lovable (13.7) and Adobe (10.3) lead; Bolt (8.4) is next. Canva (2.3), Stitch (0.8) and v0 (0.7) score low only because their blog or social volume is thin or unmeasured [S1, S2, S3, S4].
- Figma published 13 blog posts in the last 30 days against about 7 a month over 90 days (1.8x, a rise but not a spike); nearly all are about its agent, with one named case study (1Password) and no numbers [S1].
- Bolt publishes SEO-style content for non-technical founders (7 posts from 2026-11-04 to 2026-11-19, including "v0 alternatives") [S3]. Adobe Express posts evergreen how-to design guides for marketers (10 in 14 days) [S4].
- Spikes: Adobe (MAX 2026, Nov 10), Canva (Canva MCP and Affinity for iPad in the last 30 days), Lovable (London office, Oct 29) [S10, S6, S16].
- UK: no competitor publishes UK-specific content; the UK signals are Figma's London office (2026-09-29) and Lovable's London office (2026-10-29), plus UK trade pickup (IT Brief UK on Bolt Forge) [S16, S17].
- Could not be read: X, YouTube, Reddit (blocked), Hugging Face; LinkedIn volume (only the logged-out Top view for Canva was readable).

## Activity score (grouped by segment)

Channel score = log2(1 + V) x Q + T. V is per month. Owned V uses the 90-day monthly average where the listing allowed it; earned V is events per month over 12 months.

### Design and visual-collaboration platforms

| Competitor | Owned blog | Earned (PR) | LinkedIn | GitHub | Total | Spike |
|---|---|---|---|---|---|---|
| Figma | 12.6 (V 7.3, Q 3.8, T +1) | 1.4 (V 0.33, Q 3.4) | not scored (2.1M followers, reused) | adjacent, not scored | **14.0** | no (blog 1.8x, below 2x) |
| Adobe | 8.3 (V 10, Q 2.4, T 0) | 2.0 (V 0.25, Q 3.2, T +1) | public data only | none found | **10.3** | yes: MAX 2026 |
| Canva | could not be read (newsroom 403) | 2.3 (V 0.33, Q 3.0, T +1) | not scored (2 posts visible, 2.9M followers) | none AI-related | **2.3** | yes: Canva MCP, Affinity for iPad |

### AI-native prompt-to-app/UI builders

| Competitor | Owned blog | Earned (PR) | LinkedIn | GitHub | Total | Spike |
|---|---|---|---|---|---|---|
| Lovable | 11.6 (V 9.7, Q 3.4, T 0) | 2.1 (V 0.25, Q 3.4, T +1) | not scored (603K followers, reused) | 16 repos, none notable | **13.7** | minor: London office |
| Bolt | 7.8 (V 7, Q 2.6, T 0 assumed) | 0.6 (V 0.17, Q 2.6) | public data only | bolt.new 16,612 stars, stale | **8.4** | no |
| Google Stitch | 0.8 (V 0.17, Q 3.4) | counted with owned (same events) | public data only | stitch-skills 13,831 stars | **0.8** | no |
| v0 | 0.7 (V 0.17, Q 3.2) | none found | public data only | adjacent: vercel/ai 28,266 | **0.7** | no |

Q sub-scores (depth, proof, format, relevance, response) are in the JSON. Response on owned pages is set to 3 (neutral) because engagement is not visible on listings; this is an assumption.

## Per-competitor PESO findings

### Figma
- **Owned (observed):** 13 posts 2026-10-29 to 2026-11-23, 22 in about 90 days. Topics: Figma agent (most posts), design systems, "Source material" interviews, Figma Make. Newest: "The Figma agent is now available in FigJam and Slides" (2026-11-23) [S1]. Case studies: "How 1Password uses Figma Make..." (2026-11-16) and a three-company agent post (2026-10-06); no numeric outcome visible [S1]. Quality is high on depth and format, middling on proof.
- **Earned (proxy):** Config 2026 agent coverage, TechCrunch headline dated 2026-10-14 (snippet, unverified) [S9]; London office 2026-09-29 (from step 1). Count is partial.
- **Shared:** LinkedIn followers 2.1M (reused from baseline); volume: public data only.
- **Community:** figma/mcp-server-guide 2,242 stars, 226 forks, created 2025-08-05, last push 2026-11-27 [S19].

### Canva
- **Owned:** newsroom returns 403; could not be read.
- **Shared (observed):** LinkedIn page, 2.9M followers, Top view only: a Canva MCP post 4 days old ("Introducing the all-new Canva MCP", 584 reactions) and a thank-you PDF post 1 day old (150 reactions). Volume not measurable [S6].
- **Earned (proxy):** ProSuite with Affinity 3.3 (2026-09-15/16, trade pickup across several creative outlets) [S12]; Canva AI 2.0 (2026-04-16, wide pickup, snippet) [S13]; Canva MCP open to any agent or developer, GA post undated on canva.dev [S14]; Affinity for iPad (2026-11, snippet). Canva is positioning as "the design layer" agents call, which includes Claude connectors.
- **Community:** github.com/Canva, nothing AI-related in the visible 10 (step 1).

### Adobe (Express)
- **Owned (observed):** 10 posts 2026-11-04 to 2026-11-17: design how-tos (newsletter, packaging, stickers, hero images, Amazon listing images), plus "Adobe MAX 2026 takeaways" (2026-11-10) with AI Assistant (beta) and Brand Check. No post mentions Claude or brand kit on the listing [S4]. Mostly evergreen SEO content for marketers and small business.
- **Earned (proxy):** MAX 2026 press release and trade pickup (Digital Trends, Constellation Research, eWeek; snippets) [S10, S11]. The community post says Express now works inside Claude and ChatGPT (snippet).
- **Shared:** public data only. **Community:** github.com/adobe, no Express or AI repo visible (step 1).

### Lovable
- **Owned (observed):** 8 posts in the last 30 days, 29 in the 90 days before (about 9.7 a month). Topics: security ("Find it, fix it, ship it", 2026-11-10), parallel exploration, engineering ("Lovable Realtime"), company news (Radish AI team, 2026-11-09; App Studio Atlanta, 2026-11-20; two-year retrospective, 2026-11-18) [S2].
- **Earned (proxy):** $400M round at $13.3B (2026-08-12) with many outlets [S15]; London office (2026-10-29) [S16]; Series B Dec 2025 (from search).
- **Shared:** 603K LinkedIn followers (reused); volume: public data only. **Community:** lovablelabs, 16 repos, none notable (step 1).

### Bolt (StackBlitz)
- **Owned (observed):** 11 listed posts 2026-10-21 to 2026-11-19, 7 of them in the last 30 days; the page has "Load more", so 90-day volume: public data only. Topics: idea to product, build vs buy, no-code vs AI, MVP without a technical co-founder, "5 v0 alternatives". Quality: how-to and comparison pieces, no named customers [S3].
- **Earned (proxy):** Bolt Forge for Pro users, IT Brief UK, 2026-09-17 (snippet) [S17]; Bolt Slides blog 2026-07-16 (step 1).
- **Community:** stackblitz/bolt.new 16,612 stars, 14,845 forks, last push 2024-12-17, so the open repo is dormant [S20].

### Google Stitch
- **Owned (observed):** last official posts 2026-05-19 and 2026-03-18; none in the last 90 days [S7]. Earned: March 2026 "vibe design" update covered by SiliconANGLE, Neowin, TechRadar (snippets) [S8].
- **Community:** google-labs-code/stitch-skills 13,831 stars, 1,661 forks, created 2026-01-16, last push 2026-11-28 [S18]. The repo is the most active asset in this segment.

### v0 (Vercel)
- **Owned (observed):** the v0 category page lists posts without years; latest "Introducing the new v0 API" dated 5 August (year inferred 2026), so none in the last 90 days [S5]. No v0-specific PR found in 12 months beyond the February 2026 "new v0" post.
- **Community:** v0 has no repo; adjacent vercel/ai 28,266 stars, 5,742 forks, last push 2026-11-28 [S21].

## Community and developer

| Competitor | Repo | Stars | Last update | Read |
|---|---|---|---|---|
| Google Stitch | google-labs-code/stitch-skills | 13,831 | 2026-11-28 | Active; closest to Claude Design's developer story |
| Figma | figma/mcp-server-guide | 2,242 | 2026-11-27 | Active |
| Bolt | stackblitz/bolt.new | 16,612 | 2024-12-17 | Dormant |
| v0 (Vercel) | vercel/ai (adjacent) | 28,266 | 2026-11-28 | Adjacent SDK, not v0 |
| Lovable, Canva, Adobe | none notable found | n/a | n/a | "None found" 2026-11-28 |

Anthropic's own org has 102k followers (brand file P12), well above any competitor org. Hugging Face: not searched for competitors.

## Content gaps (observations, by segment)

Compared with Anthropic's own content: no Claude Design newsroom item since 2026-04-17 and no Claude Design webinar (brand file). These are observations, not tested demand.

- **Design platforms:** Figma's 13 recent posts centre on the agent for designers; only one named customer story and no numeric outcome. Adobe's evergreen how-tos cover formats (email, packaging, listings) but not an AI prompt-to-brand workflow. Open: current numeric customer proof, and "on-brand decks and one-pagers for non-designers" content [S1, S4].
- **AI builders:** Bolt targets "alternatives", MVP and no-code queries; Lovable targets security and enterprise governance; v0 and Stitch are quiet. Nobody here covers on-brand visual output (brand identity across sites, decks and sales material) or hand-off from a design system. Bolt's "v0 alternatives" post shows the comparison-query format is in use; no "Claude Design alternatives" content was seen [S2, S3, S5].
- **UK (both segments):** no UK-specific content seen beyond office openings. UK-targeted organic content is uncontested on what was read.
- **Agent/connector angle:** Canva (MCP) and Adobe (Express inside Claude) both present as tools Claude calls; this is a partner story, not only a rival one [S6, S11].

## Changes since baseline (earlier internal run, earlier today)

- Competitor set grew from 5 to 7: Adobe and Bolt are new (scores 10.3 and 8.4).
- Method changed: baseline used a 32-day count for Figma (15 posts, score 16.0); this run uses the 90-day monthly average (7.3) and shows the 30-day count (13) separately, so Figma reads 14.0. Not a decline in activity.
- Lovable: 12 a month to about 9.7 (8 in the last 30 days); score 12.5 to 13.7 once earned is added.
- v0: 0.33 to 0.17 posts a month (recounted: 2 dated posts in 12 months); Stitch unchanged.
- Canva: LinkedIn now read (2.9M followers, MCP post); score 2.2 to 2.3.
- New GitHub numbers for Stitch, Figma and Bolt. Baseline gaps on Canva and Stitch GitHub are closed.
- **Reused:** Figma 2.1M and Lovable 603K LinkedIn followers; Stitch post dates (2026-03-18, 2026-05-19); Canva ProSuite snippet; competitor GitHub org facts and Bolt Slides (2026-07-16) from step 1.

## Gaps

- From public YouTube data. Connect YouTube Data API v3 for more depth.
- Could not be read: Reddit could not be read (blocked for agents). Links for a manual read: reddit.com/r/FigmaDesign, reddit.com/r/canva, reddit.com/r/Adobe_Express, reddit.com/r/lovable, reddit.com/r/vercel, reddit.com/r/boltnewbuilders (subreddit names not verified).
- Could not be read: LinkedIn volume for all seven; only Canva's logged-out Top view was read. The Adobe Express page read failed because the shared browser tab was navigated by another agent, so no data was used.
- Could not be read: Canva owned blog and newsroom (403); Canva earned counts are from search snippets.
- Not found: 90-day volume for Bolt (page has "Load more"); trend set to 0 as an assumption. Figma and Adobe listings may be partial.
- Not found: a US versus UK split; competitor content is global English, so none is attributed to one region.
- Earned counts are partial search samples (about 12 searches), not a full 12-month media list.

## Sources

See `02-content.json` `sources` (S1 to S23, each with URL, date and access date).
