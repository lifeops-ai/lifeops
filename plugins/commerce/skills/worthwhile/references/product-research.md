# Phase 1 — Product research

Goal: a ranked, evidence-backed candidate list for this person's needs. Do not start deal hunting in this phase.

## 1. Frame the purchase

Identify: category, use case, known requirements, hard constraints (size, fit, compatibility, OS, fuel, power), market (country, region or ZIP if relevant to availability), and timing.

- Ask only questions whose answers would materially change the research (for example: "Will it run on carpet, hardwood or both?" for a robot vacuum; viewing distance and room light for a TV). Otherwise proceed and state your assumptions.
- **Do not assume a budget ceiling.** Cover the full sensible range, including premium options when their benefits are real.
- Scale the depth: low-cost or low-risk items get a short pass; expensive, long-lived or safety-relevant items get the full process.

## 2. Find independent authorities

Start from [trusted-sources.md](trusted-sources.md), then look for better specialists for the subcategory. For each source you use, check:

- Independence (does it sell the product? sponsored? affiliate-funded with an editorial firewall?).
- Method (lab measurements, controlled tests, long-term use, or opinion).
- Date and model coverage (exact model, generation and regional variant).

Read the original review, test methodology and data pages where accessible. Prefer measurements over impressions.

## 3. Reddit and enthusiast forums (mandatory attempt)

Search Reddit for the category and for each serious candidate: recommendations, comparisons, reliability, defects, long-term ownership, support experiences, maintenance cost. Include relevant enthusiast forums (for example AVS Forum for TVs, r/RobotVacuums, Garage Journal for tools).

- Treat owner reports as anecdotes: note dates, sample size, possible selection bias, and incentives (referral links, brand reps).
- Patterns across many independent owners matter more than one loud thread.
- If Reddit is blocked or search returns nothing useful, say so in the coverage report. Do not skip it silently.

## 4. Broad web sweep (mandatory attempt)

Look for: competitors the authorities omitted, new generations, discontinued models, announced replacements, recalls (for US: CPSC, NHTSA for vehicles), service bulletins and recurring failure modes.

- Verify specs against the manufacturer's spec sheet or manual. Label each spec as **measured** (independent test), **claimed** (manufacturer) or **reported** (owner).
- Model numbers vary by retailer, size and region. Record the exact variant each piece of evidence covers.

## 5. Candidate breadth and stop rule

Build candidates from four pools: the same brand one tier up and down; a cheaper alternative to the premium pick; refurbished or used where sensible; and models near the lead candidates' prices. Price bands only broaden discovery around the lead candidates. They never filter. Only the user's own budget filters.

A round is one search pass across the pools. Count variants of one model (size, color, retailer SKU) as one candidate. Research is done when two consecutive rounds add no new valid candidate. Cap the rounds by purchase size: about 1 for cheap items, at most 3 for major purchases. If you hit the cap, write "stopped at the round limit, not exhausted" in the coverage report.

## 6. Retrieval

Use native search and fetch first; then browser or Firecrawl if configured and if ordinary retrieval fails. See [tool-policy.md](tool-policy.md). Respect paywalls and logins. If you could not read a source, list it as inaccessible. Do not summarize a page you did not read.

## 7. Reconcile

Compare professional findings, owner experience and competing models. When sources disagree, say who says what, explain likely causes (test conditions, firmware version, sample variation, variant differences) and how it affects the ranking. List evidence gaps.

## 8. Provisional ranking

Rank once with [scoring-methodology.md](scoring-methodology.md). Hard constraints filter first. State the weights. This order is provisional.

## 9. Counter-evidence pass

Before presenting the shortlist, look on purpose for what could rule each model out: common faults, failure reports, bad reviews and recalls. Also look for a better alternative to the provisional top pick. Scale it: brief for cheap items, full for expensive ones. Report what you found with links. If nothing turns up, write "none found in A, B" and name where you looked. If you could not read a source, say so: "none found in A, B; could not read C". With no web tools, write "not checked", never "none found". Never write "safe".

## 10. Final ranking

Adjust the provisional order once for the counter-evidence. Do not loop. Score quality separately from value. The top recommendation needs two independent sources on the same variant. Independent means different testers with no shared data; the same lab read via a tool and via its website is one source. With only one independent source on the same variant, label the pick "provisional, single source"; with none, label it "no independent evidence". Say so in the coverage report. Store listings are never a source for specs. Explain why each candidate earns its position, and its main limitation.

## 11. Present

1. One-paragraph answer: best overall, best value, and when you would choose something else.
2. Comparison table ([../assets/product-comparison.md](../assets/product-comparison.md)).
3. Source-by-source findings with links and dates.
4. Risks and counter-evidence for each shortlisted model.
5. Trade-offs in practical terms.
6. Coverage report: sources read, sources inaccessible, assumptions.
7. Only the questions that would change the ranking.
8. Next step: "Tell me which models to shortlist, or ask follow-ups."

Create or update the purchase record ([../assets/purchase-record.md](../assets/purchase-record.md)) with phase = research.
