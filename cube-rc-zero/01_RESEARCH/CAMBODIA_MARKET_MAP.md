# Cambodia market map (RES-006)

Observed 2026-12-20. Read the evidence limit first.

## Evidence limit

This session's network policy blocked every page fetch (cubearena.com, rccambodia.com, khmer24.com, facebook.com, tiktok.com, customs.gov.kh, trc.gov.kh, brand sites) and the shared web-search budget ran out at roughly 40 to 50 queries per workstream. Every record below therefore rests on **search-result snippets**. No record is rated HIGH. Nothing here is a quotation. Treat each line as a lead to confirm, using the founder checks in `RESEARCH_GAPS.csv` and Human Action Card H-002.

Record counts: cubes 67 (35 MEDIUM, 32 LOW), RC 55 (31 MEDIUM, 24 LOW), compliance 40 (22 MEDIUM, 16 LOW, 2 mixed). Databases: `COMPETITOR_DATABASE.csv` (101 rows), `PRICE_SNAPSHOTS.csv` (52), `COMPLIANCE_RECORDS.csv` (34), `RESEARCH_GAPS.csv` (27). Full narratives with search logs are in `raw/`.

## Cubes

| Who | What the snippets show | Confidence |
|---|---|---|
| CubeArena (cubearena.com, formerly KhmerCuber, 2016) | The one clearly active specialist. GAN, MoYu, QiYi, X-Man; 2x2 to 13x13; timers, mats, lube. Phnom Penh showroom. ABA, KHQR, cards, PayPal, COD. Delivery 1 to 3 days. Runs its own competitions (18 to 30 entrants in 2026). Policies conflict across pages: 7 vs 14-day returns, $50 vs $80 free shipping, three addresses, 7-day defect window. | MEDIUM |
| KhmerCube (khmercube.com) | Claims "since 2016". Looks auto-generated; legitimacy unknown. | LOW |
| Khmer24 individuals | Used and new cubes about $4 to $12. | LOW |
| Founder leads "Cube Cambodia", "Itzuke Cubing", "Game Box" | Not found by search. Probably social-only pages behind login walls. Founder to supply links. | UNKNOWN |

Community: last WCA competition found was Cambodia Championship, 8 Sep 2024, 48 competitors. None found for 2025 or 2026. The competitive scene is small; the mass market is beginners, students and gift buyers, which is an ASSUMPTION until content tests say otherwise.

Local price anchors (CubeArena, "$" treated as USD, mostly PROMOTION tags): MoYu RS3M V5 $8 to $12, GAN 356 RS2 $13, GAN 356 ME $18, GAN V100 $23 to $35, GAN 12 Maglev UV $45, GAN 16 Max $73 to $99, QiYi timer $10, mat $3.99 to $4.99.

Not observed at any cube seller: Khmer-language tutorials, a paid setup or lube service, spare parts, priced lessons or school programmes, a TikTok presence, one consistent warranty.

## RC

| Who | What the snippets show | Confidence |
|---|---|---|
| RC Cambodia (rccambodia.com, Facebook about 14.6k followers) | Hobby-grade entry and mid. MJX Hyper Go range, FMS FCX24 Smasher V2 at $145, MJX H12P crawler $160. Die-cast led. Free shipping over $100. Pre-orders common. | MEDIUM |
| TSG Hobby Cambodia (Facebook about 58.6k likes) | HobbyPlus CR-18 at $125 (was $149), Sakura D5S drift kit $115, DJI drones. Repair offer is for drones. | MEDIUM |
| Drone and RC Car Cambodia (Facebook about 94k followers) | Says it supplies spare parts for its products; no list seen. Likely toy-grade mix (ASSUMPTION). | MEDIUM |
| Cambodia RC (Khmer24 @surnpin) | 1/10 "86100" crawler $199, others $89 to $389. | MEDIUM |
| Founder lead "AWF Trail Crew" | No public trace. | UNKNOWN |

Not observed: any crawler group, RC track or dated event; RC-car repair; a parts catalogue; LiPo retail; Axial SCX24, WPL or MN; any scale construction model. Visible content skews to drift and MJX bashers. Followers are not sales.

## Compliance starting points (none confirmed on a primary page)

| Topic | What was found | Class | Effect |
|---|---|---|---|
| Radio | Cambodia's WTO import-licensing entry says radio and ICT equipment needs TRC type approval before import. No 2.4 GHz, RC-toy or Bluetooth exemption found. A TRC notice dated 22 Sep 2026 reportedly requires a Qualified Agent certificate, per-model approval or an import permit. A consultancy estimates about US$1,000 per model. A draft Prakas (April 2026) reportedly treats short-range devices as low risk; adoption unconfirmed. | THIRD-PARTY SUMMARY, MEDIUM/LOW | Could cost more than the whole $1,000 compliance line for three RC models. Also touches Bluetooth smart cubes. Gate G-RADIO. |
| E-commerce permit | Law on E-Commerce (2019): individuals and sole proprietors need a permit, companies a licence. Sellers under the small-taxpayer threshold are reportedly exempt but must notify the Ministry of Commerce. Fees reported KHR 200,000 / 400,000 / 1,000,000. | THIRD-PARTY SUMMARY (2021-22 law-firm notes), LOW on fees | The playbook never mentions this. Founder must confirm what the existing store already holds. |
| Duty | No rate found for HS 9503, 8526, 8507, 8504, nor ACFTA or RCEP preference. | UNKNOWN | Duty stays a labelled assumption (7% placeholder in the model examples). Broker question. |
| De minimis | US$50 FOB for express and non-commercial imports; restricted goods excluded. | FACT via snippet, MEDIUM | Relevant to samples only. Never split commercial shipments to fit it. |
| Lithium | IATA: 30% state of charge for lithium-ion packed with equipment above 2.7 Wh from 2026; next edition from 1 Jan 2027. One reseller note says UPS carries no lithium to Cambodia. No forwarder confirming LiPo on the China to Cambodia lane found. | MEDIUM/LOW | The FCX24 pack is about 2.81 Wh. Battery freight route is unproven. Gate G-BATT. |
| Couriers, brokers, payment fees | Names only; no rates, COD terms or merchant fees found. | UNKNOWN | Human outreach needed (OPS partner pack). |

## What this changes

1. **Cubes: there is an incumbent with low prices and a showroom.** Competing on price against $8 entry cubes is not the plan. The open ground is Khmer teaching, a clear single warranty, setup service, parts and lessons. Each is testable in 14 days without stock.
2. **RC: the playbook's $189 crawler price is above visible local prices for the same class** ($125 CR-18, $145 FCX24). At $145 and the playbook's own cost assumptions the crawler contribution is about zero before any radio approval cost. RC import is on hold until four things are in writing: dealer price, TRC answer, battery freight acceptance, parts list.
3. **RC demand is unproven but the service gap is visible.** No repair, no parts list, no crawler community seen. Repair intake and a crawler meet can be tested with zero inventory.
4. **Construction models: no local seller seen, and the best-documented candidate (Huina) has no official parts list.** Waitlist only.

## Tests that fit in 14 days with no inventory commitment

| ID | Test | Pass signal | Cost cap |
|---|---|---|---|
| X-01 | Three Khmer beginner cube videos (C1, C3, first-cube choice) | Qualified messages per video; saves | $0 |
| X-02 | "Tuned and lubed" add-on offer on interest list | Sign-ups stating a model and budget | $0 |
| X-03 | Mystery-shop CubeArena, RC Cambodia, TSG for price, warranty, parts, repair | Written answers logged as QUOTED | $0 |
| X-04 | "We repair RC cars" intake form post | Count of real requests and models | $0 |
| X-05 | "Who crawls in Phnom Penh?" post offering a small meet | Respondents who own a rig | $0 |
| X-06 | Construction excavator waitlist, clearly marked no stock | Sign-ups with budget | $0 |
| X-07 | Beginner class offer to one school or parent group | Sign-ups | $0 |

All public posts need founder approval before publishing (APPROVAL_QUEUE A-004).
