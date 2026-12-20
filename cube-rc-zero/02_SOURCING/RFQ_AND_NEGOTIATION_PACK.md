# Sourcing message pack (SRC-002)

Status: DRAFTS. Nothing here has been sent. Every send needs founder approval (see APPROVAL_QUEUE A-002). Replace bracketed fields. The base RFQ in English and Chinese is in the playbook section 7 and is kept unchanged; this pack adds what the playbook lacked: follow-ups, negotiation branches, sample order, clarification questions, inspection instructions and late-delivery scripts.

Rules that never bend in negotiation: no payment to a beneficiary that does not match the verified contract entity; no request to undervalue, mislabel or hide batteries; no model or component substitution without written approval; no "authorized" claim on our side until the brand confirms it through its own official contact.

Chinese text was written by AI. Have a Chinese-reading contact glance over the first message you send to each supplier.

## 1. First contact when the RFQ gets no reply (day 3)

EN:
```text
Hello [NAME], following up on our wholesale RFQ of [DATE] for [BRAND/MODEL]. We are a Cambodia specialist retailer placing a small, controlled first order with planned reorders. Could you confirm who handles overseas wholesale and send your price list, MOQ per model and company registration details? If another channel is better (WeChat, email, distributor), please tell us which. Thank you, [NAME], [STORE], Cambodia.
```
ZH:
```text
[姓名]您好，跟进我们[日期]发出的[品牌/型号]批发询价。我们是柬埔寨的专业零售商，首单数量有限，后续会持续补货。请告知负责海外批发的同事，并提供价格表、各型号起订量及公司注册信息。如有更合适的联系方式（微信、邮箱或代理商），也请告知。谢谢！[姓名]，[店铺]，柬埔寨。
```

## 2. Second follow-up (day 7), then stop

EN:
```text
Hello [NAME], a final follow-up on our RFQ for [BRAND/MODEL]. If you do not supply small overseas retailers directly, could you name your authorized distributor for Cambodia or Southeast Asia? We will close this inquiry on [DATE] and proceed with other suppliers. Thank you.
```
ZH:
```text
[姓名]您好，这是关于[品牌/型号]询价的最后一次跟进。如贵司不直接向海外小型零售商供货，能否告知柬埔寨或东南亚的授权经销商？我们将于[日期]关闭本次询价并与其他供应商推进。谢谢。
```
After two follow-ups with no answer, mark the supplier `NO RESPONSE` in SUPPLIERS and move to the backup. Do not chase a third time.

## 3. Clarification questions (send after the first reply)

EN:
```text
Thank you for the quotation. To compare suppliers fairly, please confirm:
1. The exact legal entity that will sign the contract, issue the invoice and receive payment (Chinese name and Unified Social Credit Code).
2. Whether the quoted price is EXW or FOB, which city or port, and how long the price is valid.
3. Whether we may mix models and colours inside one carton and inside the MOQ.
4. The exact revision or production batch you will ship, and whether it matches the sample.
5. For RC: battery voltage, capacity and Wh; whether the battery is installed, packed with the vehicle or separate; UN 38.3 test summary and SDS for that exact battery; transmitter frequency and output power.
6. Spare parts: the parts list with prices, MOQ per part and lead time. Can parts ship in the same carton as vehicles?
7. Your defect policy for dead-on-arrival units and the evidence you need (photo, video, serial).
8. Whether you already have a distributor in Cambodia, Thailand or Vietnam, and whether you would prefer us to buy through them.
```
ZH:
```text
感谢报价。为便于公平比较，请确认：
1. 签订合同、开具发票及收款的法定主体全称（中文名称及统一社会信用代码）。
2. 报价为 EXW 还是 FOB，对应城市或港口，以及报价有效期。
3. 同一箱内及起订量内是否可以混款、混色。
4. 实际出货的版本或生产批次，是否与样品一致。
5. RC 产品：电池电压、容量及瓦时数；电池为装机、随车包装还是单独包装；该型号电池的 UN 38.3 测试概要及 SDS；遥控器频率及发射功率。
6. 配件：配件清单、价格、每款起订量及交期。配件能否与整车同箱发货？
7. 到货即坏的处理政策及所需证据（照片、视频、序列号）。
8. 贵司在柬埔寨、泰国或越南是否已有经销商，是否希望我们通过其采购。
```

## 4. Negotiation branches

Decide your walk-away numbers in `LANDED_COST` before any negotiation. Trade things the supplier values (clear spec, quick payment against inspection, reorder forecast, content exposure) for things you need (lower MOQ, mixed cartons, parts, documents). Never trade away verification.

| Situation | Say this (EN) | 中文 | Your fallback |
|---|---|---|---|
| Price too high for the CM floor | "At this price our landed cost leaves less than [X]% margin, so we cannot list it. If you can reach [TARGET] at [QTY], we can confirm a first order this month and share our reorder plan." | "按此价格，我们的落地成本利润不足[X]%，无法上架。如[数量]能做到[目标价]，我们本月可确认首单并提供补货计划。" | Ask for the next tier price and what quantity unlocks it; otherwise drop the SKU, not the control |
| MOQ too high | "Our first order is a market test. Can you accept [QTY] per model for the first order, with normal MOQ from the second?" | "首单为市场测试。首单每款能否接受[数量]，第二单起按正常起订量？" | Offer to pay a small-order surcharge shown as a separate line; or buy through their named distributor |
| No mixed cartons | "We can accept full cartons if we may mix colours within the same model." | "如同一型号可混色，我们可以接受整箱。" | Reduce the model count rather than over-buy |
| Sample cost | "We will pay for samples and freight. Please credit the sample value against the first bulk order." | "样品及运费由我方支付，请在首批大货中抵扣样品费。" | Pay without credit; samples are cheap insurance |
| Lead time unclear | "Please confirm the ship date in writing on the proforma invoice. We plan inspection [N] days before it." | "请在形式发票上书面确认发货日期。我们计划在发货前[N]天验货。" | Add a late-delivery clause (section 8) |
| Packaging weak | "The sample carton would not survive courier handling. Please quote reinforced inner packaging, or we will repack and need the price reduced by [X]." | "样品外箱无法承受快递运输。请报加强内包装的价格，否则我方需重新包装并希望单价下调[X]。" | Budget packaging in LANDED_COST col F |
| Parts refused | "We do not sell an RC model without a parts route. Without the parts list and prices we cannot order this platform." | "没有配件渠道的 RC 车型我们不销售。如无法提供配件清单和价格，我们无法订购该平台。" | Walk away. This is a critical failure, not a negotiating point |
| Documents incomplete | "Our forwarder will not accept the shipment without the UN 38.3 test summary and SDS for this exact battery. Please send them before we pay the deposit." | "没有该型号电池的 UN 38.3 测试概要和 SDS，货代不接收货物。请在我们支付定金前提供。" | Walk away |
| Payment terms | "We propose 30% deposit and 70% after passed pre-shipment inspection and before shipment." | "我们建议 30% 定金，70% 在出货前验货通过后、发货前支付。" | First order only: accept up to 50/50 if every other gate is green. Never 100% upfront to an unverified entity |
| Asked to pay a personal or different account | "Our policy only allows payment to the company named on the contract and invoice. Please provide that company's account." | "我方规定只能向合同及发票上的公司账户付款，请提供该公司的对公账户。" | Stop. Critical failure until resolved in writing |
| Offered a lower customs value | "Please invoice the true transaction value. We declare actual values only." | "请按实际成交金额开具发票，我们只按真实价值申报。" | Stop if they insist. Critical failure |

## 5. Paid sample order

EN:
```text
Sample order request — [STORE], Cambodia
Please prepare a proforma invoice for these paid samples:
1. [EXACT MODEL / REVISION / COLOUR] x [QTY]
2. [EXACT MODEL / REVISION / COLOUR] x [QTY]
For RC: include the standard battery, charger and transmitter exactly as retail, plus one set of common spare parts: [LIST].
Please confirm: the samples come from current production; the bulk order will match them; unit price, sample freight and total; ship method and tracking; and that the invoice shows the true value and an accurate description including batteries.
Ship to: [FORWARDER WAREHOUSE OR ADDRESS]. Mark the carton "[STORE] SAMPLE [DATE]".
```
ZH:
```text
样品订单——[店铺]，柬埔寨
请为以下付费样品开具形式发票：
1. [准确型号/版本/颜色] × [数量]
2. [准确型号/版本/颜色] × [数量]
RC 产品：请按零售标准配置附带电池、充电器和遥控器，另加一套常用配件：[清单]。
请确认：样品来自当前生产批次；大货与样品一致；单价、样品运费及总额；发货方式及运单号；发票按真实金额开具，并如实描述（包括电池）。
收货地址：[货代仓库或地址]。外箱请标注"[店铺] SAMPLE [日期]"。
```

## 6. Pre-shipment inspection instructions (for an inspector or a live video call)

```text
Inspection brief — PO [NUMBER], supplier [VERIFIED ENTITY], date [DATE]
1. Count: cartons and units against the packing list. Record shortages.
2. Identity: model, revision, colour and barcode on 100% of cartons and a random [N] units per model against the golden sample photos.
3. Function: cubes, [N] per model: turn all six faces, check alignment, magnets, accessories. RC, 100% on the first order: power on, bind, steering left/right, throttle forward/reverse, failsafe with transmitter off, lights or sound where fitted.
4. Battery: label voltage, capacity and Wh match the documents; no swelling, damage or loose leads; installed or packed-with exactly as declared.
5. Appearance: scratches, missing stickers, damaged boxes. Classify critical / major / minor.
6. Documents in the carton: manual, warranty card, parts list where promised.
7. Packaging: inner protection, carton strength, carton marks. Photograph six sides of one master carton.
8. Evidence: photo of every defect with the unit, one continuous video of the RC function test, signed count sheet.
Result: PASS / PASS WITH NOTED DEFECTS / FAIL. Balance payment and freight release only after PASS in writing from [FOUNDER].
```
ZH (send to supplier so they know what will be checked):
```text
出货前验货说明——订单[编号]
验货内容：箱数及数量、型号/版本/颜色/条码与确认样品一致、功能测试（魔方每款抽检[N]个；RC 首单 100% 通电、对频、转向、油门、失控保护）、电池标签与文件一致且无鼓包破损、外观、随箱文件、包装及箱唛。需提供缺陷照片、RC 功能测试连续视频及签字的数量确认表。验货书面通过后，我方再支付尾款并安排发货。
```

## 7. Defect claim

EN:
```text
Claim [ID] on PO [NUMBER], received [DATE]. [QTY] units of [MODEL] have [DEFECT]. Evidence attached: photos, video, batch or serial. Under our agreed terms we request [replacement units / credit of AMOUNT / parts] with the next shipment or by [DATE]. Please confirm within 3 working days.
```
ZH:
```text
订单[编号]索赔[编号]，到货日期[日期]。[型号]共[数量]件存在[缺陷]。附证据：照片、视频、批次或序列号。按约定条款，我方要求在下次发货或[日期]前[补发/退款金额/补配件]。请在 3 个工作日内确认。
```

## 8. Late delivery

EN:
```text
PO [NUMBER] was confirmed to ship on [DATE] and has not shipped. Please send today: the actual ship date, the reason, and photos of finished goods. If the goods will not ship by [DATE + 7], we will ask for [a price reduction of X% / cancellation and deposit refund] as written in the PO.
```
ZH:
```text
订单[编号]原定[日期]发货，至今未发。请今天提供：实际发货日期、延误原因及成品照片。如[日期+7天]前仍无法发货，我方将按订单约定要求[降价 X% / 取消订单并退还定金]。
```
Put the late-delivery remedy in the PO before paying the deposit; it cannot be added afterwards.

## 9. Brand authority check (send to the brand's own official contact, not the seller's)

EN:
```text
Hello, we are a retailer in Cambodia. A company named [CHINESE LEGAL NAME], USCC [CODE], has offered us [BRAND] products as [your authorized distributor / your sales company]. Can you confirm whether this company is authorized to sell [BRAND] for export to Cambodia, and whether products bought from them receive your warranty and parts support? Thank you.
```
ZH:
```text
您好，我们是柬埔寨的零售商。[中文法定名称]（统一社会信用代码[代码]）以[贵司授权经销商/销售公司]身份向我们报价[品牌]产品。请确认该公司是否获授权向柬埔寨出口销售[品牌]产品，以及通过其购买的产品是否享有贵司保修和配件支持。谢谢。
```

## 10. Critical failures (override any score)

Bank or entity mismatch without verified resolution. Refusal of live verification. Falsified or inconsistent documents. Missing battery evidence. Sample fails safety or function. Request to undervalue or conceal batteries. Brand authority cannot be verified. Substitution without written approval. Any one of these sets the supplier to `HOLD` or `REJECTED` in the master workbook regardless of price.
