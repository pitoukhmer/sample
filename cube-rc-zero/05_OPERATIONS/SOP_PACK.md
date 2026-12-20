# Operations SOP pack (OPS-001)

Each SOP lists who does it, the steps, the evidence it must leave, and when to escalate. "Owner" means the founder. "Ops" is whoever packs that day; in a solo launch it is the founder wearing a second hat, but the evidence still gets recorded. Records go in `04_COMMERCE/CUBE_RC_ZERO_Master_Workbook.xlsx` (tab named in each SOP). Battery and safety text here is operating procedure, not a substitute for a reviewed site safety procedure.

## SOP-01 Receiving and QC
Who: Ops receives, Owner releases. Tab: RECEIVING.
1. Before opening, photograph all six sides of each carton and the label. Note crushed or wet cartons on the courier slip before signing.
2. Count cartons, then units, against the packing list. Record shortages the same day.
3. Compare model, revision, colour and barcode with the golden sample. Any mismatch stops the line: stock goes to QUARANTINE, supplier claim opened.
4. Cubes: visual check on every unit, function test (all six faces, alignment, magnets, accessories) on 5 per model or 10%, whichever is larger. Any defect found raises that model to 100%.
5. RC, first three orders: 100% function check. Power on, bind, steer both ways, throttle both ways, failsafe with transmitter off. Record one continuous video per unit.
6. Batteries: read the label, confirm V, mAh and Wh match the documents. Swelling, damage, odour or loose leads go straight to SOP-12 without charging.
7. Enter saleable, quarantine and shortage counts. Owner signs `Release_By`. Nothing is listed for sale before release.
Evidence: carton photos, count sheet, QC video links, signed release.
Escalate: revision mismatch, more than 3% cube defects or any RC safety fault means supplier HOLD and no balance payment on any open PO with that supplier.

## SOP-02 Bin locations and stock states
Bins: `C-` cube shelf, `R-` RC shelf, `P-` parts bins by platform, `D-` demo units, `Q-` quarantine, `X-` returns awaiting decision, `B-` batteries (metal cabinet or fire-resistant box, away from stock). One SKU, one bin, written in the SKU tab. Demo units carry a `NOT FOR SALE AS NEW` label. Stock states: AVAILABLE, RESERVED, DEMO, QUARANTINE, RETURNED, SOLD.

## SOP-03 Stock counts
Weekly: all RC vehicles and the top five cube SKUs. Monthly: everything. Count blind (do not look at the system number first), then compare. Stock accuracy = correct records ÷ records counted. A variance on an RC unit is investigated the same day and blocks any reorder for that SKU until explained.

## SOP-04 Order capture and verification
Who: whoever answers the chat. Tab: ORDERS.
1. Capture need: budget, experience, use. Offer two options.
2. Confirm exact SKU, colour, quantity, compatibility.
3. Check the bin, not memory. Set the unit to RESERVED.
4. Quote product + delivery = total. State dispatch day.
5. Send the confirmation template (playbook section 11, KH or EN). Wait for CONFIRM in writing.
6. Create the Order_ID (`CRZ-YYMMDD-nn`) and record channel and Content_ID ("Which video helped you?").
Escalate: customer wants a model not in the SKU tab. Answer "interest list only", never take money for unverified stock.

## SOP-05 COD
Confirm name, phone, full address, landmark, model, total, delivery fee and window in writing. COD is offered for orders under the high-value line. One failed COD delivery at an address means prepayment next time, with the reason recorded. Cash or courier COD remittance is reconciled daily against the ORDERS tab. Any difference blocks new COD releases until explained.

## SOP-06 High-value prepayment
High-value line: any RC vehicle, any order of US$100 or more, any customised setup, any provincial RC delivery (ASSUMPTION, adjust after 30 orders). Ask for a disclosed deposit (suggested 30%) or full payment by the approved bank or KHQR method to the business account. Never ask for friends-and-family transfers. Record the payment reference. Refund path stated in the same message.

## SOP-07 Packing
1. Pick by SKU and revision from the bin on the order.
2. Check included items against the SKU tab list.
3. Cubes: bubble sleeve, box, learn card. RC: original box inside an outer carton with corner protection; battery disconnected and terminals protected as the manufacturer describes.
4. Add the quick-start card and support contact. Never add a "free" battery or charger that is not the specified one.
5. Label without exposing more personal data than the courier needs.
Evidence: `Picker` and `QC_By` initials on the order row.

## SOP-08 Pre-dispatch RC video
For every RC vehicle: one continuous 30 to 60 second clip showing the order ID on paper, the model and serial or batch, included items laid out, power on, steer, throttle, then the item going into the box. Store the link in `Predispatch_Video_Link`. Send to the customer on request. Do not show address labels or payment screenshots. Not for public content without the customer's permission.

## SOP-09 Dispatch
Two cut-offs a day (suggested 11:00 and 16:00). Hand over only to the approved courier for that product class; battery goods only to a courier that has accepted them in writing. Record tracking, send it to the customer. An order is DELIVERED only when the courier confirms it.

## SOP-10 Daily reconciliation
End of day: payments received = orders marked paid; COD expected = courier statement; units out = units reserved. Three ticks or an explanation. Under 10 minutes when done daily.

## SOP-11 Returns, warranty and repair intake
Tabs: WARRANTY, REPAIR.
1. Ask for order number, model, a short video of the fault and the purchase date.
2. Acknowledge within 1 business day. Open a Case_ID (`W-YYMMDD-nn`) or Repair_ID (`RP-YYMMDD-nn`).
3. Classify: arrival damage, manufacturing defect, wear, crash, water, modification, battery.
4. On physical receipt: photograph, list items left, check the battery (SOP-12 if suspect). Send the "repair received" reply.
5. Diagnose within 3 business days. Quote parts + labour + consumables. No paid work without written approval.
6. Repair, test on video, return with a 2-minute handover. Keep failed parts for the claim period.
7. Status update at least every 7 days. Close the case with cost and charge so contribution is visible.
Published warranty terms are per SKU and only after supplier terms and legal review; until then say "we will check and reply within one business day".

## SOP-12 Battery quarantine
1. Stop use, stop charging. Do not puncture, press, open or film it.
2. Smoke, fire or fast heating: everyone out, call emergency services. Stock does not matter.
3. If safe to approach, isolate it from people and combustibles using the reviewed site procedure. Do not carry a hot pack through the shop.
4. Label `QUARANTINE — DO NOT CHARGE / DO NOT SELL / DO NOT SHIP`. Record order, SKU, battery details, photos.
5. Ask the supplier and a qualified local adviser for the disposal route. Never ordinary rubbish, never ordinary courier.
Owner action before the first RC unit arrives: buy a fire-resistant battery box and agree the site procedure (TASK OPS-009).

## SOP-13 Incident handling
Any safety event, customer injury claim, data leak, payment mismatch over US$20 or content rights complaint: write what happened, when, who, evidence, within 24 hours, in `05_OPERATIONS/INCIDENT_LOG.csv`. Stop the affected activity first (stop-sale, stop-ship, remove content), investigate second. Add the lesson to the relevant SOP within 48 hours.

## SOP-14 Customer support
One reply voice, Khmer first, English when the customer writes English. First response target: same day in opening hours. Always two options, never only the most expensive. Never claim "authorized", "waterproof", "for all ages" or a warranty period that is not in the SKU tab. Templates: playbook section 11.

## Evidence summary

| SOP | Evidence left behind | Where |
|---|---|---|
| 01 | Carton photos, count, QC video, release signature | RECEIVING |
| 03 | Count sheet, accuracy % | KPI |
| 04-06 | Written CONFIRM, payment reference | ORDERS |
| 07-09 | Picker, QC_By, video link, tracking | ORDERS |
| 10 | Daily three-tick note | KPI notes |
| 11 | Case timeline, cost, charge | WARRANTY, REPAIR |
| 12-13 | Quarantine record, incident row | INCIDENT_LOG |
