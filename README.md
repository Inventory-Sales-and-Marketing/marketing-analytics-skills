# Marketing Analytics Skills

Skills for campaign performance, customer segmentation and experiment analysis.

## Skills

| Skill | What it does |
|---|---|
| [`campaign-roi-calculator`](skills/campaign-roi-calculator/SKILL.md) | Calculates marketing campaign performance from spend, revenue and funnel counts: CTR, CPC, CPA, ROAS and ROI. |
| [`customer-rfm-segmentation`](skills/customer-rfm-segmentation/SKILL.md) | Segments customers by recency, frequency and monetary value (RFM) and assigns each a segment such as champions, at risk or lost. |
| [`ab-test-significance`](skills/ab-test-significance/SKILL.md) | Tests whether an A/B experiment result is statistically significant using a two-proportion z-test and reports conversion rates, relative lift, z-score and p-value. |

Each skill follows the [Agent Skills](https://agentskills.io) layout: a `SKILL.md` with frontmatter, optional `scripts/`, `assets/` and `references/`.

## Development

```bash
python3 scripts/validate_skills.py .
python3 -m unittest discover -s tests -v
```

Scripts use only the Python standard library (3.9+).

## License

MIT, see [LICENSE](LICENSE).
