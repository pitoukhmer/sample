# Existing store audit (COM-001)

Status: **BLOCKED on input.** The existing online store is not in this workspace. The repository holds a PyroCMS sample module and unrelated reports. `bunna-store/` is a launch workbook for a physical family shop in Kandal, a different business, so it was not treated as the store. No store URL, platform name or admin export was supplied. Nothing was rebuilt and nothing will be until the audit shows a real gap (DECISION D-003).

## What I need (Human Action Card H-001)
Store URL; platform (Shopify, WooCommerce, Facebook Shop, other); a 90-day export of orders, products, traffic, delivery failures and returns; which payment methods are live; which permits and tax registrations the business holds. Read-only access or exports are enough. Do not send passwords in chat.

## Audit checklist I will run on receipt

| Area | Check | Pass rule |
|---|---|---|
| Catalog | Exact model, revision, colour, included items, stock state per SKU | Every listed SKU maps to a SKU-tab row |
| Languages | Khmer and English pages, Khmer font rendering on mobile | Both readable on a 360 px screen |
| Order paths | Checkout, Messenger/Telegram assisted order, COD | One Order_ID across store, chat, payment, packing |
| Payments | KHQR, bank, cards; sandbox available | Test payment and refund succeed in test mode |
| Policies | Delivery, warranty, returns, support pages | One consistent published policy |
| Navigation | Playbook section 9 tree | Buildable without custom code |
| Tracking | Content_ID to inquiry to order; consent notice | Order rows carry Content_ID |
| Speed and mobile | Lighthouse mobile run from this container | Performance and accessibility scores recorded |
| Security | HTTPS, admin 2FA, backups, staff roles | 2FA on; backup restore tested |
| Data | Customer data access limits | Only operational need |

## Decision rule
Keep and improve the current store if it can do catalog, Khmer/English, assisted orders, COD and one local payment method. Build only for a gap the platform cannot close with configuration or a standard plugin. Internal tools stay as the two workbooks until a process outgrows them: `CUBE_RC_ZERO_Master_Workbook.xlsx` (13 tabs) and `03_FINANCE/CUBE_RC_ZERO_Finance_Model.xlsx`.

## Founder launch checklist (applies whatever the platform)
1. Navigation tree created as drafts. 2. Policy pages reviewed and consistent. 3. Test order placed end to end from a phone in Khmer. 4. Test payment and refund in sandbox. 5. Content_ID field on orders. 6. 2FA and backup confirmed. 7. Only then publish, with approval A-005.
