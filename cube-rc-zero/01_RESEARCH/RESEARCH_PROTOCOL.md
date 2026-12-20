# Research protocol (binding for every research record)

Observation date for this run: 2026-12-20. Geography of interest: Phnom Penh / Cambodia first.

## Evidence classes
- FACT: stated on a source you actually opened or that a search result snippet actually shows. Needs URL, publisher, publication date (or "undated"), access date.
- QUOTATION: a price or term a seller gave in writing to us. None exist yet. A listing price is not a quotation.
- USER EVIDENCE: supplied by the founder (screenshots, videos). Not verified by us.
- ASSUMPTION / ESTIMATE: ours, labelled, with the reasoning.
- UNKNOWN: looked for and not found. Record the search that failed.

## Hard rules
1. Never invent a business, price, MOQ, follower count, review, law, fee, or URL. If you did not see it, it is UNKNOWN.
2. Prices in original currency first, then a USD conversion with the rate and its source. Tag each price: LISTING, PROMOTION, DEPOSIT, USED, RENTAL, or QUOTED.
3. Followers and views are not sales. Never infer revenue from them.
4. Legal and compliance claims need a primary source (ministry, regulator, customs, official gazette, carrier, IATA) where one can be reached. A law-firm or consultancy summary must be labelled THIRD-PARTY SUMMARY.
5. Confidence per record: HIGH (primary page opened, current), MEDIUM (credible secondary or search snippet, recent), LOW (old, indirect, or single weak source).
6. If a site blocks access (Facebook, TikTok login walls are common), do not try to bypass it. Record what the search snippet showed, mark confidence accordingly, and add the item to the gaps list as a founder check.
7. Fewer honest records beat a padded list. Keep the search log.

## Record schema (CSV-friendly)
Record_ID | Workstream | Entity_or_Topic | Type | Claim | Evidence_Class | Original_Value | USD_Value | Price_Tag | Source_URL | Publisher | Published | Accessed | Geography | Quote_or_Snippet | Confidence | Notes
