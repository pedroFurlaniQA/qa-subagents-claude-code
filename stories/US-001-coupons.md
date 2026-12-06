# US-001 — Coupons and shipping in the cart

**As** a store customer
**I want** to apply a coupon to my cart
**So that** I pay less for my order

## Business rules

1. The customer adds items by providing SKU, unit price and quantity.
   - Price must be greater than zero.
   - Quantity per item must be between 1 and 10 (inclusive).
2. Standard shipping is **$20.00**. An empty cart pays no shipping.
3. Available coupons (case-insensitive; leading/trailing spaces are ignored):
   - `SAVE10`: 10% off the subtotal **for subtotals of $100.00 or more**.
   - `FREESHIP`: free shipping **for subtotals of $200.00 or more**.
4. **Only one coupon per order.** Trying to apply a second coupon must be rejected with an error.
5. An unknown coupon must be rejected with an error.
6. Total = subtotal − discount + shipping, rounded to 2 decimals and never negative.

## Acceptance criteria

- Subtotal of exactly $100.00 with `SAVE10` → total $110.00 (90 + 20 shipping).
- Subtotal of $250.00 with `FREESHIP` → total $250.00.
- Coupon `xyz` → error "invalid coupon".
