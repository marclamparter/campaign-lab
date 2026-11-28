# Activity score (R2): content analyst

Measures how much visible effort a competitor puts into each channel. It is a **proxy** for marketing investment, not a measure of reach or results. Say so in the output.

## Windows

- Social, owned content, ads: last 90 days, with the last 30 days shown separately.
- PR and trade media: last 12 months.
- Weekly watch: last 7 days against the baseline.

## Per channel

**Volume (V):** original pieces per month in the window (reposts and reshares don't count). Record the raw count and the period.

**Quality (Q), 1–5:** average of five criteria, each 1–5, on a sample of up to 5 recent pieces:

| Criterion | 1 | 3 | 5 |
|---|---|---|---|
| Depth | Announcement, no substance | Explains a use case | Teaches; data, specs, how-to |
| Proof | No evidence | Logo or quote | Named customer result with numbers |
| Format effort | Text or stock image | Custom image, short clip | Produced video, tool, report, demo |
| Relevance | Off-topic for the company's buyers | Partly relevant | Speaks directly to the company's target buyers in its markets (inputs file) |
| Response | No visible engagement | Some likes and comments | Strong engagement or pickup relative to account size |

**Trend (T):** last 30 days vs the 90-day monthly average: −1 (falling, < 0.7×), 0 (steady), +1 (rising, > 1.3×).

**Channel score** = log2(1 + V) × Q + T. Using log2 stops one high-volume channel from swamping the rest.

**Competitor score** = sum of its channel scores. Show both.

## Spikes

Flag a channel when its last-30-day volume is ≥ 2× its 90-day monthly average, or when a single piece gets clearly outsized response. Say what the spike was about (launch, trade fair, funding, campaign).

## Recording

For each channel: V with period, Q with the five sub-scores, T, the sample links, and the date checked. A missing channel is "none found [date]", not zero effort.
