# Connections: anthropic

Asked once at Setup (screen 4, question 3) and saved here. Change it by prompt ("add our HubSpot data", "send results to Slack", "stop using HubSpot"): see the campaign-lab skill, Connections.

**No keys here.** A key or webhook URL is named here (e.g. `ACME_WEBHOOK_URL`); its value lives only in `secrets.local.env` in the project root, which is never committed or shared. `scripts/connect.py` is the only thing that reads it.

- `channels`: channels to include or exclude in every run (a hard limit for the market researcher, strategist and media planner).
- `sources`: data to connect. `connector` = a Claude connector you sign in to with `/mcp` (the default); `api_key` = read by `scripts/connect.py` with a key from `secrets.local.env`. `feeds` = the steps that use it.
- `outputs`: where results go. `webhook` = sent by `scripts/connect.py` at wrap-up, only after your yes.

`asked` is the date the Setup question was answered; `public research only` means you skipped it.

```json connections
{"asked": "2026-11-28", "choice": "No Meta; public research only (no HubSpot account, user at checkpoint 2)", "channels": {"include": [], "exclude": ["Meta"]}, "sources": [], "outputs": []}
```

Examples (copy into the lists above):

```text
{"name": "HubSpot", "kind": "connector", "connector": "HubSpot", "feeds": ["inputs-merge", "strategist", "simulator"], "status": "not tested"}
{"name": "Google Ads", "kind": "api_key", "fetcher": "<name in connect.py FETCHERS>", "key": "ACME_GOOGLE_ADS_KEY", "feeds": ["market-researcher", "media-planner", "simulator"]}
{"name": "Results webhook", "kind": "webhook", "key": "ACME_WEBHOOK_URL", "sends": "run summary and dashboard link at wrap-up, after the user's yes"}
```
