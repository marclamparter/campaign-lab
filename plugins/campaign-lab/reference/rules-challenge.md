# Campaign Lab — rules: Phase 2 — The challenge and checkpoint 2

The coordinator reads it before the challenge, the bolder options' balance and checkpoint 2. Rule IDs are the same as before the split (`rules.md`, Rule files).

## Plan balancing and the 70% bar (1.2)

Design and evidence: `docs/research/key-metric-targets.md` and `docs/research/plan-balancing.md`. Each rule names its source; a rule with no outside source says "design choice" or "owner's decision".

- **V83. Checkpoint 2 shows a plan that works, with at most three choices; "won't be hit" only for a target the owner keeps.** A plan that reaches 70%: one line "Reaches the target: X% chance under €T per <result>, about N <results>", then one line per change the balance made, with its reason and source; no warning. Locks that rule it out: one short block (what can't be reached, the best the locks allow, the smallest change per lock), then at most three choices, the recommended first, each reaching 70% except "Keep my target", which is last. Kept: the choice is recorded (`state.json` checkpoint answer, `10-recommendation.json` → `data.target_kept`), and the final card says it once: "Won't be hit at €1,333 (52%), kept at checkpoint 2. 70% target: €1,992". No chart, table, step or other page shows a pass or fail label. A run made before balancing shows its chance and its 70% target, without a label. *Source:* owner's decisions, 2026-12-04. Why: the first 70% design printed "won't be hit" at checkpoint 2, checkpoint 4 and on the card; a balanced plan needs none.

## The focused run (1.2): speed and quality

From the xAI full run (2026-12-04, 1.2.0-dev.3): 105 minutes of machine time against a 32-minute estimate (`docs/research/speed-and-quality.md`, measured from the session transcripts). The purpose above judges each rule; runs from 1.2.0-dev.4 on follow them. Tests: `tests/test_focus.py`, `tests/test_sim_focus.py`, `tests/test_render.py`.

- **V98. The balance shows each channel's results at its share and flags channels that buy too few.** Under the floor (15 results, playbook §6) a channel gets a plain line: "LinkedIn: 30% (€8,100) buys about 6 enquiries; under the 15 needed to judge it. Drop it or keep it as a probe." *Source:* LinkedIn's share was found weak only at step 8.
- **V100. Options differ in what matters.** Two options count as different only in channel set, budget (20% or more) or duration (25% or more); otherwise one is shown. *Source:* design choice, from the purpose (compare a few real options).

## The leaner run (1.2): from the Cohere run

From the Cohere full run (2026-12-05, 1.2.0-dev.6): 93.7 minutes of machine time without the Mac's sleep, against 60 for Full (`docs/handover.md`, measured from the session transcripts). The owner said yes to these fixes on 2026-12-06: efficiency, not more features. Numbers live in files written by code; judgement lives in agent files. Full keeps every check. Runs from 1.2.0-dev.7 on follow them. Tests: `tests/test_speed3.py`.

- **V131. A channel far over the target is flagged at checkpoint 2.** When the balance's P50 cost per result for a channel at its share is over 1.5 times the target, `cl-check-step` flags it (soft) with V98's words: "drop it" or "keep it as a probe". *Source:* in the Cohere run Google was far over the target and was flagged only at checkpoint 3; 1.5 is a design choice.

## Challenger (1.1)

Built from the mock-up (`docs/challenger-checkpoint-mockup.md`) after the user approved it. Tests: `tests/test_challenger.py`, names starting with the ID.

- **V45. A challenger between the strategist and checkpoint 2.** `agents/challenger.md` reads only this run's files (no web tools; the guard lets it write only `06a-challenge.*`), flags each choice the plan makes that its own research contradicts (with the finding's ID) and proposes 1–2 bolder options that change channels, offer or hook, each with its cost per result from the research. `cl-check-step` checks the shape. Why: at checkpoint 2 of the Perplexity run the user had to replace the plan's Google Search pick with the research's cheaper channels by hand.
- **V46. Opus, at most 15 turns (V124; was 10), timed like every agent.** So the run stays near its time target; its pass is recorded in `steps.06a-challenge.passes` (V41).
- **V47. Checkpoint 2 shows the plan and the bolder options side by side** (channels and split, offer, hook, cost per result, why bolder, risk) and asks `questions.json` → `challenge`: Approve the plan, Take bolder 1, Take bolder 2, or Other. A bolder pick goes to the strategist's narrow pass.
- **V48. If the plan already follows the evidence,** the challenger says so in one line and adds no options (checked); the checkpoint then asks its usual question.
