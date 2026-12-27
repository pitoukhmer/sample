# Human action cards (three current priorities)

Full list of human tasks is in TASK_BOARD.csv. Only three are shown at a time.

## H-001 Give me the store and the business facts
- Outcome: I can audit the real store and set the VAT and permit switches. Why now: every commerce task and the finance model's biggest unknown wait on it. Depends on: nothing. Time: 30 minutes. Cost cap: $0.
- Steps:
  1. Write the store URL and platform name (Shopify, WooCommerce, Facebook Shop, other).
  2. In the store admin, export the last 90 days of orders and the product list as CSV. If there is no export, screenshot the order list and the product list.
  3. Note which payment methods are live (ABA, KHQR, COD, cards).
  4. Answer five lines: legal form (sole proprietor or company); VAT registered yes/no; taxpayer class; e-commerce permit or licence held yes/no; staff count.
  5. Put the files in `cube-rc-zero/04_COMMERCE/store_input/` or upload them in chat. No passwords.
- Safety: remove customer phone numbers and addresses from exports, or tell me and I will strip them before anything is saved.
- Proof to return: URL, two exports or screenshots, the five answers.
- What I do next: run the audit checklist in `04_COMMERCE/STORE_AUDIT.md`, set `ASSUMPTIONS!B6`, rerun the model, and return a keep/improve/build decision with a fix list.
- Fallback: if there is no real store yet, say so. I will then compare the lowest-effort options instead of auditing.

## H-002 Logged-in market check and mystery shop
- Outcome: real prices, terms and customer words replace search snippets. Why now: positioning and the RC hold rest on unconfirmed listings. Depends on: nothing. Time: 45 to 60 minutes. Cost cap: $0. Buy nothing.
- Steps:
  1. Open cubearena.com, rccambodia.com and the TSG Hobby Cambodia Facebook page on your phone. Screenshot the price of: MoYu RS3M V5, GAN 356 RS2, GAN 356 ME; FMS FCX24; HobbyPlus CR-18. Screenshot each delivery, returns and warranty page.
  2. Message each seller as an ordinary customer. Cube seller, Khmer: `សួស្តីបង Rubik សម្រាប់អ្នកទើបរៀន មានមួយណាខ្លះ តម្លៃប៉ុន្មាន? មានធានាប៉ុន្មានថ្ងៃ? ដឹកទៅខេត្តបានទេ?` (Hello, which cube for a beginner, what price, how many days warranty, do you deliver to provinces?)
     RC sellers, Khmer: `សួស្តីបង FCX24 ឬ CR-18 មានស្តុកទេ តម្លៃប៉ុន្មាន? បើខូច មានគ្រឿងបន្លាស់ និងជួសជុលឲ្យទេ? ថ្មបន្ថែមមានលក់ទេ?` (Is FCX24 or CR-18 in stock, what price, do you have parts and repair, do you sell spare batteries?)
  3. Send me links to the pages you called Cube Cambodia, Game Box, Itzuke Cubing and AWF Trail Crew.
  4. Copy 20 real customer questions from your own inbox and from public comments under those sellers' posts into `01_RESEARCH/CUSTOMER_VOICE_LOG.csv`, or paste them in chat.
- Safety: be truthful if asked who you are. Do not ask for supplier names or anything confidential.
- Proof to return: screenshots with dates visible, the replies, the links, the 20 questions.
- What I do next: log replies as QUOTED rows in PRICE_SNAPSHOTS, update the market map and decision D-010 and D-013, re-rank the content calendar.
- Fallback: if a seller does not reply in 48 hours, record "no reply" and the time; that is itself a service benchmark.

## H-004 Send the supplier RFQs (A-002 approved 2026-12-27)
- Outcome: the first real quotations, so prices and margins stop being assumptions. Why now: with compliance handled by you (D-017), supplier prices are the main thing between today and a buy decision. Depends on: nothing. Time: 30 to 40 minutes. Cost cap: $0.
- Steps:
  1. Open `02_SOURCING/A-002_RFQ_SEND_READY.md`. Fill your business name and contact in each message.
  2. Check each email address on the supplier's own website (mine came from search snippets).
  3. Reply "A-002 approved" to me, or edit first.
  4. Send the five messages from your business email. Fill the send log at the bottom of the file.
- Safety: do not pay anything, including "membership" or "VIP" fees, before I have scored the reply. Never pay a personal account.
- Proof to return: forwarded replies, price lists or screenshots.
- What I do next: enter every line in the landed-cost sheet, compare against local prices, score each supplier, and give you a buy list with quantities for the first cube order and a go or no-go on RC with numbers.
- Fallback: no reply in 3 days, send follow-up 1 from the pack; none by day 7, follow-up 2, then I switch to the backup supplier.

Note: the compliance questions (old card H-003) are closed. You are handling import, customs and tax yourself (D-017).

Next in line: CON-003 (Khmer read-through of the 30 video briefs), MED-002 (upload a Khmer font), CON-004 (film C1, C2, C3).
