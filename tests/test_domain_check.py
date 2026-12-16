from math import comb
from unittest import TestCase

from scripts.domain_check import ROOT, build, decide, recompute


class ArrivalSerializationTest(TestCase):
    def test_exhaustive_counts_match_binomial(self):
        rows = build()["measures"]["thresholds"]
        for threshold in (3, 4, 5):
            simultaneous = sum(comb(8, n) for n in range(threshold, 9 - threshold))
            self.assertEqual(rows[str(threshold)]["simultaneous_to_unique"], simultaneous)
        self.assertEqual(rows["4"]["winner_switches_under_reversal"], 40)

    def test_reversal_can_change_only_serial_winner(self):
        tapes = ((0,) * 4 + (1,) * 4, (1,) * 4 + (0,) * 4)
        self.assertEqual([decide(tape, 4, batched=True) for tape in tapes], [("A", "B")] * 2)
        self.assertEqual([decide(tape, 4, batched=False) for tape in tapes], [("A",), ("B",)])

    def test_reversal_keeps_each_scout_at_its_original_site(self):
        from unittest.mock import patch
        records = []
        from scripts.domain_check import Quorum
        original = Quorum.apply_batch

        def trace(quorum, exits, arrivals):
            records.append(list(arrivals))
            return original(quorum, exits, arrivals)

        order = (0, 1, 1, 0, 0, 1, 1, 1)
        with patch.object(Quorum, "apply_batch", trace):
            for reverse in (False, True):
                decide(order, 4, batched=True, reverse=reverse)
        self.assertEqual(records, [list(enumerate(order)), list(enumerate(order))[::-1]])

    def test_record_reproduces(self):
        self.assertEqual(recompute(), (ROOT / "evidence/domain-check.json").read_bytes())
