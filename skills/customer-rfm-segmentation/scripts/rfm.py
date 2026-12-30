#!/usr/bin/env python3
"""RFM scoring and segmentation. Input CSV: customer,last_order_date,orders,total_spend."""
import argparse, csv, json
from datetime import date


def _score(value, cuts, descending=False):
    """cuts are ascending thresholds for scores 5..2; below all of them scores 1."""
    for score, limit in zip((5, 4, 3, 2), cuts):
        if (value <= limit) if descending else (value >= limit):
            return score
    return 1


def segment(r, f):
    if r >= 4 and f >= 4:
        return "champions"
    if r >= 4 and f <= 2:
        return "new_or_promising"
    if r <= 2 and f >= 3:
        return "at_risk"
    if r == 1 and f <= 2:
        return "lost"
    return "needs_attention"


def score_customers(rows, as_of):
    out = []
    for c in rows:
        days = (as_of - date.fromisoformat(c["last_order_date"])).days
        r = _score(days, (30, 60, 90, 180), descending=True)
        f = _score(int(c["orders"]), (10, 6, 3, 2))
        m = _score(float(c["total_spend"]), (5000, 2000, 1000, 300))
        out.append({"customer": c["customer"], "days_since_order": days, "r": r, "f": f, "m": m, "segment": segment(r, f)})
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file")
    p.add_argument("--as-of", default=date.today().isoformat())
    a = p.parse_args(argv)
    with open(a.csv_file, newline="") as f:
        print(json.dumps(score_customers(list(csv.DictReader(f)), date.fromisoformat(a.as_of)), indent=2))


if __name__ == "__main__":
    main()
