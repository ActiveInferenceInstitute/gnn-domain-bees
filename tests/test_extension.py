"""Check the crossed threshold-and-access study."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.extension import ACCESS, Policy, episode, recompute


class QuorumExtensionTests(unittest.TestCase):
    def test_reproduction(self):
        self.assertEqual(recompute(), (ROOT / "evidence/extension.json").read_bytes())

    def test_a_higher_quorum_can_change_winner(self):
        low = episode(256, Policy.LOCAL, 2, ACCESS["B far"])
        high = episode(256, Policy.LOCAL, 4, ACCESS["B far"])
        self.assertEqual((low["outcome"], high["outcome"]), ("worse", "better"))
        self.assertLess(low["tick"], high["tick"])
        self.assertLess(low["travel"], high["travel"])
