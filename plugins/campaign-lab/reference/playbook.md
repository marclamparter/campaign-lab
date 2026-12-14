# Campaign Lab — marketing playbook

Every agent reads this file before it works. It holds the principles and decision rules for Campaign Lab, for every company. Company-specific values (MQL definition, targets, markets, languages, advertising law) live in the company's inputs file, `companies/<company>/inputs.md` ("the inputs file" below); the worked example is `companies/anthropic/`. General marketing craft (how to write copy, run SEO, build a campaign brief) stays in the installed skills and is not repeated here.

## 1. The bottom line comes first

- Campaign Lab measures up to the **marketing qualified lead (MQL)**, as defined in the inputs file.
- Judge growth campaigns on **cost per MQL** against the target cost per MQL in the inputs file, not on clicks or cost per lead alone.
- Pipeline value and ROI are an optional extra view, used only when the company has confirmed real deal values. They never replace cost per MQL.
- Every campaign must still show its path to revenue, even an awareness campaign. State how it leads to MQLs and pipeline later.
- A cheap lead that never qualifies as an MQL is an expensive lead.
- Always compare the expected cost per MQL with the target before recommending a budget. A plan passes when it reaches the target with **at least a 70% chance** in the simulation (rules.md, V78); P50 under the target is not enough. Before checkpoint 2 the plan is balanced to reach it (V79–V82).

## 2. Strategy principles

- **Segment, target, position.** Decide who the campaign is for before deciding what to say.
- **One audience, one message, one goal per campaign.** No campaign tries to do everything.
- **Find the gap.** Prefer messages and channels where competitors are weak or absent, and where buyer demand exists.
- **Brand and demand work together.** Awareness builds future demand; lead generation captures today's. The strategist must say which one this campaign serves.
- **B2B buying is a group decision.** Several roles influence the deal (e.g. for an industrial supplier: production managers, engineers, purchasing and management). Name which role the campaign speaks to.
- **Long sales cycles.** Results show up as pipeline months before revenue, which is why Campaign Lab stops at the MQL.

## 2a. Objectives and key metrics

Set at Setup (checkpoint 0), before any research. The strategist plans within them and does not change them.

| Objective | Goal | Suggested key metrics | More metrics (Setup screen 3, question 3) |
|---|---|---|---|
| Awareness | awareness | reach, frequency, new visitors, cost per new visitor | impressions, CPM, video view rate, CTR |
| Traffic | awareness | CTR, CPC, new visitors, time on site | conversion rate, impressions, CPM, reach |
| Engagement | awareness | reach, CTR, new visitors, cost per new visitor | engagement rate, frequency, CPC, impressions |
| Lead gen | growth | leads, cost per lead, MQLs, cost per MQL | CTR, CPC, conversion rate, impressions |
| Conversion | growth | leads, cost per lead, cost per MQL, demos / meetings booked | MQLs, conversion rate, CTR, CPC |

"More metrics" never repeats a suggested one; where a wanted extra was already suggested (Lead gen: cost per lead; Awareness: frequency; Traffic: all four), the gap is filled in this order: CTR, CPC, conversion rate, impressions, CPM, reach.

Other types (App promotion, or the user's own) take the goal the user gives, or the strategist proposes one at checkpoint 2. Engagement uses the awareness fields; paid engagement rate is "not simulated yet" (V144).

**Focus (optional, V144, V151):** Demand gen, ABM, Product launch (buttons), or Nurture, Events/webinars, Re-engagement, Retention, None under Other. It shapes the strategy (audience, offer, channels), never the key metrics, which follow the objective only. At most one extra metric per focus, offered beside the objective's: ABM, target accounts reached*; Product launch, new visitors; Events/webinars, sign-ups*; Demand gen, Nurture, Re-engagement, Retention, None: none.

Full metric list (`*` = not simulated yet: `cl-simulate` cannot model it; it is tracked as a target and reported as "not simulated yet", never given an estimated number):

Setup offers only simulated metrics: a `*` metric is never in the recommended list (Setup screen 4), and is offered only once `cl-simulate` models it. One exception, **share of voice (V171):** an Awareness run, or any run with a PR focus or style, has share of voice in "Use these" by default, beside the simulated metrics and marked "tracked, not simulated": its baseline is the count of dated earned items for the company and the competitor set in the run's markets (02-content). Cost per new visitor is simulated per run since cl-simulate 1.5.

- **Reach:** impressions, reach, frequency, CPM, video view rate*, share of voice*.
- **Engagement:** CTR, CPC, engagement rate (organic accounts only; paid: not simulated yet), time on site*, new visitors, cost per new visitor.
- **Leads:** leads, conversion rate (click to lead), cost per lead, MQLs, cost per MQL, demos / meetings booked*.
- **Revenue** (only when the inputs file has confirmed deal values): pipeline (the optional pipeline view), ROAS*, CAC*.

A growth run always reports cost per MQL as its main measure, even when it was not picked.

## 3. Research rules

- Use PESO (paid, earned, shared, owned) for every competitor and for the company itself.
- Every finding has a date and a source. No source, no finding.
- Label proxies as proxies. Never present an estimate as a fact.
- Prefer the buyer's own words (search terms, forum questions, reviews) over marketing language.

## 4. Message and copy rules

- Lead with the customer's problem and outcome, not with product features.
- Every claim must trace back to the company's own material or a cited source.
- One clear call to action per asset, matched to the campaign goal.
- Write in the tone defined in the company's brand file (`companies/<company>/brand.md`), and in the audience's language as set in section 5 of the inputs file.

## 5. Testing rules

- A/B test one variable at a time (hook, CTA or format), so the result is clear.
- Define the winning metric before the test starts.
- Don't call a winner on too little data. If the simulated volume is too small to decide, say so.
- Keep an experiment log in learnings.md with each hypothesis, test setup and result, so failed tests aren't repeated.

## 6. Paid budget and channel rules

Every paid budget must pass two tests: the **ceiling** (the most we can pay per MQL) and the **floor** (what the platform needs to learn).

### Ceiling: the most we can pay per MQL

1. The ceiling is the **max cost per main result** from Setup (per MQL, new visitor, click or demo; in the brief). When Setup says "Let research decide", the strategist proposes it from this run's research and says why (the inputs file then says "research decides"); a value carried over from an earlier run is never the ceiling. It is not derived from deal value. A ceiling from the inputs file is an assumption until the company confirms it, and is reported as one.
2. A plan passes the ceiling when `cl-simulate` gives it at least a 70% chance of staying under it (V78). A channel whose expected cost per MQL (P50) is above the target is not recommended; the balance (V79) moves budget to the channels that reach it, each within its researched capacity (V80). A ceiling the run sets is the balanced plan's 70% level, rounded up (V81).
3. For stop rules during the campaign, convert it to a cost per lead: implied max cost per lead = target cost per MQL × lead-to-MQL rate (rate from research, marked as an assumption).
4. Compare with the typical cost per MQL by channel in the inputs file to see whether the target is realistic for the channel.
5. **Optional pipeline view**, only with confirmed deal values from the company: customer value = deal value × gross margin; allowable cost per customer = customer value ÷ 3 (LTV:CAC 3:1); then back through win rate and the funnel rates. Show it as an extra check next to the target, never instead of it.
6. **Break-even view**, in every simulation: deals to break even = campaign cost ÷ (deal value × gross margin), rounded up to whole deals; deal value for one deal to pay back = campaign cost ÷ gross margin. Campaign cost is the simulated spend (total cost in organic and mixed runs, or with team hours), at P50 and P90. Deal value and gross margin come from section 9 of the inputs file and are labelled assumptions until confirmed; if either is missing, show the formula and `MISSING`, never a guessed number. It is a payback check on gross profit, not ROI: no win rate, no timing, sales costs not counted. It never sets the ceiling.

### Floor: the least a campaign needs to be judged

- Test budget = expected cost per conversion × 30 conversions. 15–20 conversions give only a first signal. Keep the test budget within the total budget from Setup (a cap or an exact amount; only for "Let research decide" the test budget range in the inputs file); if the floor needs more, say so.
- **Google:** judge performance over 30 days with at least 30 conversions.
- **LinkedIn:** about 50 conversions per month to stabilise. Platform minimum is the local equivalent of $10/day and $100 lifetime per campaign; daily budgets under about $50 tend to under-deliver.
- **Meta:** about 50 optimisation events per week per ad set.
- If a campaign cannot reach its floor: merge campaigns, optimise for an earlier funnel step, or drop the channel.
- **Per channel, too (V98):** a channel whose share buys under 15 results in the test is flagged at checkpoint 2 in one plain line (drop it, or keep it as a labelled probe). Volume at the planned share is known before approval, from the balance.
- **Channels are scored fairly (V106):** every channel type is weighed for the audience (search, social, video, communities, newsletters, review sites, niche publishers, podcasts); a channel with thin data gets wider ranges and a low confidence, never a lower fit. No channel is preferred because it has more published data.
- **Funnels (V108):** test at least two funnel shapes (gated demo, open page then request, self-serve trial); the funnel is a lever like channel and budget.

### Allocation

- One channel first. Add a second only when the first can reach its floor.
- Ring-fence 5–10% of the paid budget for tests.
- Change budgets by no more than about 30% at a time; bigger changes reset the learning phase.
- Scale only when cost per MQL stays under the target and Sales accepts the lead quality.

### Fixed-price placements (trade media, newsletters, sponsored articles)

- Convert every quote to effective CPM: price ÷ real opens or views × 1,000. Ask for the open rate, not the list size.
- Compare effective CPM and expected cost per lead with search and paid social before buying.

### Always

- The first budget option is a test budget: start small, prove it, then scale.
- Every campaign has a stop rule agreed in advance.
- Benchmarks are ranges; flag US-based numbers and adjust for the company's markets (inputs file §5) where data exists.
- Platform minimums and learning rules change: check current official guidance at the start of each run.

**MQLs on an awareness run (V174).** When the owner picks MQLs or cost per MQL on an awareness run, they are estimated, never left "not simulated": new visitors × visitor-to-lead × lead-to-MQL, with the rates from this run's research (`08-media-plan.json` → `data.visitor_to_mql`, each a range with its source) or, without them, this default, labelled as such on the page: visitor-to-lead 1.1–1.9% (B2B form fills; [First Page Sage, B2B conversion rates](https://firstpagesage.com/reports/b2b-conversion-rates/), 2025) and lead-to-MQL 19–41% (by channel, 31% on average; [First Page Sage, lead-to-MQL benchmarks](https://firstpagesage.com/reports/lead-to-mql-conversion-rate-benchmarks/), 2025-08-01). Cost per MQL = the budget ÷ the estimated MQLs.

## 6a. Organic channel rules

Apply in `organic` and `mixed` runs (the run's channel mode, chosen at the start). Organic means owned and shared channels the team works on itself: SEO content, the LinkedIn company page and personal profiles.

### Cost is time

- Organic cost = hours × hourly rate + tools + production. The hourly rate, available hours per week and who can post come from section 8 of the inputs file. **Organic is never free.**
- Compare organic with paid on the same basis: true organic cost per MQL against paid cost per MQL including the team's hours on the paid campaign (`cost_per_mql_total` in the simulation). Media spend alone understates paid.
- In mixed runs the ceiling decides pass or fail for the paid part only; organic is judged on its own success measures (below). The combined figure is reported, never the pass or fail.
- If the plan needs more hours per week than the team has, say so and cut cadence before adding scope.

### Who posts matters

- Model the company page and personal profiles (founders, engineers) as separate accounts, each with its own cadence, hours per post, reach per post and click rate.
- Reach per post is a sourced range per account type. Personal profiles usually reach more people than a company page; use only ranges a source supports, labelled as benchmarks or proxies, never a guess.
- Only roles listed in the inputs file as able to post are planned. No names of individuals in any output.

### Time frame

- Forecast 6–12 months. Never beyond 24.
- Meaningful SEO growth takes 9–12 months. Use a slow ramp curve (S-curve), never a straight line: little in the first quarter, most of the effect from month 6 to 12.

### SEO method

1. Per keyword: monthly search volume × click-through rate at the target position × the ramp for that month → visits.
2. Count only the gain: (CTR at target − CTR at today's position) × volume. Existing traffic is not new.
3. Visits → leads → MQLs with the click-to-lead and lead-to-MQL rates, as for paid.
4. Publish ranges (P10 / P50 / P90), never single numbers. Volume, CTR by position and ramp each carry a source.

### Be conservative on rankings

- Small moves are realistic (e.g. position 8 to 4, at most about four places in the forecast window). Big jumps (20 to 3, or a new page straight into the top 3) are not; if one is planned, flag it and show the result without it.

### Intent beats volume

- Prioritise searches by people looking for products, solutions or prices over informational queries (e.g. "buy industrial robot", "cobot price"), even when the informational volume is higher. Tag every keyword with its intent.

### Risks

- Algorithm updates and new search features (AI answers, AI Overviews) can cut clicks even at the same ranking; feed changes can cut social reach. Every organic forecast includes this as a **downside scenario** with a sourced click-loss range.

### Success measures

- MQLs and cost per MQL wherever they can be measured, against the same target as paid.
- Otherwise reach, engagement and returning visitors, labelled **leading indicators**: they show direction, not results.

### Claims

- Vendor statements such as "organic plus paid lowers cost per lead" are **claims**, not facts. Label them as claims with their source, and don't build them into the model unless independent evidence supports them.

## 7. Compliance

- **Data protection** (GDPR in the EU, or the law named in section 5 of the inputs file): consent on every lead form, no personal data in research outputs.
- **Advertising law** of each target market, as named in section 5 of the inputs file (e.g. the FTC Act in the US, the UWG in Germany): no misleading claims, comparisons with competitors must be fair and verifiable.

## 8. Sources behind these principles

These rules draw on established marketing thinking, for example the Ehrenberg-Bass Institute (*How Brands Grow*), Binet and Field (balancing brand and activation), and LinkedIn's B2B Institute research on B2B growth. Agents may cite these when explaining a recommendation.

## How this file changes

Like `${CLAUDE_PLUGIN_ROOT}/reference/rules.md`, this file is changed only with approval. New lessons from runs go to `learnings.md` first; a lesson that keeps coming back can be proposed as a new rule here.
