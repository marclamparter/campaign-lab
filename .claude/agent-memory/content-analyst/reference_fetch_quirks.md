---
name: fetch-quirks
description: Fetch and browser quirks for competitor content research (blogs that work, 403s, shared Chrome tab)
metadata:
  type: reference
---

- WebFetch works for blog listings with dates: figma.com/blog, lovable.dev/blog, bolt.new/blog, adobe.com/express/learn/blog, vercel.com/blog/category/v0 (no years shown). Canva newsroom: 403.
- teardown.mjs adoption needs `--github owner/repo` (not positional); no star history without GITHUB_TOKEN.
- Chrome: LinkedIn company /posts/ pages show only a logged-out Top view (2-3 posts). When the ads analyst runs in parallel, the existing tab gets navigated by it; get_page_text can return the other agent's page. Create your own tab with tabs_create_mcp first.
