# 03 Ads (ads analyst)

- Step: 03-ads | Agent: ads-analyst | Run: runs/example-kuka-linear-units | Written: 2026-11-29 | Status: **partial**
- Company: kuka | Product: robot-periphery | Mode: paid | Region: DACH (DE, AT, CH)

## Summary

- Only the Google Ads Transparency Center could be read, as a domain-level country split (ads that point to a domain, any time, all advertiser accounts) [S1]. LinkedIn and Meta gave nothing usable (see Gaps). No ad text, first-seen date, run length or format was read: all are manual checks.
- KUKA baseline: kuka.com has 62 ads in DE, 22 in AT, 0 in CH [S1]. The advertiser accounts listed first in DE are not KUKA's own (e.g. a marketing agency and an unrelated group), so this is ads pointing to KUKA's domain, not KUKA's own spend (observed, inferred reading).
- Gripper segment is the most visible on Google: Schunk ~300 DE / 98 AT / 15 CH; Schmalz 93 / 45; Zimmer Group 39 / 33 (CH not checked for the last two) [S1].
- Positioners: fanuc.eu shows ~300 ads in both DE and AT (an EU-wide domain, so not DACH-specific); yaskawa.eu and cloos.de show 0 in DE.
- Tracks and dress packs show little: Güdel 0 DE, Rollon 41 DE, igus 5 DE (0 AT and CH, unverified), Murrplastik 0, kabelschlepp.de 0 DE. Domain variants (igus.de, tsubaki.eu) were not checked, so this is a floor, not proof of no ads.

## Ad activity (Google Ads Transparency Center, checked 2026-11-29; counts are ads pointing to the domain, proxy)

| Segment | Competitor (domain) | DE | AT | CH | LinkedIn | Meta |
|---|---|---|---|---|---|---|
| Baseline | KUKA (kuka.com) | 62 | 22 | 0 | unknown | unknown |
| Tracks | Güdel (gudel.com) | 0 | not checked | not checked | unknown | unknown |
| Tracks | ABB (abb.com) | ~2K (whole domain, not robotics-specific) | not checked | not checked | unknown | unknown |
| Tracks | Rollon (rollon.com) | 41 | not checked | not checked | unknown | unknown |
| Tracks / Dress packs | igus (igus.com) | 5 | 0 (unverified) | 0 | unknown | unknown |
| Positioners | Yaskawa (yaskawa.eu) | 0 | not checked | not checked | unknown | unknown |
| Positioners | FANUC (fanuc.eu) | ~300 | ~300 | not checked | unknown | unknown |
| Positioners | Cloos (cloos.de) | 0 | not checked | not checked | unknown | unknown |
| Dress packs | Murrplastik (murrplastik.de) | 0 | not checked | not checked | unknown | unknown |
| Dress packs | Tsubaki Kabelschlepp (kabelschlepp.de) | 0 | not checked | not checked | unknown | unknown |
| Grippers | Schunk (schunk.com) | ~300 | 98 | 15 | unknown | unknown |
| Grippers | Zimmer Group (zimmer-group.com) | 39 | 33 | not checked | unknown | unknown |
| Grippers | Schmalz (schmalz.com) | 93 | 45 | not checked | unknown | unknown |

New in last 30 days, longest run, formats, CTAs, languages: **not read** for every row (manual check).

## What each competitor promotes

Not read: the Transparency Center detail pages were not opened. MISSING for message, offer, CTA and landing page. Use the library link per row (see JSON `libraries[].link`).

## Longest-running ads, Sponsored trade media

MISSING: no first-seen date or run length read. No sponsored trade media looked for (no budget left after the country split).

## Openings (inferred, observations only)

- Tracks and dress packs: named domains show few or no Google ads in DACH, while igus and Güdel have strong owned offers (configurator, cobot track, per 01-competitors). A gap, if the domain variants confirm it.
- Grippers: crowded on Google (Schunk, Schmalz, Zimmer); the heaviest ad presence in the line.
- KUKA itself: ads on kuka.com are not from a KUKA-named account in the first results; check who runs them (agencies, partners) before assuming own activity.

## Changes since baseline

No earlier 03-ads.json in runs/. This run is the baseline.

## Gaps

- MISSING: LinkedIn Ad Library. The company and country URL filters were ignored (2,677,022 ads, unfiltered); needs the advertiser typed into the form, which was not done.
- MISSING: Meta Ad Library. A keyword search for "KUKA" in DE returned ~150 results, but the ads read were unrelated (an app advertiser); keyword search is not an advertiser filter. Needs the advertiser page ID.
- MISSING: ad text, first-seen date, run length, format, CTA, language, landing page for all competitors (manual checks, per learnings.md).
- MISSING: AT and CH for Güdel, ABB, Rollon, Yaskawa, Cloos, Murrplastik, Kabelschlepp; CH for FANUC, Zimmer, Schmalz.
- Counts are "Any time", not the 90-day window; the 30-day split was not possible.
- The ABB count covers all of abb.com. FANUC's AT and DE counts match at ~300 (EU domain), which may not be a country split. igus AT 0 may be an unfinished page load.
- The browser session showed a signed-in Google account; nothing from it is recorded.
- Not run: cl-teardown for 12 of 13 names (links follow the same pattern: only KUKA, Güdel, ABB, igus, Schunk built); Google domain URLs were opened directly.

## Sources

1. Google Ads Transparency Center, domain pages with region filter, e.g. https://adstransparency.google.com/?region=DE&domain=kuka.com, accessed 2026-11-29 (undated)
2. LinkedIn Ad Library search, https://www.linkedin.com/ad-library/search?companyName=KUKA&countries=DE, accessed 2026-11-29
3. Meta Ad Library, https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=DE&q=KUKA&search_type=keyword_unordered, accessed 2026-11-29
4. 01-competitors.json (this run), 2026-11-29
