# Phase 3 — Deal hunting

Precondition: the user approved these exact models (or asked for deals on exact models). If not, go back to [user-alignment.md](user-alignment.md).

Goal: the cheapest verified offer and the best overall package for **each** approved model, with honest math.

## 1. Pin down the variant

For each approved model, list: exact model number, size, colour, region, retailer-specific SKUs (for example Costco or Best Buy variants), bundles and year. Different SKUs can differ in hardware, warranty or included parts. Say when a variant is materially different.

## 2. Search (attempt every lane, report what failed)

| Lane | What to check |
|---|---|
| Slickdeals | Threads **and comments**: stacking methods, exclusions, YMMV, expiry, regional or membership limits, user-reported success or failure. Frontpage and Hot Deals forum. |
| Reddit | r/buildapcsales, r/deals, category subs, brand subs. |
| Forums | Category enthusiast forums with deal threads. |
| Retailers | Manufacturer direct, national retailers, category specialists, regional or local stores. See [retailers.md](retailers.md). |
| Mechanisms | Coupons, stacking, cashback portals, card-linked offers, membership pricing, rebates, price matching and price adjustment, bundles, gift card promos, clearance, open-box, delivery, installation, haul-away. |
| History | Keepa, CamelCamelCamel or category trackers, to judge whether "sale" is real. |

**Control query:** a zero-result or "not carried" answer at a retailer counts only if a search on the same site for an item it certainly stocks succeeds. If the control query fails, report the retailer as blocked or unreachable, not "not carried".

New condition first. List refurbished, used and open-box separately and label who refurbished it and who warrants it. Do not mix unauthorized sellers into the main ranking; if you show them, flag the warranty and counterfeit risk.

## 3. Verify

Check the offer on the retailer's own page whenever possible. Record for each offer:

- Timestamp (with time zone), market or ZIP if price depends on it.
- Exact model and variant, seller and fulfilment party (for example "sold by third party, fulfilled by Amazon").
- Condition, stock status, delivery or pickup estimate.
- Warranty (who provides it, how long), return window and restocking fees.
- Requirements: membership, card, account, app-only, in-store only.
- Coupon mechanics and expiry. Mark a coupon **verified** only if you saw it applied or published by the retailer; otherwise **reported** (with source).
- Direct URL.

**Seller risk check** on the cheapest offer and the recommended offer: third-party marketplace sellers, counterfeit or grey-market signs, refurbished condition grades, return policy. If nothing turns up, write "none found", never "safe".

**Recall check:** search for a recall on the exact unit offered, especially refurbished, open-box and older revisions. Report the source and date, or "none found".

Never claim checkout verification unless you actually performed it (you normally will not). Account-specific prices (member pricing, targeted coupons, card offers) need the user to check their own account: tell them exactly what to check. Never ask for passwords or card numbers.

## 4. Cash due vs effective cost

```
cash_due      = item price
              − verified immediate discounts (instant coupon, sale price, at-register promo)
              + required shipping, delivery, installation, haul-away, fees
              + sales tax (when known; otherwise labelled estimate)

effective_cost = cash_due
               − eligible post-purchase benefits you can identify (cashback, rebate, card credit, gift card)
```

Rules:

- Show each contingent benefit as its own line with its conditions (portal tracking, rebate form, card enrollment, minimum spend, payout delay). They are **not** guaranteed and not cash equivalents.
- **No double counting.** Check that a cashback portal and a card offer can stack; many portals exclude purchases with coupon codes or gift cards. Do not subtract a discount that is already in the shown price.
- Gift cards and bundled items count as **zero** savings unless the user explicitly assigns them a value. Show the value the retailer claims separately.
- Tax: if you cannot confirm the rate or whether the retailer collects it, label every number "pre-tax" or "tax estimated at X%" and compare all offers on the same basis.
- Membership fees: show separately; include in cash due only if the user would need to buy the membership for this purchase.

Worked example:

| Line | Amount | Status |
|---|---|---|
| List price | $999.99 | verified 2026-12-07 10:14 CT |
| Instant coupon | −$100.00 | verified on product page |
| Delivery | $0.00 | verified |
| Tax 8.25% on $899.99 | $74.25 | estimate (buyer's local rate) |
| **Cash due** | **$974.24** | |
| Portal cashback 5% of $899.99 | −$45.00 | contingent: portal tracking, paid in ~90 days, excludes gift card payment |
| Mail-in rebate | −$50.00 | contingent: form by 2027-01-15 |
| **Effective cost if all benefits paid** | **$879.24** | |

## 5. Rank and present

Rank by: guaranteed cash due, then conditional net cost, seller reliability, warranty, returns, practical convenience (delivery date, installation, haul-away). Use [../assets/deal-comparison.md](../assets/deal-comparison.md).

**Final verification pass**, just before presenting: revisit each offer you will present. Quote the page: copy the exact text you read for price, stock and seller (short, max ~200 chars), with the time. Mark each OK, CHANGED, OUT OF STOCK or GONE. A product link that redirects to a search or home page means the offer is dropped. Prices from aggregators or comparison sites stay "reported" until you see them on the retailer's own page.

Present for each approved model:

1. Cheapest verified offer and best overall package; explain any premium for the better package.
2. Exact acquisition steps, verified coupon codes, links.
3. Historical context: is this a typical low, all-time low, or ordinary price? Distinguish current from expired deals.
4. **Buy now or wait:** one line, labelled as a recommendation, with its evidence (price history, any named upcoming sale and its date).
5. Caveats and expiry.
6. **Coverage report**: every retailer and lane attempted, with result (found, not carried, out of stock, blocked, requires login, not checked). Do not silently omit blocked retailers.

If you find a better or newer model during the search, flag it and offer to return to alignment. Do not substitute.

Then: the user decides. Do not buy. Offer monitoring ([price-monitoring.md](price-monitoring.md)) if the price is likely to drop or the user is waiting for an event.
