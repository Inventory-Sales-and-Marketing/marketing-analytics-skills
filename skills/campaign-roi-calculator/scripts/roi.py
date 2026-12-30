#!/usr/bin/env python3
"""Campaign performance metrics."""
import argparse, json


def metrics(spend, revenue, impressions, clicks, conversions):
    if spend <= 0:
        raise ValueError("spend must be > 0")
    return {
        "ctr_pct": round(clicks / impressions * 100, 2) if impressions else None,
        "cpc": round(spend / clicks, 2) if clicks else None,
        "cpa": round(spend / conversions, 2) if conversions else None,
        "roas": round(revenue / spend, 2),
        "roi_pct": round((revenue - spend) / spend * 100, 1),
    }


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--spend", type=float, required=True)
    p.add_argument("--revenue", type=float, required=True)
    p.add_argument("--impressions", type=int, required=True)
    p.add_argument("--clicks", type=int, required=True)
    p.add_argument("--conversions", type=int, required=True)
    a = p.parse_args(argv)
    print(json.dumps(metrics(a.spend, a.revenue, a.impressions, a.clicks, a.conversions), indent=2))


if __name__ == "__main__":
    main()
