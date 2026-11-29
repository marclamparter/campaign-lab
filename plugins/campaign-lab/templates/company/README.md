# Company template

Copy this folder to set up Campaign Lab for a new company. The `/campaign-lab:run` coordinator offers to do it for you when you start a run for a company that has no folder yet.

1. Copy `${CLAUDE_PLUGIN_ROOT}/templates/company/` to `companies/<company>/`, with a short lowercase slug (letters, digits, hyphens), e.g. `companies/acme/`.
2. In `inputs.md`, fill in what you know: the company profile (name, website, industry, product lines with slugs), markets, languages, data protection and advertising law, MQL definition, target cost per MQL, test budget and, for organic runs, section 8. Leave a value as `MISSING` when you don't know it.
3. Every value stays `assumption` until the company confirms it. Then set its status to `confirmed — <who/where>, <date>` and add a change-log row that keeps the old value.
4. Leave `brand.md` and sections 6 and 7 of `inputs.md` empty: the brand auditor and the inputs merge fill them during the first run. Leave `ideas.md` (the idea bank) empty too: the coordinator appends unused ideas at each run's wrap-up.
5. Start a run: `/campaign-lab:run company=<company> product=<product slug or all> <run-name>`.

Rules: this template folder is never used for a run and no agent writes to it. Anything that is only true for one company belongs in that company's folder, never in the shared files. See `companies/anthropic/` for a filled example.
