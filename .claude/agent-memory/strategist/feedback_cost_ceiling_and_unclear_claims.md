---
name: feedback-cost-ceiling-and-unclear-claims
description: User treats target cost per MQL as a hard channel filter and bars unclear proof points from the strategy until confirmed
metadata:
  type: feedback
---

Treat the target cost per MQL (inputs file §2) as a HARD constraint when choosing the channel, even while it is an assumption. Do not build a strategy on proof points marked `unclear` (e.g. unconfirmed savings or payback figures) or on conflicting specs.

**Why:** Checkpoint 1 of an early run (2026-11-20, rating 3/5): user said channels whose cost per MQL sits at or above the ceiling are out, even when the ceiling is an assumption, and favoured the one channel that could reach it; unverified claims are an advertising-law and credibility risk.

**How to apply:** Filter channels by derived cost per MQL vs the ceiling before anything else; use only `current` proof points; never call paid or social a competitor gap when that research was blocked.
