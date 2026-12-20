# KPI dictionary

Definitions are fixed. Change one only with a dated DECISION_LOG entry. Source tab is in the master workbook unless stated.

| KPI | Formula | Source | Use |
|---|---|---|---|
| Net sales | Price paid for goods and services, less discounts, excluding VAT where VAT applies. Delivery charged is recorded separately | ORDERS | Base for all margins |
| Landed cost per saleable unit | (invoice + special packaging + inbound freight + insurance + non-recoverable duty and tax + broker + inspection) ÷ saleable units received | Finance model LANDED_COST | Pricing, buy decision |
| Order contribution | Net sales − landed cost − payment or marketplace fees − packaging − delivery subsidy − warranty/return reserve − variable labour | ORDERS | Positive by SKU and week |
| Contribution margin % | Contribution ÷ net sales | ORDERS | Floors: 35% cubes and parts, 20% RC (assumptions) |
| Operating result | Contribution − fixed operating costs. Excludes owner pay, income tax, depreciation, finance cost | KPI | Freeze test |
| Break-even orders | Fixed costs ÷ weighted contribution per order at the actual mix | Finance model BREAKEVEN | Checkpoint, not forecast |
| Cash available | Reconciled bank and cash − approved liabilities. Stock is never cash | KPI | Weekly |
| Reserve | $3,300 protected. Breach = CASH-FREEZE | Finance model CASHFLOW | Weekly |
| Qualified message | A message with a relevant need plus at least one of: budget, model, experience, compatibility, timing, delivery place. "Price?" alone is not qualified | CONTENT | Per content ID |
| Conversion | Paid orders ÷ qualified conversations, same period | KPI | Diagnose offer and trust |
| AOV | Net sales ÷ paid orders | KPI | Never raise by pushing bad-fit products |
| Parts attach rate | RC orders with a relevant paid part or accessory ÷ RC orders | KPI | Ownership quality |
| On-time dispatch | Orders dispatched within the promised window ÷ dispatchable orders. Only customer-requested delays excluded | KPI | Gate 95% |
| Stock accuracy | Correct counted SKU-location records ÷ records counted | KPI | Gate 98% |
| Sell-through | Units sold ÷ units available for sale, same period and same starting stock | Finance model INVENTORY | Reorder gates 35% at 30 days cubes, 45% at 60 days RC |
| Reorder point | Average daily unit sales × replenishment lead time in days + safety stock | INVENTORY | Reorder trigger after gate passes |
| Defect/return rate | Cases ÷ delivered units, matched cohort | WARRANTY | Hold at 3% cubes, 5% RC, 20% cluster |
| Repair turnaround | Returned date − physical receipt date | REPAIR | Target 7 days or disclosed parts delay |
| Repeat purchase | Customers with another paid order within 30 days ÷ eligible first-time customers, by acquisition week | KPI | Cohort view |
| Content-to-order | Paid orders carrying a Content_ID | ORDERS, CONTENT | Repeat or stop a format |
| Content contribution after spend | Attributed contribution − refunds − direct boost spend | Finance model AD_DECISION | SCALE, HOLD, FREEZE |
| Export delivered contribution | Contribution after international shipping, destination charges borne by us, payment fees and returns | EXPORT_TESTS | Country stop rule |
