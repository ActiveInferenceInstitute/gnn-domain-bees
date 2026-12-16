import json
import unittest

from scripts.robustness import ROOT, classify, measure, paired_counts


class PairedQuorumTests(unittest.TestCase):
    def test_every_pair_contributes_to_the_report(self):
        result = measure()
        self.assertEqual(result, json.loads((ROOT / "evidence" / "robustness.json").read_bytes()))
        self.assertEqual(result["panel"]["values"], [50, 44, 60, 58])
        for policy, expected in (("Count", (4, 10, 3)), ("Local", (0, 2, 0))):
            before = result["conditions"][policy + " 0.00"]["outcomes_by_seed"]
            after = result["conditions"][policy + " 0.60"]["outcomes_by_seed"]
            pairs = list(zip(before, after, strict=True))
            self.assertEqual(len(pairs), 64)
            gains = sum(first != "better" and second == "better" for first, second in pairs)
            losses = sum(first == "better" and second != "better" for first, second in pairs)
            simultaneous = sum(second == "simultaneous" for _, second in pairs)
            self.assertEqual((gains, losses, simultaneous), expected)
            observed = result["paired_contrasts"][policy.lower()]
            self.assertEqual(observed["change_in_better"], gains - losses)
            self.assertEqual(sum(sum(row.values()) for row in observed["transitions"].values()), 64)

    def test_adverse_and_nondeterminative_outcomes_stay_distinct(self):
        self.assertEqual(classify({"status": "decided", "winner": "A"}, "B", "A"), "worse")
        self.assertEqual(classify({"status": "deadline", "winner": None}, "B", "A"), "deadline")
        self.assertEqual(classify({"status": "simultaneous", "winner": None}, "B", "A"), "simultaneous")
        with self.assertRaises(ValueError):
            classify({"status": "simultaneous", "winner": "B"}, "B", "A")
        with self.assertRaises(ValueError):
            paired_counts(["better"], [])
