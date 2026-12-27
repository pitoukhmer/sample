# Existing store audit: kbachcube.com (COM-001)

Observed 2026-12-27 by opening the live site in a mobile browser (390 px wide) and reading its public data. Evidence class FACT for what the site showed on that date. I only read public pages. I did not log in, place an order, or submit any form. The staff login and anything behind it were not touched, so order history, real stock and settings are not audited.

## What the store is

| Item | Observed |
|---|---|
| Name | Kbach Cube · ក្បាច់គូប, "Speed cubes, and how to solve them" |
| Location shown | Prek Tamak commune, Khsach Kandal district, Kandal province. Open 7:00 to 17:30. Described on product pages as a family shop |
| Build | Custom web app on its own server (not Shopify or WooCommerce), installable to a phone home screen, with a Telegram bot and mini app |
| Languages | Khmer first with an English switch; Khmer font built in |
| Catalogue | 29 products in 7 departments, cubes and accessories only. No RC. Full list in `KBACH_CUBE_CATALOGUE_2026-12-27.csv` |
| Brands | QiYi (most), MoYu, YJ, GAN |
| Price range | $0.50 (stand) to $59.00 (GAN 3x3 MagLev). Entry 3x3 $2.50, magnetic RS3M V5 $6.50 |
| Order paths | Cart and checkout on site, "Buy now", "Ask on Telegram", order tracking page, customer account, wishlist, compare |
| Payment | KHQR, cash at pickup, cash on delivery |
| Delivery | Pickup, or $1.50 in Kandal and Phnom Penh; other provinces the customer pays the courier. Free-delivery threshold set at $100 |
| Extras | "Which cube should I buy?" 4-question quiz, timer with scrambles, Learn section, wholesale sign-up switched on |
| Security headers | HTTPS with HSTS, a strict content security policy, no third-party scripts |
| Speed (from this server, not from Cambodia) | First byte 0.96 s, page ready 2.8 s, about 840 KB transferred |

## Verdict

**Keep it. Do not rebuild.** It already covers the playbook's requirements for a cube store: Khmer and English, exact model names, stock state, cart plus Telegram ordering, KHQR and COD, pickup and delivery, order tracking. It is better aligned with the plan than the competitor snapshot (free Khmer lessons, a buying quiz and a timer are exactly the gaps not observed at other sellers). The work needed is content and policy, not code.

## Gaps, in order of impact on sales

| # | Gap | Evidence | Fix | Who |
|---|---|---|---|---|
| 1 | 27 of 29 products have no photo ("no photo yet" placeholder) | Catalogue: Photo_Count = 0 on 27 rows | Photograph every stocked model: front, in hand, box contents. This is the single biggest conversion fix | Founder (I can give a shot list and batch-edit the photos) |
| 2 | Learn section has no videos | Lessons data returned empty | Upload the Khmer beginner series as it is filmed (C3 and the white-cross drill first) | Founder films, I edit |
| 3 | No warranty or returns policy anywhere | Help page covers buying, payment, pickup, delivery only; every product has the warranty flag off | Publish one short, consistent policy. Draft below | I draft, founder approves |
| 4 | Every product shows exactly 10 in stock | All 29 rows Stock_Qty = 10 | If these are placeholders, replace with real counts or switch to "ask us" until stock arrives. Showing stock you do not hold breaks the first promise | Founder |
| 5 | Search engines and link previews see one generic page | No sitemap, no robots file, same title and description for every page, content appears only after scripts run | Add a sitemap and per-product titles, descriptions and preview images. Matters for Google and for how links look when shared on Facebook and Telegram | Small code change, needs approval A-005 |
| 6 | Product pages are thin | One-line description; no "what is in the box", "who it suits", "who should not buy" | I write Khmer and English copy for all 29 from the SKU tab once models are confirmed | Me |
| 7 | No content code on orders | Not visible on the public side | Confirm in the admin whether an order can carry a "which video sent you" field | Founder to check |
| 8 | Plain http did not redirect in my test | http request got no answer | Check that http://kbachcube.com forwards to https | Founder or developer |

## What this changes in the plan

1. **The store is in Kandal, not Phnom Penh, and sells cubes only.** That fits the cubes-first decision. RC would be a new department and stays on hold.
2. **Your prices are already below the incumbent's on the same models.** MoYu RS3M V5: $6.50 here against $8 to $12 at CubeArena (their figure is from a search snippet). Entry 3x3 at $2.50. So you can be the lower-price option and the teaching option. What I cannot see is whether $2.50 and $6.50 leave a margin: that needs your cost per unit.
3. **The catalogue is 29 models against the playbook's 12 to 18.** Fine if depth is thin, but the first reorder should concentrate on the few that sell.
4. **The plan's "store" tasks shrink** to photos, lessons, policy and product copy.

## Draft warranty and returns policy (not published; needs your approval and your real terms)

EN: "Check your cube when it arrives. If it is damaged, the wrong item, or does not turn properly, message us on Telegram within [7] days with a short video and your order number. We will replace it or refund you. Normal wear, lost pieces and damage from drops or water are not covered. Unopened items can be returned within [7] days; the buyer pays return delivery."

KH: "សូមពិនិត្យគូបពេលទទួលបាន។ បើខូច ខុសទំនិញ ឬបង្វិលមិនបានល្អ សូមផ្ញើសារតាម Telegram ក្នុងរយៈពេល [៧] ថ្ងៃ ជាមួយវីដេអូខ្លី និងលេខកម្ម៉ង់។ យើងនឹងប្ដូរជូន ឬសងប្រាក់វិញ។ ការសឹកធម្មតា បាត់គ្រាប់ ឬខូចដោយធ្លាក់ ឬត្រូវទឹក មិនស្ថិតក្នុងការធានាទេ។ ទំនិញមិនទាន់បើក អាចប្ដូរវិញបានក្នុង [៧] ថ្ងៃ ដោយអ្នកទិញបង់ថ្លៃដឹកត្រឡប់។"

The Khmer is AI-written; read it aloud before using it.

## Still needed from you (the public site cannot tell me)
Real stock counts and what you paid per unit for each model; orders so far (the GAN page shows "sold 1 in 90 days"); whether the admin can export orders; who built the site and whether I can get the code to make gap 5.
