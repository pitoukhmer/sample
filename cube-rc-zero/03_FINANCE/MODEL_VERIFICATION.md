# Finance model verification (FIN-002)

Last run: 2026-12-20. Command: `python3 03_FINANCE/verify_model.py`. Result: **57 of 57 checks passed**, zero error cells.

Method: the workbook is recalculated headlessly in LibreOffice, then compared with a separate plain-Python calculation typed from the playbook's printed tables (not read from the workbook's own formulas). The VAT switch and mix selector are each flipped and recalculated.

Limit of this check: it proves the arithmetic and the logic of the gates. It does not prove any input. Every price, cost, mix and volume is still an ASSUMPTION until a written quotation or a real order replaces it. A second reviewer (the founder's accountant) should still check VAT treatment.

## What the playbook got right

| Playbook figure | Model result | Verdict |
|---|---|---|
| Seven contribution values (4.50, 9.00, 17.40, 44.27, 102.07, 12.55, 10.75) | identical | Confirmed |
| Weighted AOV $79.14 | 79.135 | Confirmed |
| Contribution/order $22.61, CM 28.57% | 22.611, 28.57% | Confirmed |
| Break-even 80 orders, $6,299.72 | 79.61 exact, 80 whole, $6,299.72 | Confirmed |
| 2.67 orders/day | 2.65 exact (2.67 is 80 ÷ 30) | Rounding only |
| Scenarios −$680 / +$913.32 / +$3,300 | identical | Confirmed |
| $20,000 allocation, cumulative caps + $3,300 reserve | sums to 20,000; 16,700 + 3,300 = 20,000 | Confirmed |

## What the model shows that the playbook does not

1. **The 80-order break-even depends on RC volume the opening stock cannot supply.** In the baseline mix 71.5% of contribution comes from RC vehicles. Break-even needs 20 crawlers and 4 construction units sold per month. The playbook's own opening stock is 20 to 30 crawlers in total and a 2 to 4 unit construction pilot, with reorder lead times of weeks.
2. **With a cube-led start-phase mix, break-even is 135 orders a month, not 80.** Mix (AI assumption): 30% entry, 28% mid, 5% premium, 10% crawler, 1% construction, 20% parts, 6% service. AOV $39.91, contribution $13.34.
3. **If the business is not VAT registered, import VAT becomes a cost.** Baseline contribution drops from $22.61 to $17.74 and break-even rises from 80 to 102 orders. Import VAT cash at the border on the full inventory pools plus inbound reserve is about $1,180 either way.
4. **Buying the full planned inventory in a cube-led start breaches the reserve by day 90.** With a 30/60/90/120 order ramp on the start-phase mix and the planned $9,300 of stock purchases, closing cash falls to $3,274 in month 2 and below after. Holding the month 1 and month 2 reorders at zero until sell-through gates pass keeps cash at about $7,000 at day 90; trimming the first buy to $4,500 keeps it above $9,000.
5. **The reserve covers 1.83 months of fixed costs at zero sales.**

These drive decisions D-007 to D-010 in `00_CONTROL_TOWER/DECISION_LOG.md`.
