# Operating cadence, gates and stop rules (HND-001)

## Daily AI briefing (I produce it at the start of each session from MASTER_STATE and the workbooks)
Cash vs reserve. Orders, contribution and failed deliveries yesterday. Open approvals. Evidence received since last session and what I did with it. Blockers with an owner. The three human cards. One recommendation, with evidence link, cost, contribution effect, risk, owner and how it will be verified.

## Weekly owner review, 45 minutes (playbook section 15)
Cash and holds 5. Orders and contribution by channel and content ID 10. Sell-through, aging, defects, reorder decisions from the INVENTORY sheet 10. Content outcomes, three repeats and two tests 10. Approvals with owner, deadline and cap 10.

## Gate reviews

| Gate | When | Passes only if |
|---|---|---|
| G-30 | Day 30 | Store audited; accountant, broker and TRC answers in writing; at least 2 supplier files past registry and entity match; samples ordered; 20+ videos published; 50 logged customer questions |
| G-60 | Day 60 | Receiving QC complete on first cube order; stock records match; first 4 weeks of orders with contribution captured per order |
| G-90 | Day 90 | Reorder decisions made per SKU from the INVENTORY sheet; cash above reserve; RC go or no-go decided from written dealer price, TRC, battery freight and parts evidence |
| G-12M | Month 12 | 100+ cumulative paid orders, four consecutive positive-contribution weeks, on-time dispatch 95%+, stock accuracy 98%+. Opens the first cube-only export test |
| G-18M | Month 18 | First export test met its stop rules with positive delivered contribution. Opens the second country |
| G-24M | Month 24 | Two countries with positive repeat economics. Only then consider a one-country RC export pilot with written destination approvals |

## Stop rules (any one triggers; resume needs the owner's written decision in DECISION_LOG)

| Rule | Trigger | Immediate action |
|---|---|---|
| STOP-SHIP | Radio, battery, customs or destination approval missing; received revision differs from spec; courier has not accepted battery goods in writing | Nothing leaves; affected stock to quarantine |
| STOP-SALE | Safety concern; negative contribution at the actual price without a written capped exception; advertised warranty, parts, delivery or refund cannot be honoured | Delist; tell affected customers the next update date |
| CASH-FREEZE | Closing cash below the $3,300 reserve, or four-week contribution below fixed costs while cash is falling (AD_DECISION!B6) | No new SKUs, no broad ads, no reorders; parts, education and service only |
| SUPPLIER-HOLD | Any critical failure in the sourcing pack section 10 | No payment, no PO, no balance release |
| CONTENT-RIGHTS | No permission record, or the owner objects | Remove or hold the asset the same day |
| EXPORT-STOP | Unexpected destination charge on a customer, undelivered contribution negative, or a customs problem unresolved | Stop that country's ads and orders |

## Verification rule
Nothing is marked VERIFIED by the person or agent who produced it. Finance: `verify_model.py` plus accountant review of VAT treatment. Compliance: written answers from the broker, TRC and accountant, not research snippets. Media: native Khmer reader signs captions. Code and store changes: tested in sandbox, then founder checks on a phone.
