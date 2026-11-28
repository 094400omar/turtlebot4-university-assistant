import subprocess
import sys
import unittest
from pathlib import Path

from examples.review_demo import probability, review

ROOT = Path(__file__).resolve().parents[1]


class PortfolioTests(unittest.TestCase):
    def test_reported_comparison(self):
        output = subprocess.check_output(
            [sys.executable, ROOT / "scripts" / "compare_runs.py"], text=True
        )
        self.assertIn("missed_vapes: 112 -> 87 (-25)", output)
        self.assertIn("recall: 0.887 -> 0.909 (+2.2 percentage points)", output)

    def test_low_score_cannot_create_warning(self):
        self.assertEqual(review(0.2, 0.7, "confirm")[1], 0)

    def test_at_threshold_pending_and_review_outcomes(self):
        self.assertEqual(review(0.7, 0.7), ("Pending guard review", 0))
        self.assertEqual(review(0.8, 0.7, "dismiss")[1], 0)
        self.assertEqual(review(0.8, 0.7, "confirm")[1], 1)

    def test_invalid_probability(self):
        for raw in ("nan", "-0.1", "1.01"):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                probability(raw)
