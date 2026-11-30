# Data sources: which source would close which gap

Read by `cl-build` for the front page FAQ ("What would make the result more reliable?"). Each run gap (a `MISSING: ...` or `[NEED: ...]` line in a step's `gaps`) is matched against the **Matches** column; every row it matches is shown with the sources that would close it. A gap that matches no row is listed as "no data source mapped yet". Shared across companies: no company names here.

Rules for this table:

- **Matches:** phrases separated by `;`, matched case-insensitively from the start of a word. Keep them generic (no company, competitor or publisher names).
- **Would close it:** the data source or API, most direct first.
- **Status:** none of these is connected in this demo. Change a row's status only when the connection really exists and a run has used it.
- **Public data:** what the run reads instead while the source is not connected. A gap that matches a row with public data is shown as "From public <Public data> data. Connect <first tool in Would close it> for more depth." (rules.md, W1). A cell that starts with "Connect" is the whole sentence shown for that gap (there is no public stand-in, e.g. deal values).
- To add a gap type, add a row. The build script reads this file every time; no code change needed.

| Gap | Matches | Would close it | Status | Public data |
|---|---|---|---|---|
| Search volumes, trends and keyword costs | search volume; search demand; google trends; trends data; seasonality; people also ask; autocomplete; google cpc; keyword | Google Ads Keyword Planner API; Google Search Console API; Semrush, Ahrefs or Similarweb API | not connected in this demo | Google search |
| Competitor ad activity | ad library; ad-library; ad libraries; paid is unknown; paid activity; paid ad api; sponsored newsletter; banner ads | Meta Ad Library API; LinkedIn Ad Library API; Google Ads Transparency Center | not connected in this demo | ad library |
| YouTube activity | youtube | YouTube Data API v3 | not connected in this demo | YouTube |
| Social posting and engagement | social post; social activity; social channel; shared-channel; shared channel; posting data; post counts; engagement; instagram; reddit; forum | LinkedIn Community Management API (own page); Reddit Data API; X API; a social listening tool (e.g. Brandwatch, Talkwalker) | not connected in this demo | social |
| Paid channel costs and forecasts | cpl; lead-gen form; benchmarks for; campaign manager; audience size | LinkedIn Marketing API (Campaign Manager forecasts); Google Ads API; Meta Marketing API | not connected in this demo | benchmark |
| Real lead-to-MQL rate and MQL rules | lead-to-mql; mql rate; size band; sales accept; acceptance; download-mql; download mqls; sales rejects | HubSpot API (lifecycle stages and lead status); Salesforce API | not connected in this demo | benchmark |
| Deal values and win rates | deal value; gross margin; win rate; pipeline value | HubSpot API (deals); Salesforce API (opportunities); finance export | not connected in this demo | Connect HubSpot for your deal values. |
| Landing page and form conversion | click-to-lead; conversion rate; landing; form fill | Google Analytics 4 Data API; HubSpot API (forms) | not connected in this demo | benchmark |
| Developer community activity | github; hugging face | GitHub REST API (with a token); Hugging Face Hub API | not connected in this demo | developer community |
| Trade media reach, prices and terms | open rate; media kit; trade-media; trade media; publisher; pay-per-lead price; lead count; guarantee; reach, price | Publisher media kits and written terms (manual request, no API) | not connected in this demo | publisher |
| Market share | market share; market-share | Industry analyst reports; Statista | not connected in this demo | analyst |
