---
name: customer-rfm-segmentation
description: Segments customers by recency, frequency and monetary value (RFM) and assigns each a segment such as champions, at risk or lost. Use when asked who the best customers are, which customers are about to churn, or how to target a win-back or loyalty campaign.
license: MIT
compatibility: Python 3.9+ (standard library only) for the bundled scripts
metadata:
  domain: marketing
  version: "1.0.0"
---

# Customer RFM Segmentation

## Inputs
CSV with `customer,last_order_date,orders,total_spend` and the as-of date. Scores are 1 (worst) to 5 (best) using the thresholds in [references/scoring.md](references/scoring.md).

## Steps
1. Run:
   ```bash
   python3 scripts/rfm.py assets/sample-customers.csv --as-of 2026-12-30
   ```
2. Report the count and spend of each segment and name the customers in `at_risk` and `champions`.
3. Suggest an action per segment: reward champions, win back at-risk customers, nurture new ones.

## Guardrails
Thresholds suit a mid-size B2C shop; ask the user to confirm or change them before acting on the result. Customer lists may contain personal data: do not repeat it outside the answer.
