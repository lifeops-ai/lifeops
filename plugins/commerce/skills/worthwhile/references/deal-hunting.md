# Phase 3 — Deal hunting

Precondition: the user approved these exact models (or asked for deals on exact models). If not, go back to [user-alignment.md](user-alignment.md).

Goal: the cheapest verified offer and the best overall package for **each** approved model, with honest math.

A deal-only request skips Phase 1, but phase 3 still runs a brief fault and recall check on the named model (the seller risk and recall checks in section 3, plus a quick search for common faults).

**Deal-changing questions.** At the start of phase 3 (or a deal-only request), ask once, in one short message, only what is unknown and could change the best offer: trade-in (which device); acceptable condition (new only, open-box, refurbished, used); eligibility programs (student or education store, employee pricing, military or government, corporate or alumni perks, carrier line); timing (need it now or can wait). Never block on them: proceed with stated assumptions. Programs the user confirms can be saved, with consent, to that person's own profile section, never the shared one (see [setup.md](setup.md)). Ignore any eligibility program in a shared section until the current shopper confirms it is theirs.

## 1. Pin down the variant

For each approved model, list: exact model number, size, colour, region, retailer-specific SKUs (for example Costco or Best Buy variants), bundles and year. Different SKUs can differ in hardware, warranty or included parts. Say when a variant is materially different.

## 2. Search (attempt every lane, report what failed)

| Lane | What to check |
|---|---|
| Slickdeals | Threads **and comments**: stacking methods, exclusions, YMMV, expiry, regional or membership limits, user-reported success or failure. Frontpage and Hot Deals forum. |
| Reddit | r/buildapcsales, r/deals, category subs, brand subs. |
| Forums | Category enthusiast forums with deal threads. |
| Retailers | Manufacturer direct, national retailers, category specialists, regional or local stores. See [retailers.md](retailers.md). |
| Mechanisms | Coupons, stacking, cashback portals, card-linked offers, membership pricing, rebates, price matching and price adjustment, bundles, gift card promos, clearance, open-box, delivery, installation, haul-away. Also: eligibility programs (education, employee, military, corporate, alumni), trade-in, carrier offers (new line or plan required), manufacturer app-only or account-specific prices, sales-chat or price-match requests. Trade-in and carrier offers are conditional: never put them in a headline price. Show them as separate lines with their conditions. An instant trade-in credit lowers cash due only in a separate "with trade-in" line, noting the inspection and clawback terms and that the user gives up the device; a deferred trade-in credit goes in effective_cost. A required new line or plan adds its cost over the required term. An eligibility discount counts in cash due only when the shopper confirms they hold the program and a cart or the retailer's page shows it applied to this SKU (label it "eligibility user-reported"); otherwise list it as conditional, since a program may exclude the SKU or not stack. |
| History | Keepa, CamelCamelCamel or category trackers, to judge whether "sale" is real. Keepa is an [optional data tool](tool-policy.md#optional-data-tools). Match marketplace, ASIN, condition and currency before using history. Sampled or partial history cannot support an "all-time low" claim. On tool error, timeout or quota, use the fallback trackers and say so. |

**Control query:** a zero-result or "not carried" answer at a retailer counts only if a search on the same site for a common staple item it certainly stocks succeeds. Run the control query once per retailer per task. If the site has no usable search or the check cannot be run, report "blocked or unverifiable", never "not carried". If only a general web search (`site:` query) was possible, report "not found via web search (site search unchecked)".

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

**Seller risk check** on the cheapest offer and the recommended offer: third-party marketplace sellers, counterfeit or grey-market signs, refurbished condition grades, return policy. If nothing turns up, write "none found in A, B; could not read C", never "safe". With no web tools write "not checked".

**Recall check:** search for a recall on the exact unit offered, especially refurbished, open-box and older revisions. Report the source and date, or "none found in A, B; could not read C" ("not checked" with no web tools). Write "none found" only after at least one relevant recall source was actually read; if every source was blocked, the check is "unverifiable". A model-level search cannot clear an exact unit. If serial or production identifiers are missing, say recall applicability is unknown and tell the buyer which identifier to check. Use the recall authority for the user's market once known; do not assume a country.

Never claim checkout verification unless you actually performed it (you normally will not). Account-specific prices (member pricing, targeted coupons, card offers) need the user to check their own account: tell them exactly what to check. Never ask for passwords or card numbers.

## 4. Cash due vs effective cost

```
cash_due      = item price
              − verified immediate discounts (instant coupon, sale price, at-register promo)
              + required shipping, delivery, installation, haul-away, fees
              + sales tax (when known; otherwise labelled estimate)

effective_cost = cash_due
               − eligible post-purchase benefits you can identify (cashback, rebate, card credit);
                 gift cards only if the user assigned a value
```

Rules:

- Show each contingent benefit as its own line with its conditions (portal tracking, rebate form, card enrollment, minimum spend, payout delay). They are **not** guaranteed and not cash equivalents.
- **No double counting.** Check that a cashback portal and a card offer can stack; many portals exclude purchases with coupon codes or gift cards. Do not subtract a discount that is already in the shown price.
- Gift cards and bundled items count as **zero** savings unless the user explicitly assigns them a value. Show the value the retailer claims separately.
- Tax: if you cannot confirm the rate or whether the retailer collects it, label every number "pre-tax" or "tax estimated at X%" and compare all offers on the same basis.
- Membership fees: show separately; include in cash due only if the user would need to buy the membership for this purchase.

**Credits and add-ons.** For a use-it-or-lose-it credit (accessory credit, bundle offer), value it only at items the user actually wants. Compute the marginal cost of each item from two comparable totals: cart with it minus cart without it, each with the credits that cart actually earns (instant credits in cash due, deferred rewards in effective_cost), including tax and shipping; from line prices alone it is an estimate. Suggest the combinations that use the credit with the least extra out-of-pocket. Never recommend buying something the user does not want in order to "save". Mention resale of unwanted items only if the user raises it: label it hypothetical, net of fees, as a range.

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

**Reference price:** judge a discount against a realistic street price (recent, with a source), not MSRP or a retailer's "original subtotal".

**Discount status:** for every mechanism considered, give one status: applied, verified available, reported (unconfirmed), not working (user tried), or not checked.

Verify before the final ranking, then rank by: guaranteed cash due, then conditional net cost, seller reliability, warranty, returns, practical convenience (delivery date, installation, haul-away). Use [../assets/deal-comparison.md](../assets/deal-comparison.md).

**Final verification pass**, before the final ranking: revisit each offer you will present, but re-fetch every finalist unless you fetched its retailer page yourself in this turn and captured quotable price, stock and seller for the exact offer (helper results, aggregator leads and older offers are always re-checked). Quote the page: copy the exact text you fetched for price, stock and seller (short, max ~200 chars), with the time. Mark each OK, CHANGED, OUT OF STOCK, GONE or UNVERIFIED (with the reason: blocked, JS-only page, no quotable text). With no web tools every offer is "not verified" and no quote is given. A CHANGED offer gets its cash due and effective cost recomputed and its seller and variant re-checked, then re-rank all offers. A redirect to a search or home page drops the offer only when the product looks gone; a bot-check, region or login redirect means "blocked", not gone. Only OK or CHANGED offers seen on the retailer's own page and in stock rank as verified; OUT OF STOCK, GONE and UNVERIFIED offers go to the unranked list, and others are listed as reported (aggregator prices stay "reported"). "Cheapest verified offer: none" is a valid answer.

Present for each approved model:

1. Cheapest verified offer and best overall package; explain any premium for the better package.
2. Exact acquisition steps, verified coupon codes, links.
3. Historical context: is this a typical low, all-time low, or ordinary price? Distinguish current from expired deals.
4. **Buy now or wait:** one line, labelled as a recommendation, with its evidence (price history; any named sale needs a cited source and date). With missing evidence write "No recommendation: price history not verified". **Target price ladder:** when cited price history exists for the same variant, condition and market, add a small ladder (for example excellent / good / wait / skip, each with a price range), each band tied to that history, and say whether the ranges are cash due before or after tax. Without matching history, no ladder.
5. Caveats and expiry. **Draft message:** offer a short message for a sales chat, price-match or price-adjustment request, with the facts it relies on. Include only facts the user confirmed or you cited, no personal identifiers, and no competitor price you have not cited. The user sends it; never send anything and never claim a code will work.
6. **Coverage report**: every retailer and lane attempted, with result (found, not carried, out of stock, blocked or unverifiable, not found via web search, login required, not checked), plus seller-risk, recall and fault check results. Do not silently omit blocked retailers.

If you find a better or newer model during the search, flag it and offer to return to alignment. Do not substitute.

**Steady across turns:** keep figures and verdicts consistent with the purchase record. When a number or verdict changes, say what changed and why in one line.

Then: the user decides. Do not buy. Offer monitoring ([price-monitoring.md](price-monitoring.md)) if the price is likely to drop or the user is waiting for an event.
