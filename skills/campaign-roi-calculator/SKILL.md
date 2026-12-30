---
name: campaign-roi-calculator
description: >-
  Calculates marketing campaign performance from spend, revenue and funnel counts: CTR, CPC, CPA, ROAS and ROI. Use when asked whether a campaign paid off, how channels compare on cost per acquisition, or for a campaign performance summary.
license: MIT
compatibility: Python 3.9+ (standard library only) for the bundled scripts
metadata:
  domain: marketing
  version: "1.0.0"
---

# Campaign ROI Calculator

## Inputs
Spend, attributed revenue, impressions, clicks and conversions for one campaign and period. Ask which attribution model produced the revenue; do not assume one.

## Steps
1. Run:
   ```bash
   python3 scripts/roi.py --spend 5000 --revenue 18000 --impressions 500000 --clicks 10000 --conversions 250
   ```
2. Report CTR, CPC, CPA, ROAS and ROI with their formulas ([definitions](references/definitions.md)).
3. When comparing campaigns, rank by ROAS and by CPA and point out when the two rankings disagree.

## Guardrails
Revenue is not profit: say so when the user asks for ROI and no margin is given. Never extrapolate from fewer than a few hundred clicks.
