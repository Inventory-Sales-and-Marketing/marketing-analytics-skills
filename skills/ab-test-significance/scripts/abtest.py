#!/usr/bin/env python3
"""Two-proportion z-test for A/B experiments."""
import argparse, json, math
from statistics import NormalDist


def test(visitors_a, conv_a, visitors_b, conv_b, alpha=0.05):
    if min(visitors_a, visitors_b) <= 0 or conv_a > visitors_a or conv_b > visitors_b:
        raise ValueError("invalid counts")
    pa, pb = conv_a / visitors_a, conv_b / visitors_b
    pooled = (conv_a + conv_b) / (visitors_a + visitors_b)
    se = math.sqrt(pooled * (1 - pooled) * (1 / visitors_a + 1 / visitors_b))
    z = (pb - pa) / se if se else 0.0
    p_value = 2 * (1 - NormalDist().cdf(abs(z)))
    return {"rate_a_pct": round(pa * 100, 2), "rate_b_pct": round(pb * 100, 2),
            "lift_pct": round((pb - pa) / pa * 100, 1) if pa else None,
            "z": round(z, 3), "p_value": round(p_value, 5), "significant": p_value < alpha}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    for n in ("visitors-a", "conversions-a", "visitors-b", "conversions-b"):
        p.add_argument("--" + n, type=int, required=True)
    p.add_argument("--alpha", type=float, default=0.05)
    a = p.parse_args(argv)
    print(json.dumps(test(a.visitors_a, a.conversions_a, a.visitors_b, a.conversions_b, a.alpha), indent=2))


if __name__ == "__main__":
    main()
