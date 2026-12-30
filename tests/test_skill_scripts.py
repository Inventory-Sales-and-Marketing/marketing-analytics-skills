import pathlib, sys, unittest, csv
from datetime import date
ROOT = pathlib.Path(__file__).resolve().parents[1]
for s in ("scripts", "skills/campaign-roi-calculator/scripts", "skills/customer-rfm-segmentation/scripts", "skills/ab-test-significance/scripts"):
    sys.path.insert(0, str(ROOT / s))
import roi, rfm, abtest, validate_skills


class SkillLayout(unittest.TestCase):
    def test_validator_clean(self):
        n, errs = validate_skills.check(ROOT)
        self.assertEqual(errs, [])
        self.assertEqual(n, 3)


class Roi(unittest.TestCase):
    def test_metrics(self):
        m = roi.metrics(5000, 18000, 500000, 10000, 250)
        self.assertEqual(m, {"ctr_pct": 2.0, "cpc": 0.5, "cpa": 20.0, "roas": 3.6, "roi_pct": 260.0})

    def test_zero_spend_rejected(self):
        with self.assertRaises(ValueError):
            roi.metrics(0, 1, 1, 1, 1)


class Rfm(unittest.TestCase):
    def test_segments(self):
        with open(ROOT / "skills/customer-rfm-segmentation/assets/sample-customers.csv", newline="") as f:
            out = {r["customer"]: r for r in rfm.score_customers(list(csv.DictReader(f)), date(2026, 12, 30))}
        self.assertEqual(out["C001"]["segment"], "champions")
        self.assertEqual(out["C003"]["segment"], "at_risk")
        self.assertEqual(out["C004"]["segment"], "lost")
        self.assertEqual(out["C005"]["segment"], "new_or_promising")


class AbTest(unittest.TestCase):
    def test_significant_lift(self):
        r = abtest.test(10000, 500, 10000, 600)
        self.assertEqual((r["rate_a_pct"], r["rate_b_pct"], r["lift_pct"]), (5.0, 6.0, 20.0))
        self.assertTrue(r["significant"])

    def test_identical_not_significant(self):
        r = abtest.test(1000, 50, 1000, 50)
        self.assertEqual(r["z"], 0.0)
        self.assertFalse(r["significant"])

    def test_invalid_counts(self):
        with self.assertRaises(ValueError):
            abtest.test(10, 11, 10, 1)


if __name__ == "__main__":
    unittest.main()
