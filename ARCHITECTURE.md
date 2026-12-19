# Architecture and system boundaries

CPLACE.MARKET is the commerce operating platform; NEXA is the independent financial infrastructure.
CPLACE.MARKET must not write directly to NEXA financial tables.

## Logical components
- Customer web/mobile storefront and B2B buyer portal.
- Dropshipper/affiliate partner portal.
- API gateway and domain services.
- Catalogue, pricing, carts, orders and customer management.
- Inventory, warehouses, suppliers and procurement.
- Marketing, attribution and commission eligibility.
- Fulfilment, courier/logistics, returns and support.
- NEXA API boundary, events and reconciliation.
- Analytics, administration, security and audit.

## Data ownership
| Data | System of record |
|---|---|
| Products, categories, price books | CPLACE.MARKET |
| Inventory balances and movements | CPLACE.MARKET |
| Orders and order items | CPLACE.MARKET |
| Suppliers and purchase orders | CPLACE.MARKET |
| Dropshipper attribution/commission rules | CPLACE.MARKET |
| Shipment and returns lifecycle | CPLACE.MARKET |
| Payment verification and provider references | NEXA |
| Financial ledger, settlement and payout execution | NEXA |

## Core order-to-cash flow
1. CPLACE.MARKET validates price and reserves stock.
2. CPLACE.MARKET requests a payment intent from NEXA.
3. NEXA routes collection and verifies provider result.
4. NEXA sends a signed, unique event to CPLACE.MARKET.
5. CPLACE.MARKET validates event and updates order.
6. CPLACE.MARKET fulfils and evaluates returns/fraud conditions.
7. Eligible commercial obligations are submitted to NEXA.
8. NEXA validates, records and executes payouts; CPLACE.MARKET consumes status events.

## Financial principles
- Supplier procurement payable is separate from retail proceeds.
- Supplier payment must not be duplicated from every customer order.
- Dropshipper commission is conditional on contract and eligibility checks.
- Cash collected is not the same as profit or distributable funds.
- NEXA is the financial execution and ledger authority.
