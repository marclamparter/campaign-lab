# Campaign Lab — rules: Setup (checkpoint 0)

The coordinator reads it before the Setup screens. Rule IDs are the same as before the split (`rules.md`, Rule files).

## v1 fixes (2026-11-29)

From the first KUKA run. Each fix has a test in `tests/test_v1_fixes.py` (or the test named) that fails if it comes back.

- **B2. Plain words never start a run.** "campaign lab" typed without the slash loads `skills/about`, which points to `/campaign-lab:run` and starts nothing; the coordinator stays `disable-model-invocation: true`. Why: a run is long and asks questions; it starts only when the user types the command.
- **B3. No leftover instructions in questions.** No question says how to use Other ("Your changes (type here): use Other." is gone). Why: the question tool adds Other itself; the line was noise on every screen.
- **B4. Region: Based on research / International / Other.** No Country or Region option with a follow-up. Why: the user's own words in Other carry the countries; two extra options and a second question added nothing.
- **B5. Metrics: one screen, pre-filled.** "Use these (recommended)" with the type's metrics, plus Other; the two tick screens are gone. Why: the suggested metrics are right for most runs; ticking eight boxes was the slowest part of Setup.
- **B8. Objective drives the fields.** Awareness and traffic runs use inputs §2b (max cost per new visitor or click, CPM, reach, frequency); they have no MQL fields, MQL gates or §7 merge. `cl-check-step` fails an awareness step that has them. Why: the KUKA awareness run carried MQL targets and cost-per-MQL rows it never used, and the user had to remove them at checkpoint 1.
- **E3. One source for question text.** Setup, checkpoint and rating questions live in `reference/questions.json`; the coordinator asks them word for word and the dashboard draws Setup from it. Why: question text kept drifting between the skill, the lab map and the page.
- **F1. Only simulated metrics are offered.** A metric marked "not simulated yet" is never in the recommended list; it is offered once the simulator models it. Why: offering a metric the run cannot estimate promised a number that never came.

## Setup fixes (1.0.1)

Each fix has a test in `tests/test_v1_fixes.py` whose name starts with its ID.

- **S1. Run size, then company, every run.** Setup screen 1 always asks run size first and company second; run size is skipped only when the arguments name `quick` or `full`, never because the company might be new. A new company's first run is still full; Setup says so once the company is known. Why: Setup skipped run size for a "first run" before it knew which company the run was for.
- **S2. No file paths in options.** No Setup title, hint, option label or description shows a file path or folder name (`runs/`, `companies/`, a slug, `.md`). Why: options showed folder names instead of the company's name.

## Run review fixes (1.1)

From the review of all 8 runs (learnings, ideas, LESSONS.md and the run logs). RV1 is in Research rules. Tests: `tests/test_review_fixes.py`, names starting with the ID.

- **RV4. A search-volume source is asked for at Setup** (the connections question). Without one, the market researcher spends no searches on volumes and writes `raw/04-keywords.csv` for a Keyword Planner check. Why: volumes were missing in 6 of 8 runs after many searches.

## Perplexity run fixes (1.1)

From the Perplexity Search API run (2026-11-30, 91 min, rating 4). The builder, agents and scripts are fixed, never the run's own files (the run ships rebuilt, not rerun, as the third example). Tests: `tests/test_perplexity_fixes.py`, names starting with the ID.

- **V23. One exchange rate per run.** A run with money in more than one currency sets one dated rate, once: the market researcher reads it from the rate page itself (`04-market.json` → `data.fx`: pair, rate, date, source URL, the rate as the page shows it), the coordinator copies it to `state.json` → `fx`, and every step converts with it. `cl-check-step` fails a step that mixes € and $ without it, or a rate without a source URL and a quote that shows the rate. Why: a € budget was divided by $ benchmarks, and the rate came from a summary.
- **V32. The product's current name is checked before research.** One fetch of the company's docs or pricing page before wave 1; a renamed or retired product is said in one line and the current name goes into every brief (`state.json` → `setup.product_check`). Why: a retired name cost a rename pass in five steps.

## The focused run (1.2): speed and quality

From the xAI full run (2026-12-04, 1.2.0-dev.3): 105 minutes of machine time against a 32-minute estimate (`docs/research/speed-and-quality.md`, measured from the session transcripts). The purpose above judges each rule; runs from 1.2.0-dev.4 on follow them. Tests: `tests/test_focus.py`, `tests/test_sim_focus.py`, `tests/test_render.py`.

- **V112. Lead gen asks what counts as a lead and an MQL at Setup.** Checkpoint 1 is never reached with the template's definition (a hard stop: the forecast would count the wrong thing).
- **V115. Setup asks the company, then the product (from the site) and region, then the objective.**
- **V116. Currency on the budget screen:** $ by default for the US and dollar markets, € elsewhere; one dated rate converts the rest (V23).
- **V117. Every screen after the first offers "Change an earlier answer" (once, on its last question, V150); the README and every checkpoint say you can press Esc or ask a question at any time.** With four options at most per question, rarer choices sit under Other, named in the hint.

## The leaner run (1.2): from the Cohere run

From the Cohere full run (2026-12-05, 1.2.0-dev.6): 93.7 minutes of machine time without the Mac's sleep, against 60 for Full (`docs/handover.md`, measured from the session transcripts). The owner said yes to these fixes on 2026-12-06: efficiency, not more features. Numbers live in files written by code; judgement lives in agent files. Full keeps every check. Runs from 1.2.0-dev.7 on follow them. Tests: `tests/test_speed3.py`.

- **V121. Every Setup question is asked, on every run.** Run size, company, product, region, objective, campaign focus (V144), mode, duration, launch, lead and MQL (Lead gen and Conversion), key metrics, currency, total budget, max cost, channels and connections. No screen holds more than four questions (the question tool's limit), so none is ever dropped for room; connections is its own screen, asked every run with the current choice as the recommended option; each screen is titled "Setup <n>", with no total (V153). `cl-check-step <run> checkpoint` stops before checkpoint 1 when a topic is missing from `setup_answers` (a topic the arguments settled is recorded "(from the arguments)" and counts). *Source:* the Cohere run asked connections as a chat line after screen 5, once per company; a missing question means the run plans on an answer nobody gave.
- **V144. Objective in two levels.** Level 1, required: Awareness, Traffic, Engagement, Lead gen, Conversion (App promotion or the user's own under Other); level 2, optional: Demand gen, ABM, Product launch, Events / webinars, Nurture, Re-engagement, Retention / expansion, None. Asked on Setup screen 3 (V151: buttons, the other choices named in each title). Both go into `setup` (`campaign_type`, `campaign_focus`), every brief and the dashboard's Inputs ("Lead gen · Demand gen"). Engagement uses the awareness fields; paid engagement rate is not simulated yet. *Source:* owner's decision, 2026-12-06.
- **V150. Setup never decides an unanswered question.** A question with no answer, skipped or left open when the user picked "Change an earlier answer" on the same screen, is asked again (after a change: every unanswered question of that screen, in one ask). "Let research decide" or "Based on research" is recorded only when the user picked it or said so; mode and the lead definition have it as their own option. "Change an earlier answer" is offered once per screen, on its last question. *Source:* a Setup test (2026-12-06): after "Change an earlier answer" the screen's other questions were recorded "research decides" without being answered, and the option showed on every question of the screen. Owner's decision, 2026-12-06.
- **V151. Objective, not campaign type; objective and focus on buttons.** The Setup question, the agents, the dashboard's Inputs and the README say "Objective", as Google, Meta and LinkedIn do; old runs show the new label with their stored value (`setup.campaign_type` keeps its name). Setup screen 3 asks two questions with buttons, one line each: Objective (Lead gen, Awareness, Conversion, Let research decide) and Focus, optional (Demand gen, ABM, Product launch, Let research decide); each title lists the other choices, "etc.", typed under Other; this screen's "Change an earlier answer" sits in the focus hint (both lists are full). The key metrics follow the objective only; a focus shapes the strategy and adds at most one extra metric. Replaces V144's chat lists. *Source:* a Setup test (2026-12-06). Owner's decision, 2026-12-06.
- **V152. Key metrics is asked with buttons, and Setup is checked before research.** Every Setup question, key metrics included, is an AskUserQuestion; none is plain chat text. `cl-state <run> setup`, run right after Setup, stops with a `FIX:` line while any Setup question has no recorded answer (the V121 check, until now run only before checkpoint 1). *Source:* a Setup test (2026-12-06) went from the lead screen to currency and never asked key metrics, its one chat-only question. Owner's report, 2026-12-06.
- **V153. Key metrics right after the objective; screens numbered without a total.** Setup screen 4 is key metrics (the objective's metrics plus the focus's one extra; Use these, Let research decide, Change an earlier answer; the user's own under Other), before mode and the lead screen. Screens are titled "Setup <n>" with no total, since the lead screen is asked only for Lead gen and Conversion and a total changed mid-Setup (1/7, then 3/8). A test fails when a Setup question is not a button question or key metrics does not follow the objective. *Source:* the dev.16 Setup re-test (2026-12-06). Owner's decision, 2026-12-06.
- **V154. Setup questions are short and plain; one run-time figure.** Every Setup title is one line, and a hint, if any, is a short line that repeats neither the title nor an option. Company: "Company name and website? (e.g. Acme, https://acme.com)"; with Quick picked for a new company, one note: "First run for a new company is always Full." Connections: Public research only, Use what's already connected, Connect a tool (API key or webhook), Change an earlier answer; the title names Google Ads, LinkedIn Ads, HubSpot and Clay. Run times are one figure from one source, `effort-levels.md` (V158: Quick under 30, Full under 60), repeated in Setup, the README, these rules and the Architecture time line; a test checks they match. *Source:* the dev.18 Setup re-test (2026-12-06): long questions, the full run's time given as three different figures. Owner's decision, 2026-12-06.

## Polarise run fixes (1.2.6)

From the Polarise full run (2026-12-14, 1.2.5, an awareness run with a PR focus in DACH). Each fix is a rule, a code check and a test (`tests/test_polarise_fixes.py`).

- **V171. Awareness and PR runs offer share of voice by default.** An Awareness objective, or a focus or style that is PR, puts share of voice in "Use these" at the key metrics screen, beside the simulated metrics, marked "estimated" (`simulated: false`, `suggested: true`; playbook §2a). Its baseline is the dated earned items for the company and the competitor set (02-content). The Setup check fails an awareness or PR run whose metrics neither have it nor record that the owner dropped it. *Source:* the Polarise run (2026-12-14, 1.2.5), share of voice was the campaign's own focus but was only added at checkpoint 1; owner's decision 2026-12-14.

## The LangChain run fixes (1.2.9)

- **V189. Channels right after the mode; the currency follows the region.** Setup screen 4 asks paid, organic or mixed, then the channels, then duration and launch; screen 6 asks currency, budget and max cost. The currency's default follows the region from screen 1 (`questions.json`, `default_by_region`: US → USD, UK → GBP, DACH → EUR, Switzerland → CHF; otherwise the company's own), and the owner can still change it. *Source:* the owner's approved mockup, 2026-12-17.
