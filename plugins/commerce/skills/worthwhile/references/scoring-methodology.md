# Scoring methodology

## Order of operations

1. **Eligibility filter.** Hard constraints (fits the space, required size, required OS or ecosystem, explicit budget ceiling, availability in market) remove candidates. They are not weights.
2. **Quality score** (independent of price). Weighted criteria below, excluding price.
3. **Value assessment.** Quality relative to the current indicative price. A sale changes value, never quality.
4. **Rank** by the user's stated priority: quality first by default; value first if they ask.

## Weights

Illustrative starting weights. Adapt per category and per user, state them, and normalize to 100%.

| Criterion | Start | Notes |
|---|---|---|
| Performance | 25% | Measured category performance (picture quality, suction, battery) |
| Features | 15% | Only features this user will use |
| Reliability | 15% | Survey data, failure patterns, owner reports |
| Professional evidence | 15% | Strength and agreement of independent testing |
| Owner experience | 10% | Day-to-day satisfaction, support, maintenance |
| Price/value | 15% | Used in the value assessment, not the quality score |
| Warranty/support | 5% | Length, who honours it, parts availability |

Quality score uses the non-price criteria renormalized (for the starting weights: each divided by 0.85).

Avoid double counting: if "professional evidence" is the source of the performance score, lower one of them. Reliability and owner experience overlap: say how you split them.

## Scores and uncertainty

- Use a 1–10 scale per criterion only when the evidence supports that precision. Otherwise use qualitative tiers (Excellent / Good / Adequate / Weak) and say why.
- **Missing evidence is unknown, not zero.** Show "unknown" and either exclude the criterion for that model (and renormalize) or show the range of outcomes.
- Give a confidence level per candidate (High: multiple independent measurements agree; Medium: one solid test or consistent owner data; Low: claims or thin anecdotes).
- Note sensitivity: "If you weight quietness above suction, B overtakes A."

## Worked example (robot vacuum, starting weights)

| Model | Perf (25) | Feat (15) | Rel (15) | Pro (15) | Owner (10) | Warranty (5) | Quality /10 | Price | Value |
|---|---|---|---|---|---|---|---|---|---|
| A | 9 | 8 | 7 | 9 | 7 | 6 | 8.1 | $1,299 | Good |
| B | 8 | 7 | 8 | 8 | 8 | 6 | 7.7 | $799 | Excellent |

Quality = Σ(score × weight) ÷ 85. A = (225+120+105+135+70+30)/85 = 8.06. B = (200+105+120+120+80+30)/85 = 7.71. Illustrative numbers only; never present invented scores as findings.
