---
name: daily-sim-reading
description: How to read simulate.py daily output for a monitor run (percentile columns vs paths, flag days, tool limits)
metadata:
  type: reference
---

- The daily file has per_day percentiles (P10/P50/P90 of each metric across runs, cumulative) and three real runs under `paths` (p10, p50, p90 by total MQL). Per-metric percentiles are not one run; use `paths` for narrative and events.
- Daily files are about 4,000 to 4,500 lines. Read `per_day` by week, then `paths` by offset. Path blocks are about 680 lines each. `ab`, `stop_rules` and `fatigue` sit at the end of the file.
- Stop-rule events appear only in path `events` (e.g. "stop rule ... fired (pause)", "fatigue warn"). A flagged rule shows as "(flag)". `stop_rules[].trigger_day` is the percentile of trigger days across triggered runs, not a path value.
- A 3-day streak rule on cumulative values can be checked from path end totals: if cumulative MQLs by the first day of the window are at most N, cost per MQL is above threshold for every day up to the spend / N point.
- Bash in the monitor step only allows `python3 scripts/simulate.py`. Read the output with the Read tool.

**Why:** the first monitor run needed the path blocks to report stop-rule days and it was easy to mix per-metric percentiles with a single run.
**How to apply:** when writing a monitor report, label each table as per-metric percentile or path, and read the path events before stating a flag day.
