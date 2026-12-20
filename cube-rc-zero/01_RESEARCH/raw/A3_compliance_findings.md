# A3 — Cambodia compliance, logistics and payments findings

Observation date: 2026-12-20. Records: `A3_compliance_records.csv` (A3-001 … A3-040).

## Read this first: evidence limits of this run

- **No web page could be opened.** Every fetch (customs.gov.kh, tools.customs.gov.kh, trc.gov.kh, iata.org, sgs.com, dfdl.com, WTO) was refused by this session's network policy. Everything below comes from **search-result summaries and snippets only**.
- Consequence: **no record is HIGH confidence.** "FACT (snippet)" means a search result showed text attributed to a primary publisher; the page itself was not read. Treat every legal statement as a lead to verify, not as settled.
- The web-search budget ran out before courier, GDT-threshold, ACFTA/RCEP and Khmer-language searches could be repeated. Those gaps are listed under UNKNOWNs.
- To close the gaps, allow these hosts in the session network settings: `customs.gov.kh`, `tools.customs.gov.kh`, `trc.gov.kh`, `tax.gov.kh`, `moc.gov.kh`, `iata.org`, `sgs.com`, `dfdl.com`, `importlicensing.wto.org`.

Labels: **FACT** = primary publisher text seen in a snippet. **THIRD-PARTY** = law-firm / consultancy / commercial summary. **UNKNOWN** = searched, not found.

---

## 1. Customs starting points

| # | Statement | Label | Source | Date |
|---|---|---|---|---|
| 1.1 | Import charges are customs duty (ad valorem), special tax on certain goods, and VAT. The full tariff is searchable on the GDCE site. | THIRD-PARTY (US government guide) | https://www.trade.gov/country-commercial-guides/cambodia-import-tariffs | undated |
| 1.2 | **Duty and special-tax rates for 9503, 8526, 8507, 8504: not found on any official source.** One aggregator shows "0% duty + 10% VAT" for toys with no legal citation; it is not relied on. | UNKNOWN | https://www.customs.gov.kh (tariff search, not reachable) | — |
| 1.3 | De minimis: express consignments and non-commercial imports with **FOB value not exceeding USD 50** are exempt from duties and taxes. | FACT (snippet of GDCE page) | http://www.customs.gov.kh/customs-procedures/other-procedures/de-minimis/ | undated; cites 2012 MEF instruction |
| 1.4 | DHL Cambodia says the threshold is "around USD 50" but on a CIF basis. This conflicts with 1.3. | THIRD-PARTY | https://www.dhl.com/discover/en-kh/logistics-advice/import-export-advice/de-minimis-thresholds-guide | undated |
| 1.5 | MEF Prakas No. 1002 (18 Dec 2023) sorts postal, express and cross-border e-commerce consignments into 4 categories. Cat 1: documents. Cat 2: at or below de minimis **and not prohibited/restricted** — no duties or taxes. Cat 3: above de minimis up to USD 1,000 for imports. Cat 4: not seen. GDCE Guideline 2543 (11 Jun 2024) gives the procedure. | FACT (snippet of Prakas) + THIRD-PARTY (DFDL Customs Guide 2026, KPMG) | https://tools.customs.gov.kh/documents/reader/17497/1735113979828512097/ … ; https://www.dfdl.com/wp-content/uploads/dlm_uploads/2025/09/DFDL-Cambodia-Customs-Guide-2026-09Sep25-compressed.pdf ; https://kpmg.com/kh/en/home/insights/2024/09/technical-update.html | 2023-12-18 / 2025-09 / 2024-09 |
| 1.6 | An importer may file its own declaration without a broker; the importer stays liable. Documents: B/L or AWB, invoice, packing list, insurance. | FACT (snippet, National Trade Repository) | https://cambodiantr.gov.kh/?p=2236 | undated |
| 1.7 | Sub-Decree 370 (signed 28 Dec 2023, effective 1 May 2024 per KPMG) lists prohibited and restricted goods; restricted goods need a ministry permit via the National Single Window. | THIRD-PARTY | https://kpmg.com/kh/en/insights/2024/05/technical-update/technical-update.html ; text record https://data.opendevelopmentcambodia.net/en/laws_record/sub-decree-no-370-on-the-enforcement-of-the-list-of-prohibited-and-restricted-goods | 2024-05 |
| 1.8 | Cambodia told the WTO that **toy drones under 9503.00.99 are restricted** and need Ministry of National Defence and MPTC authorisation. RC cars are not mentioned. | FACT (snippet of WTO notification G/LIC/N/3/KHM/5) | https://web.wtocenter.org.tw/file/PageFile/398314/GLICN3KHM5.pdf | 2024-05-08 |
| 1.9 | ACFTA Form E and RCEP preferential rates for these lines: not found. | UNKNOWN | https://www.asean.org/wp-content/uploads/images/2013/economic/afta/ACFTA/3-%20ACFTA%20TIG%20Annex%202.pdf (annex seen in results, rate not visible) | — |

Headings to **raise with a broker** (not a classification opinion): 9503 (puzzles, toys, scale models, RC toys), 8526.92 (radio remote-control apparatus shipped separately), 8507.60 (lithium-ion batteries shipped separately), 8504.40 (chargers), 8543/9504 as alternatives the broker may propose for smart cubes.

What this means for planning:
- The landed-cost model cannot use a real duty rate yet. Keep duty as a labelled ASSUMPTION with a range until a broker or the GDCE tariff search gives the line rate.
- The USD 50 de minimis rule is written for express and non-commercial imports. Whether a trader can lawfully bring resale stock under it is a broker question; do not build the cost model on it.
- Cat 2 excludes restricted goods. If radio equipment is "restricted", RC items would not get de minimis treatment even under USD 50.

## 2. Tax, e-commerce licence, consumer law

| # | Statement | Label | Source | Date |
|---|---|---|---|---|
| 2.1 | VAT is 10%; medium and large taxpayers register for VAT. | THIRD-PARTY | https://taxsummaries.pwc.com/cambodia/corporate/taxes-on-corporate-income | 2026 |
| 2.2 | Prakas 009 (Jan 2021) classifies taxpayers small/medium/large by sector turnover and legal form. Small band starts at **KHR 250 million** a year. Upper bound seen only for agriculture (KHR 1 billion) and industry (KHR 1.6 billion). **Commerce-sector band not seen.** GDT may reclassify by asset value. | THIRD-PARTY | https://www.dfdl.com/insights/legal-and-tax-updates/cambodia-revision-of-taxpayer-classification/ ; https://www.aseanbriefing.com/news/taxpayer-classification-in-cambodia-new-criteria-from-january-2021/ | 2021 |
| 2.3 | Patent tax: only 2016-regime amounts found (small KHR 400,000; medium KHR 1,200,000; large KHR 3–5 million). Current amounts unconfirmed. | THIRD-PARTY (old) | https://www.deloitte.com/content/dam/Deloitte/kh/Documents/tax/kh-tax-alert-taxpayer-classification-and-patent-tax-4jan2016.pdf | 2016-01 |
| 2.4 | Law on E-Commerce (2019) and Sub-Decree 134 (Aug 2020): e-commerce operators need a **permit** (natural persons, sole proprietorships) or a **licence** (legal persons, foreign branches) from the Ministry of Commerce before operating. | THIRD-PARTY | https://assets.kpmg.com/content/dam/kpmg/kh/pdf/technical-update/2021/requirement-to-apply-for-e-commerce-license-and-penalty.pdf | 2021 |
| 2.5 | Exemption: under MOC Prakas 290/20, natural persons or sole proprietors with annual turnover **below the small-taxpayer bracket** (about USD 62,500 then) need not apply for a permit. MOC Notification 1964 (7 Jul 2022) reportedly lets small-range individuals notify MOC instead, or apply voluntarily. Exempt sellers must still notify MOC. | THIRD-PARTY | https://mondaq.com/corporate-and-company-law/1244684/conditions-for-continued-acceptance-of-applications-for-ecommerce-permit-or-licence ; https://www.dfdl.com/insights/legal-and-tax-updates/cambodia-official-fees-on-e-commerce-permits-and-licenses | 2022-07 / 2021 |
| 2.6 | Fees (Joint Prakas 315, 12 May 2021): permit KHR 200,000 (individual) or KHR 400,000 (sole proprietorship); licence KHR 1,000,000 (legal person). Validity reported as 2 years (permit), 3 years (licence). Fine up to KHR 10,000,000 for operating without. Licence applicants first need an MPTC online service certificate and domain registration. | THIRD-PARTY | https://www.dfdl.com/insights/legal-and-tax-updates/cambodia-official-fees-on-e-commerce-permits-and-licenses ; https://www.aseanbriefing.com/news/e-commerce-license-and-permit-fees-in-cambodia/ | 2021 |
| 2.7 | Portal reported as `ecommercelicensing.moc.gov.kh`. Not opened, not verified live. | THIRD-PARTY (LOW) | https://www.aseanbriefing.com/news/e-commerce-license-and-permit-fees-in-cambodia/ | 2021 |
| 2.8 | Six activity types were declared registration-exempt in July 2021. Three seen: art sellers, online tutoring, advertisers that do not list prices or sell directly. Goods retail was not among those seen. | THIRD-PARTY (LOW) | https://www.b2b-cambodia.com/articles/cambodia-e-businesses-registration-exemptions/feed/ | 2021-07 |
| 2.9 | Law on Consumer Protection (2 Nov 2019) applies to anyone trading with consumers in Cambodia and bans false, misleading or deceptive representations and advertising. | THIRD-PARTY | https://www.tilleke.com/insights/cambodia-enacts-new-e-commerce-law-and-consumer-protection-law/ | 2019–2020 |
| 2.10 | Prakas on Information Standards for Consumers: sellers "shall provide a service warranty" with clear terms, named guarantor, period and conditions — or may omit a warranty **if that is publicly disclosed in advance**. | FACT (snippet of unofficial English translation) | https://aseanconsumer.org/file/post_image/20211102_Eng_Information Standards for Consumer.pdf | 2021-11 |
| 2.11 | A statutory right of return or cooling-off period for online sales: not found. | UNKNOWN | — | — |

What this means for planning:
- The store almost certainly falls inside the e-commerce regime. Which instrument applies (notification, permit or licence) depends on the founder's **legal form and turnover**, neither of which is in this research. All figures here are 2021–2022; verify with MOC before paying anything.
- Store pages should state seller identity, full price, delivery cost, and warranty terms (or an explicit "no warranty" statement) in Khmer. Avoid unprovable claims such as "genuine" without supplier proof on file.

## 3. Radio (TRC)

| # | Statement | Label | Source | Date |
|---|---|---|---|---|
| 3.1 | "All radiocommunication, telecommunication, and ICT equipment and devices require Type Approval prior to import and use" (Law on Telecommunications 2015; Prakas 208 of 29 Dec 2010). Import permits are issued only for type-approved products. TRC decides within 15 business days. | FACT (snippet of Cambodia's WTO import-licensing entry) | https://importlicensing.wto.org/content/radiocommunication-and-telecommunication-products-and-information-and-communication | undated |
| 3.2 | **No exemption for 2.4 GHz short-range devices, RC toys or Bluetooth toys was found.** One consultancy says some low-power devices "may qualify" for exemption, with no criteria. | UNKNOWN / THIRD-PARTY | https://5mglobal.com/type-approval-cambodia/ | undated |
| 3.3 | TRC announcement of **22 Sep 2026** bans import, supply and distribution of counterfeit and second-hand phones, tablets, computers, walkie-talkies "and other telecommunications equipment". Importers need a Qualified Agent certificate, a Type Approval per model, or an Import Permit. 60 days to apply for QA (about 21 Nov 2026, now passed). Penalties reported: confiscation, fines, closure of advertising websites. SGS cites it as No. 8866. | FACT (snippet of TRC release) + THIRD-PARTY | https://www.trc.gov.kh/en/media/news-releases/24-news-release ; https://www.sgs.com/en-dk/news/2026/11/gma-update-november-2026 ; https://www.nanotechsol.com/news-1/cambodia-trc-tightens-controls-on-counterfeit-and-second-hand-telecom-equipment | 2026-09-22 / 2026-11 |
| 3.4 | SGS GMA Update **June 2026**: TRC is tightening the rule that local importers hold Qualified Agent status for products needing a TRC import permit. | THIRD-PARTY | https://www.sgs.com/en-dk/news/2026/06/gma-update-june | 2026-06 |
| 3.5 | SGS GMA Update **February 2026**: page exists; its Cambodia content could not be retrieved. | UNKNOWN | https://www.sgs.com/en-fi/news/2026/02/gma-update-february | 2026-02 |
| 3.6 | Draft Prakas on Type Approval and Conformity Assessment (released about 23 Apr 2026; comments extended to 25 Jun 2026): risk classes Type A/B/C; short-range devices cited as a low-risk example; 5-year certificates; compliance label; online applications. **Final status unconfirmed.** | FACT (TRC release title) + THIRD-PARTY | https://www.trc.gov.kh/en/media/news-releases/15-news-release/ ; https://narmadi.com/regulatory-news/cambodia-new-draft-prakas/ ; https://www.gmalabs.com/post/cambodia-type-approval-framework-update-key-regulatory-changes | 2026-04 |
| 3.7 | Fees (consultancy estimate, not an official schedule): application KHR 80,000; certificate per model about USD 1,000 for most devices, under Joint Prakas 499 (8 May 2018). About 2 months to a first shipment for a new importer. | THIRD-PARTY (LOW) | https://narmadi.com/knowledge/trc-certification-process-and-fees/ | 2026 |
| 3.8 | Only Cambodian-registered companies can hold a QA certificate; TA certificates can be transferred between QAs; TRC publishes QA and type-approved-equipment lists; e-registration at service.trc.gov.kh. | THIRD-PARTY (LOW) | https://carraglobe.com/cambodia-trc-qualified-agent-certificate/ | 2026 |

What this means for planning:
- On the text found, RC radios and Bluetooth smart cubes are **not shown to be exempt**. The baseline rule covers all radio equipment, and enforcement tightened in 2026.
- If per-model approval at roughly USD 1,000 applies, a wide RC catalogue is uneconomic. A narrow range, or models that already hold TRC approval, would be the workable shape. This is the highest-value question to put to TRC in writing.
- Plain (non-Bluetooth) cubes are unaffected by any of this.

## 4. Lithium batteries

| # | Statement | Label | Source | Date |
|---|---|---|---|---|
| 4.1 | IATA DGR 67th edition (in force 1 Jan 2026): the **30% state-of-charge limit is mandatory for lithium-ion batteries packed with equipment (PI 966) above 2.7 Wh**; it was a recommendation in 2025. | FACT (snippets of IATA DGR 66 significant-changes document and JAL Cargo notice) | https://www.iata.org/contentassets/b08040a138dc4442a4f066e6fb99fe2a/dgr-66-en-significant-changes.pdf ; https://www.jal.co.jp/jp/ja/jalcargo/news/20251229-02/ | 2025 / 2025-12-29 |
| 4.2 | For batteries **contained in** equipment (PI 967), 30% SoC or 25% indicated capacity remains a recommendation. | THIRD-PARTY | https://www.lion.com/getmedia/34a1639d-f193-4c04-90b2-acc50fb051af/Cheat-Sheet-012-Lithium_SOC_2026.pdf | 2026 |
| 4.3 | DGR 68th edition takes effect **1 Jan 2027**. Reported changes: 300 Wh limit on replacement lithium-ion batteries per product, hybrid Li-ion/Na-ion classification, battery mark no longer needs a phone number. No new SoC change found. | THIRD-PARTY | https://www.lion.com/lion-news/august-2026/lithium-and-sodium-battery-updates-in-the-2027-iata-dgr | 2026-08 |
| 4.4 | UN 38.3 test summary wording, and Section II Wh and package limits for PI 965–970: not retrieved. | UNKNOWN | https://www.iata.org/contentassets/05e6d8742b0047259bf3a700bc9d42b9/lithium-battery-guidance-document.pdf (not reachable) | — |
| 4.5 | A reseller listing of UPS rules says lithium battery shipments are prohibited to and from Cambodia because of airline restrictions. Not checked against ups.com. | THIRD-PARTY (LOW) | https://verykship.com/ups/KH/PorhibitedAndRestrictedItems | undated |
| 4.6 | FedEx Cambodia 2025 rate sheet: dangerous-goods charge KHR 563,220 per shipment or KHR 10,057.50 per kg, whichever is greater. | FACT (snippet of carrier PDF) | https://fedex.com/content/dam/fedex/international/rates/fedex-rates-sur-en-kh-2025.pdf | 2025 |
| 4.7 | China–Cambodia road freight exists (DB Schenker case: Shenzhen to Phnom Penh, 14 days door to door). No forwarder page stating lithium acceptance on the Cambodia lane was found. | FACT (snippet) / UNKNOWN | https://www.dbschenker.com/kh-en/insights/blog/case-study-asia-2447746 | undated |
| 4.8 | Cambodian domestic couriers' battery rules: not found for any courier. | UNKNOWN | — | — |

What this means for planning:
- Air express for RC kits with packed LiPo packs is the hardest route: 30% SoC is mandatory, DG surcharges are large, and at least one integrator may not carry lithium to Cambodia at all.
- Road or sea consolidation is the route to test first for battery goods. Require UN 38.3 test summary and MSDS per battery SKU from the supplier before payment.

## 5. Partner candidates (not endorsements; listing prices are not quotations)

### Domestic couriers
| Candidate | What was actually seen | Rates / COD | Source |
|---|---|---|---|
| J&T Express Cambodia | Parent's filing lists Cambodia as a market and COD as a product | UNKNOWN (a "3% COD" figure seen is Malaysia, not Cambodia) | https://ir.jtexpress.com/media/yiscd3dr/hkex-eps_20250327_11588209_0.pdf (2025-03-27) |
| Zippy Express | Phnom Penh delivery and fulfilment provider | USD 1.25 per delivery in Phnom Penh, same day — LISTING, undated | https://zippyexpress.co/ |
| Virak Buntham, Capitol Tours | Named with J&T in a Phnom Penh Post article as retailers' preferred parcel carriers | UNKNOWN | https://phnompenhpost.com/business/cambodia-posts-sets-stricter-time-demands (undated) |
| Cambodia Post (EMS) | Same article: EMS between Phnom Penh and linked provinces to be delivered within 24 hours | UNKNOWN | same |
| VET Express, ZTO Cambodia, CE Express, Grab Express, KEX/Kerry | Nothing retrieved | UNKNOWN | — |

Retailer reference (not a courier tariff): Toys&Me charged customers USD 1.50–2.00 in Phnom Penh and USD 3–5 to provinces, page about 2020 — https://toysnme.com.kh/delivery-service/

### China–Cambodia forwarders and consolidators
| Candidate | Scope seen | Published rate | Battery statement | Source |
|---|---|---|---|---|
| Jiyun | Taobao-to-Cambodia consolidation, land and air tiers to Phnom Penh | About CNY 15.5 per kg above 50 kg by land — LISTING, undated (USD conversion not given: no FX source retrieved) | None seen | https://jiyunservice.com/products/shipping-from-taobao-to-cambodia |
| Yixgroup | Taobao/1688 buying and shipping agent | USD 2–3 per kg, varies weekly; 21 kg minimum — LISTING, page about 3.5 years old | Says it accepts power banks and electronics with small built-in li-ion batteries; Cambodia lane not confirmed | https://www.yixgroup.com/taobao-1688-shipping-agent-china/ |
| LNL (Cambodia) Co Ltd | Phnom Penh forwarder | None | Describes itself as leading in dangerous cargo; lithium not named | https://pangea-network.com/freight-forwarder/lnl-cambodia-co-ltd/hq-phnom-penh/ |
| DB Schenker Cambodia | Shenzhen–Phnom Penh trucking | None | None seen | https://www.dbschenker.com/kh-en/insights/blog/case-study-asia-2447746 |

### Customs brokers
No named Phnom Penh broker or official GDCE broker list was found (UNKNOWN). Self-declaration is permitted (1.6). Founder check: ask GDCE (Norodom Blvd) or the chosen forwarder for licensed brokers.

### Payments
| Candidate | Scope seen | Merchant fee | Onboarding | Source |
|---|---|---|---|---|
| ABA PayWay | Cards, ABA Pay, KHQR, some wallets; settles to ABA business account in USD or KHR; Shopify app | Not published. Competitor blog estimates cards 3.6–3.8%, KHQR free — unofficial | Merchant ID and API key from onboarding team; document list UNKNOWN | https://developer.payway.com.kh/ ; https://apps.shopify.com/aba-payway ; https://form.ababank.com/en/khqr ; estimate: https://nowpayments.io/blog/payment-gateways-cambodia |
| KHQR via a Bakong member bank | SBI LY HOUR "Merchant KHQR"; PPCBank KHQR merchant sign-up; BIDC KHQR | SBI LY HOUR: no annual maintenance fee. PPCBank agreement fee table blank. Payer pays no fee (BIDC) | UNKNOWN | https://www.sbilhbank.com.kh/en/digital-banking/merchant-khqr ; https://pay.ppcbank.com.kh/khqr ; https://www.bidc.com.kh/en/page/KHQR-payment |
| ACLEDA, Wing, Pi Pay | Nothing official retrieved; third party says quote-based | UNKNOWN | UNKNOWN | — |

### Venues
| Venue | Evidence | Source |
|---|---|---|
| American University of Phnom Penh | Hosted WCA Cambodia Championship, 8 Sep 2024 | https://www.worldcubeassociation.org/competitions/CambodiaChampionship2024 |
| Angkor Kizuna Hall | Hosted Cambodia Cubing Championship 2019 | https://worldcubeassociation.org/competitions/CambodiaCubingChampionship2019 |
| Malls (regional precedent only) | 2026 WCA events held at The Mall Lifestore Thapra (Bangkok) and 1 Shamelin Mall (Kuala Lumpur) | https://www.worldcubeassociation.org/competitions/ThapraCubing2026 |
| RC crawler venue or club in Phnom Penh | Not found | UNKNOWN |

## 6. Published COD terms and courier fees
No Cambodian courier's own COD fee or rate card was found. Only data points: Zippy Express USD 1.25 per Phnom Penh delivery (undated listing); Toys&Me retailer charges (about 2020). Everything else is UNKNOWN and is a founder check.

## 7. Questions to put in writing

### To a customs broker
1. For each item, state the 8-digit AHTN 2022 code you would declare and the customs duty, special tax and VAT rates: (a) plastic speedcube; (b) magnetic speedcube; (c) Bluetooth smart cube with built-in lithium cell; (d) ready-to-run 1/10 RC crawler with 2.4 GHz transmitter and LiPo battery in the box; (e) RC excavator or truck scale model; (f) spare transmitter and receiver sold separately; (g) spare LiPo battery; (h) USB or balance charger; (i) spare parts (motors, servos, tyres).
2. What is the ACFTA Form E rate for each line, and the RCEP rate? Which documents and consignment conditions do you need to claim it?
3. Does the USD 50 FOB de minimis exemption apply to goods imported for resale by a registered business? Is it FOB or CIF? How does customs treat repeated small parcels to one consignee?
4. Under Prakas 1002, what are the Category 3 and Category 4 procedures and charges for a USD 50–1,000 and an over-USD 1,000 consignment?
5. Is any of these goods on the Sub-Decree 370 restricted list? In particular, does 8526.92 or a 9503 radio-controlled toy need a TRC or other ministry permit at the border?
6. How is customs value set if the 1688/Taobao invoice value is disputed?
7. Your fee per declaration, typical clearance time by road, sea LCL and air, and whether I can self-declare in ASYCUDA.
8. Which papers do you need for lithium batteries (MSDS, UN 38.3 test summary, DG declaration)?

### To TRC (Telecommunication Regulator of Cambodia)
1. Does a hobby RC car's 2.4 GHz transmitter and receiver (low-power, proprietary FHSS) require Type Approval before import and sale? Please cite the article.
2. Does a Bluetooth Low Energy puzzle cube require Type Approval?
3. Is there any exemption or simplified route for short-range devices or toys, by power level or by quantity?
4. Must the importer hold a Qualified Agent certificate, and does each shipment need an Import Permit? Can a sole proprietor qualify, or only a company?
5. Does the 22 September 2026 announcement apply to these products?
6. Has the draft Prakas on Type Approval and Conformity Assessment (April 2026 consultation) been adopted? If so, from what date, and which class (A, B or C) covers 2.4 GHz RC equipment?
7. Official fees per model and per permit, required test reports (is an FCC or CE RED report accepted?), and processing time.
8. Where is the public list of type-approved models and Qualified Agents, so I can check whether a given brand's radio is already approved?

### To an accountant / tax agent
1. Given my legal form and last 12 months' turnover, which taxpayer class am I in under Prakas 009, and what are the commerce-sector thresholds?
2. Must I register for VAT now? If not, at what turnover? Can I recover import VAT paid at customs?
3. Current patent tax amount and due date for my class and activity codes.
4. Do I need an MOC e-commerce permit, a licence, or only a notification? What is the current fee, validity and portal? Do I also need an MPTC online service certificate and .kh domain?
5. Monthly and annual filings I must make, and bookkeeping standard for my class.
6. Tax treatment of COD cash, courier-collected funds, and KHQR/PayWay settlements.
7. Warranty, return and price-display statements the store must show under the Consumer Protection Law and the Information Standards Prakas.

## 8. UNKNOWNs (ranked by decision impact)
1. Whether 2.4 GHz RC radios and Bluetooth cubes need TRC Type Approval, a Qualified Agent importer, and a per-shipment permit — and at what cost.
2. Actual duty and special-tax rates for 9503, 8526.92, 8507.60, 8504.40; ACFTA and RCEP rates.
3. Whether the draft 2026 Type Approval Prakas is in force.
4. Which e-commerce instrument applies to the founder (depends on legal form and turnover, not in this research); current fees and portal.
5. Commerce-sector taxpayer thresholds; current patent tax.
6. De minimis basis (FOB or CIF) and its use for resale stock.
7. Any forwarder that confirms in writing it carries LiPo packs China to Phnom Penh, and the price.
8. All domestic courier rate cards, COD fees, remittance cycles and battery rules.
9. Official merchant fees and onboarding documents for ABA PayWay, ACLEDA, Wing, Bakong member banks.
10. UN 38.3 and Section II limits text from the current IATA guidance document.
11. Named customs brokers; venue hire terms; any Phnom Penh RC club.
12. Content of SGS GMA Update February 2026 on Cambodia.

Unattributed snippet, deliberately not used: an SGS November 2026 result mentioned "revised standards … transition to 3 February 2027". The snippet did not tie it to Cambodia, so it is excluded.

## 9. Search log (WebSearch only; all WebFetch attempts blocked)

| # | Query (abridged) | Result |
|---|---|---|
| 1 | Cambodia e-commerce permit licence sub-decree 134 exemption | Useful: permit vs licence, law-firm summaries |
| 2 | TRC type approval SRD 2.4 GHz exemption Qualified Agent 2026 | Useful: WTO entry, 2026 draft; no exemption found |
| 3 | Cambodia customs tariff HS 9503 duty rate | No rate |
| 4 | Cambodia de minimis USD 50 express Prakas | Useful: Prakas 1002, FOB/CIF conflict |
| 5 | IATA lithium guidance 2026 SoC PI 966/967 | Useful |
| 6 | GDT taxpayer classification thresholds VAT | Partial |
| 7 | E-commerce exemption natural person turnover | Useful: Prakas 290/20, Notification 1964 |
| 8 | E-commerce permit fee portal | Useful: Joint Prakas 315 fees |
| 9 | TRC Feb/June 2026 SGS GMA (extended) | Useful: 22 Sep 2026 announcement |
| 10 | Prakas 1002 categories thresholds | Partial |
| 11 | 9503 duty rate Cambodia (extended) | No Cambodian rate; US tariff noise |
| 12 | Consumer Protection Law online disclosure warranty | Useful: Information Standards Prakas |
| 13 | TRC Announcement 8866 (extended) | Useful: TRC release confirmed |
| 14 | TRC fee SRD RC toy exemption (extended) | Fee estimate only; no exemption |
| 15 | ACFTA Form E / RCEP rates (extended) | Nothing usable |
| 16 | J&T Cambodia prohibited items, fees, COD | Nothing Cambodian |
| 17 | VET Express price list COD battery | Nothing; FedEx DG surcharge found |
| 18 | ABA PayWay merchant fee onboarding | Scope yes; fees unofficial |
| 19 | SGS GMA Update February 2026 Cambodia | Not retrieved |
| 20 | SGS GMA Update June 2026 Cambodia | Useful: QA tightening, draft Prakas dates |
| 21 | Narmadi TRC process, toys, drones | Useful: toy drones 9503.00.99 restricted |
| 22 | KPMG Prakas 1002 Guideline 2543 (extended) | Useful: GDCE de minimis page, DFDL categories |
| 23 | National Trade Repository 9503 rates (extended) | No official rate |
| 24 | China–Cambodia forwarder battery goods (extended) | Weak: LNL, DB Schenker |
| 25 | Sub-Decree 370 TRC HS list 8526 9503 (extended) | Partial; 8526 coverage unknown |
| 26 | Prakas 009 thresholds, patent tax | Partial; commerce band missing |
| 27 | Cambodia Post / Virak Buntham / ZTO rates | Nothing |
| 28 | Bakong KHQR, ACLEDA, Wing merchant fees | Bank pages only; no fee schedules |
| 29 | J&T Cambodia COD rate (extended) | Nothing Cambodian |
| 30 | IATA 67th UN 38.3 Section II limits | Not retrieved |
| 31 | MOC Notification 1964 conditions | Partial, garbled bands |
| 32 | Cambodia delivery price USD 1–2 COD (extended) | Zippy, Toys&Me only |
| 33 | Taobao/1688 agent Cambodia battery rate (extended) | Jiyun, Yixgroup |
| 34 | Licensed customs broker Phnom Penh list | No list; self-declaration rule |
| 35 | Phnom Penh cubing venue; RC crawler club | WCA venues; no RC club |
| 36 | IATA DGR 68th 2027 lithium changes | Useful |
| 37 | "9503.00" Customs Tariff of Cambodia 2022 | No rate |
| 38–41 | Khmer courier fees; GDT VAT 2026; GMA Labs draft detail; ACFTA 3.0/RCEP | **Not run — search budget exhausted** |

Blocked fetches (host not allowed): tools.customs.gov.kh, www.customs.gov.kh, trc.gov.kh, lic-public.wto.org, www.iata.org, www.sgs.com, www.dekra.com.tw, eleoscompliance.com, www.dfdl.com.
