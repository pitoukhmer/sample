# Sourcing decisions and next actions (SRC-001)

Evidence: `SUPPLIER_CANDIDATES.csv` (26 rows, all `Role_Verified = NO`, `Status = UNVERIFIED`) and `SUPPLIER_RESEARCH_FINDINGS.md`. Everything came from search snippets; no supplier page could be opened. No MOQ, wholesale price, Chinese legal name or USCC is known for any candidate. Nothing here is a quotation and nobody is authorized.

| Lane | Lead to test first | Why (evidence) | Backup | Critical unknown | Next action |
|---|---|---|---|---|---|
| Cubes | Multi-brand distributor Cubezz (CUB-09), a trader not a maker | Publishes wholesale terms; FAQ reportedly says no MOQ, which suits a $2,100 first release across brands | ZiiCube (CUB-10) as comparison quote; GAN's public wholesale programme (CUB-02) for the premium tier; MoYu and QiYi direct contacts | Legal entity, genuineness route, whether brand warranty follows goods bought through a trader | RFQ to Cubezz, ZiiCube and GAN wholesale (approval A-002) |
| Mini crawler | FMS FCX24 (RCM-01) | Own site shows a dealer application route and a priced parts finder; RTR pack about 2.81 Wh; already sold locally at $145 so demand is at least plausible | HobbyPlus CR18P (RCM-02), sold locally at $125 | Dealer price. At the $145 local price the playbook's cost assumption leaves about zero contribution | Dealer application and RFQ (A-002). No sample until TRC and battery freight answers exist |
| Scale crawler | FMS FCX10 (RCS-01), same dealer and parts route | One supplier relationship for two platforms | RGT (RCS-02), cheaper, no official contact found | US listing $299.99 to $429.99 is high for Cambodia; demand unproven | Quote only. Defer purchase to after the mini platform passes its reorder gate |
| Construction pilot | Huina 1592/1593 (CON-01), conditional | Named company page found; price tier fits a 2 to 4 unit pilot. Others list at $1,600 to $12,000 or state a US$5,000 minimum | None suitable | No official spare-parts list found, so it currently fails "parts before platform" | Ask Huina for a parts list. Waitlist test X-06 first. No purchase |

Disagreement with the playbook: it treats MoYu and GANCUBE direct as the primary cube route. For a first release of about $2,100 across 12 to 18 SKUs, direct brand MOQs are the likely obstacle (ASSUMPTION), so a disclosed multi-brand distributor is the better first quote, with brand-direct as the genuineness benchmark. The nine gates, scorecard and critical failures apply unchanged to a distributor.

Also ask every supplier whether they already have a Cambodia, Thailand or Vietnam distributor. None was confirmed for any brand, which is not proof the territory is open. CubeArena already stocks GAN, MoYu and QiYi in Phnom Penh; its supply route is unknown.
