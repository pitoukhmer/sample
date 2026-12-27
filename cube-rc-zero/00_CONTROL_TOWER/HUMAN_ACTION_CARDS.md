# Human action cards (three current priorities)

Full list of human tasks is in TASK_BOARD.csv. Only three are shown at a time.

## H-001 Unit costs, real stock and photos for Kbach Cube
- Outcome: I can check the margin on every product and you fix the biggest sales gap on the site. Why now: 27 of 29 products have no photo, and I cannot tell whether $2.50 and $6.50 prices make money. Time: 20 minutes for the numbers, about 2 hours for photos. Cost cap: $0.
- Steps:
  1. Open `04_COMMERCE/KBACH_CUBE_CATALOGUE_2026-12-27.csv`. For each product tell me what you paid per unit and how many you really hold (every one currently shows 10). Pasting a list in chat is fine.
  2. Tell me how many orders the store has had, and whether the admin can export them.
  3. Photograph each stocked model on a plain background in daylight: front, in the hand, box with contents. Upload through your admin as usual.
  4. Read the draft warranty text in `04_COMMERCE/STORE_AUDIT.md` and tell me the real number of days you want.
- Proof to return: the cost and stock list; a note when photos are up.
- What I do next: margin per product, a keep / reprice / drop list, the first reorder plan, and Khmer and English product copy for all 29.
- Fallback: if you do not have costs to hand, send the supplier invoice or order screenshot and I will work them out.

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
