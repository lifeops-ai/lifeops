# Phase 4 — Optional monitoring

Offer monitoring only when it is useful: the user is not buying now, a known sale event is near, the price is above its usual low, or stock is the problem.

## Collect

Model and exact variant, target price (cash due or effective cost? say which), acceptable condition and sellers, market or ZIP, cadence, stop condition (date, purchase, or target hit), and how to notify.

Every monitoring answer covers these, even when nothing can run: target basis (cash due or effective cost), condition, sellers and stop condition. For a manual plan, ask or state the assumption for each on one line that starts "Assumptions:". Before creating real automation, confirm them with the user. Never leave them out.

## Choose an honest mechanism

1. **Real automation available and authorized** (for example a scheduled task, routine or cron capability in this harness, and the user approves it): create it, show its ID or schedule, and say how to cancel it.
2. **No automation**: give a manual plan instead. For example:
   - Keepa or CamelCamelCamel price alerts (Amazon).
   - Slickdeals Deal Alerts with keywords for the model number.
   - Retailer wish-list or price-drop alerts.
   - A calendar reminder to re-run "check prices for <model>" on a date.

**Never say monitoring is running unless you created it and can point to it.** "I'll keep an eye on it" is forbidden without real automation.

## When a check runs

Report: qualifying offer, timestamp, eligibility conditions, verified link, cash due and effective cost (same rules as [deal-hunting.md](deal-hunting.md)). Stop or expire monitoring after purchase, deadline, or user request. Record the monitoring state in the purchase record.
