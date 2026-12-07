# Retailer and deal-source registry

Attempt every relevant retailer for each approved model, and report the result for each one (found, not carried, out of stock, blocked or unverifiable, not found via web search, login required, not checked). Do not assume every retailer sells every product or that the user holds every membership: ask, or list membership-only offers separately.

Many retailers block automated retrieval. "Blocked automated check" below came from a plain HTTP request during implementation; a browser tool may still work. If all tools are blocked, say so and give the user the direct search URL to check themselves.

## Retailers

| Type | Retailer | URL | Notes | Verified |
|---|---|---|---|---|
| National | Amazon | https://www.amazon.com/ | Check seller vs fulfilment; third-party sellers vary; Keepa/CamelCamelCamel history | 2026-12-07 reachable |
| National | Woot | https://www.woot.com/ | Amazon-owned; often refurbished or short warranty; read condition | 2026-12-07 reachable |
| National | Walmart | https://www.walmart.com/ | Marketplace sellers mixed with first-party | 2026-12-07 reachable |
| National | Target | https://www.target.com/ | Circle membership and card offers | 2026-12-07 reachable |
| National | Costco | https://www.costco.com/ | Membership required; extended returns and warranty on many electronics and appliances; Costco-specific SKUs | 2026-12-07 reachable |
| National | Sam's Club | https://www.samsclub.com/ | Membership required; club-specific SKUs | 2026-12-07 reachable |
| National | Best Buy | https://www.bestbuy.com/ | Open-box tiers; My Best Buy membership pricing; price match policy | 2026-12-07 blocked automated check (timeout) |
| National | B&H Photo | https://www.bhphotovideo.com/ | Cameras, AV, computers; authorized dealer status | 2026-12-07 blocked automated check (HTTP 403) |
| National | Adorama | https://www.adorama.com/ | Cameras, AV | 2026-12-07 blocked automated check (HTTP 403) |
| National | Newegg | https://www.newegg.com/ | Components; marketplace sellers mixed with first-party | 2026-12-07 blocked automated check (HTTP 403) |
| Specialist | Home Depot | https://www.homedepot.com/ | Appliances, tools; delivery, install and haul-away fees vary | 2026-12-07 blocked automated check (HTTP 403) |
| Specialist | Lowe's | https://www.lowes.com/ | Appliances, tools | 2026-12-07 reachable |
| Regional (example) | Nebraska Furniture Mart (NFM) | https://www.nfm.com/ | Example of a large regional chain (appliances, TVs, furniture) in a few US metros; find the equivalents for the user's market | 2026-12-07 blocked automated check (HTTP 403) |
| Manufacturer direct | Brand store | (per brand) | Direct promos, education or employee programs, refurbished outlets | n/a |

Discover other relevant local and regional stores from the user's market (for example appliance dealers, Micro Center for computers, regional furniture stores). Manufacturer-direct stores matter for appliances, mattresses, computers and phones.

## Deal, history and cashback sources

These are research sources, not paid integrations. Verify current coverage and terms each time.

| Type | Source | URL | Notes | Verified |
|---|---|---|---|---|
| Deals | Slickdeals | https://slickdeals.net/ | Read threads and comments: stacking, YMMV, expiry | 2026-12-07 reachable |
| Deals | Reddit deal communities | https://www.reddit.com/r/deals/ | Also r/buildapcsales and category subs | 2026-12-07 reachable |
| Price history | Keepa | https://keepa.com/ | Amazon price history | 2026-12-07 reachable |
| Price history | CamelCamelCamel | https://camelcamelcamel.com/ | Amazon price history and alerts | 2026-12-07 reachable |
| Cashback | Cashback Monitor | https://www.cashbackmonitor.com/ | Compares portal rates; verify on the portal itself | 2026-12-07 reachable |
| Cashback | Rakuten | https://www.rakuten.com/ | Portal; exclusions common for some categories | 2026-12-07 reachable |

Other cashback portals (TopCashback, BeFrugal, card-issuer portals) can beat Rakuten. Compare with Cashback Monitor, then confirm on the portal.

## Mechanisms checklist

- Price match and post-purchase price adjustment policies (they change; cite the policy page).
- Open-box and refurbished tiers (separate list; note warranty source).
- Membership pricing (Costco, Sam's Club, My Best Buy, Target Circle).
- Card-linked offers (Amex Offers, Chase Offers): user must check their own account.
- Manufacturer rebates and registration promos.
- Bundles and gift card promos (zero cash value unless the user values them).
- Delivery, installation and haul-away fees for large items.
- Holiday and seasonal sale events (Black Friday, Memorial Day and Labor Day appliance sales, Prime Day).
