"""Verify paired transport sensitivity with independent outcome accounting."""
import json
import unittest
from collections import Counter
from functools import lru_cache

from scripts.model_study import ROOT, recompute, travel_cell


@lru_cache
def data():
    return json.loads(recompute())


class TravelTests(unittest.TestCase):
    def test_full_pairing_and_nonoverlap(self):
        rows = data()["cells"]
        self.assertEqual(len(rows), 8)
        self.assertEqual({(r["start"], *r["travel"]) for r in rows},
                         {(s, a, b) for s in (0, 64) for a in (2, 4) for b in (2, 4)})
        for row in rows:
            self.assertEqual(row["seeds"], list(range(row["start"], row["start"] + 64)))
            for label in ("count", "local"):
                policy = row[label]
                self.assertEqual(len(policy["outcomes"]), 64)
                self.assertEqual(len(policy["travel_ticks"]), 64)
                self.assertEqual(Counter(policy["outcomes"]), Counter(policy["counts"]))

    def test_reference_sensitivity_is_nested(self):
        frozen = json.loads((ROOT / "evidence/robustness.json").read_bytes())
        base = next(r for r in data()["cells"] if r["start"] == 0 and r["travel"] == [2, 2])
        for label in ("count", "local"):
            self.assertEqual(base[label]["outcomes"],
                             frozen["conditions"][label.title() + " 0.60"]["outcomes_by_seed"])

    def test_pairs_and_effort(self):
        for r in data()["cells"]:
            gains = set(i for i, x in enumerate(r["local"]["outcomes"]) if x == "better")
            losses = set(i for i, x in enumerate(r["count"]["outcomes"]) if x == "better")
            self.assertEqual(len(gains - losses), r["local_only"])
            self.assertEqual(len(losses - gains), r["count_only"])
            self.assertEqual(len(gains) - len(losses), r["win_difference"])
            self.assertEqual(sum(r["local"]["travel_ticks"]) - sum(r["count"]["travel_ticks"]),
                             r["travel_difference"])

    def test_invalid_access_time(self):
        with self.assertRaises(ValueError):
            travel_cell(0, 0, 2)
