# Mock-up: checkpoint 2 with a challenger (built in 1.1.0-dev.5: rules.md V45–V49)

**What changes.** A new agent, the **challenger** (Opus, at most 15 turns, no web search), runs after the strategist and before checkpoint 2. It reads only the run's own files: `06-strategy.json`, `04-market.json`, `01-competitors.json`, `03-ads.json`, `05-brand.json` and `ideas.md`. It does two things:

1. **Checks the plan against its own evidence.** For every choice (channel, offer, hook, budget split), it looks for a finding in the research that points somewhere else, and quotes it with its ID.
2. **Proposes 1 or 2 bolder options.** Each one changes the channels, the offer or the hook. Each is built only from findings in the run, with the cost per result the research gives and what the option risks.

It writes `06c-challenge.md` and `.json`. Checkpoint 2 then shows the plan and the challenge side by side, and the user picks one. The strategist keeps its file; a picked challenger option goes back to the strategist as a narrow pass (checkpoint notes, step 6).

Below is what checkpoint 2 would have shown in the Perplexity run, built from that run's own files. The run files have the figures; the wording is the mock-up's.

---

## In Claude Code (chat)

> **Checkpoint 2: Strategy.** Machine time: <n> of 60 min.
>
> **The plan (strategist)**
> - Goal: Lead gen. Audience: US AI engineers building agents, the engineer who picks the search API
> - Message: price and simplicity ($5 per 1,000 requests, pay as you go, one key)
> - Channels: Google Search €11,000, newsletters €7,000, €2,000 reserve, 56 days from 1 Feb 2027
> - Offer: console sign-up and key, Quickstart; a new landing page
> - Hook: A price-led vs B one key. CTA: Get your API key
> - Budget flag: about 30 sign-ups per channel, probably not 30 MQLs
>
> **The challenge (challenger): what the plan's own evidence says**
> - Google Search is likely above €110 per sign-up, over the ceiling at P50 (06-strategy risk). The research's cheapest channel was TLDR AI at about €51 per sign-up (04-market). The plan does not say why Google beats it.
> - No competitor runs developer-API search ads (03-ads: only You.com, on Meta). The paid search slot is empty, but the audience reads newsletters and Reddit (04-market channels).
> - Parallel, Exa and You.com publish "vs Perplexity" pages; Perplexity publishes none (01-competitors). The offer is a sign-up page, not an answer to the comparison buyers are already reading.
>
> | | **Plan** | **Bolder 1: where the audience reads** | **Bolder 2: own the comparison** |
> |---|---|---|---|
> | Channels | Google Search + newsletters | TLDR AI €11k + Reddit €7k, X organic | TLDR AI €8k + Reddit €7k + organic comparison pages, Hacker News |
> | Offer | Sign-up and key | Same | Ungated guide "Perplexity Search API vs Tavily, Exa and OpenAI web search" |
> | Hook | Price-led | Price-led | "Tavily, Exa or OpenAI web search? Prices side by side, sourced and dated." |
> | Cost per sign-up (research, typical) | over €110 (Google) | €51 TLDR AI, €233 Reddit | the same channels; the guide is untested |
> | Why bolder | – | drops the channel with no competitor proof | answers the comparison competitors already own |
> | Risk | over the ceiling | Reddit's learning budget (V36) at €7k | the guide needs competitor prices, sourced and dated, before launch |
>
> **Checkpoint 2: Strategy. Approve?**
> 1. **Approve the plan:** strategy as shown; go to the copy
> 2. **Take bolder 1:** the strategist redoes the channels only
> 3. **Take bolder 2:** the strategist redoes the channels, offer and hook
> 4. Other: your changes

(In the real run, the user typed bolder 1 and bolder 2 combined as their checkpoint 2 changes. With the challenger, the choice would have been one click, and the strategist's rework would have started from a known option.)

## On the dashboard

- **Rail:** a new step, **Challenger**, between Strategist and Checkpoint 2. *Found:* "3 choices the evidence doesn't back". *Suggest:* "Bolder 1: TLDR AI + Reddit".
- **Checkpoint 2 row:** "Took bolder 2" (or "Approved the plan"). The pop-up shows the three-column table above, with the picked column marked.
- **Architecture:** one box in phase 2 between the strategist and the checkpoint 2 bar, with an arrow back to the strategist labelled "picked option".

## Open points to decide before building

1. Is it always run, or only on full runs? (It adds about 3 to 5 minutes.)
2. Is it 1 or 2 options? Two gives a real choice; one is faster to read.
3. Should it also see `learnings.md`, so it can challenge with what failed in earlier runs?
4. Who writes the picked option into `06-strategy`: the strategist in a narrow pass (proposed), or the challenger itself?
