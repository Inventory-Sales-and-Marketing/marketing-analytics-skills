---
name: ab-test-significance
description: Tests whether an A/B experiment result is statistically significant using a two-proportion z-test and reports conversion rates, relative lift, z-score and p-value. Use when asked whether variant B really beat A, whether a test has run long enough to call, or how to read an experiment result.
license: MIT
compatibility: Python 3.9+ (standard library only) for the bundled scripts
metadata:
  domain: marketing
  version: "1.0.0"
---

# A/B Test Significance

## Inputs
Visitors and conversions for variant A (control) and variant B, and a significance level (default 0.05). Ask if the test was stopped early or peeked at: that invalidates the p-value.

## Steps
1. Run:
   ```bash
   python3 scripts/abtest.py --visitors-a 10000 --conversions-a 500 --visitors-b 10000 --conversions-b 600
   ```
2. Report both conversion rates, relative lift, z-score, two-sided p-value and the decision at the chosen level.
3. If not significant, say the test cannot tell the variants apart yet; do not say they are equal ([notes](references/interpretation.md)).

## Guardrails
Significance is not importance: also state the absolute difference. Never recommend shipping on a p-value alone when the sample is small.
