"""Check the information available to the synthetic allocation rules at each tick."""

import hashlib
import json
import unittest
from pathlib import Path
from types import SimpleNamespace

from examples.trace import trace
from gnn_execute import study
from studies.second import validation
from studies.second.intervals import decisions

ROOT = Path(__file__).resolve().parents[1]


def inputs_digest(rows):
    payload = json.dumps({"sentinel_returns": rows}, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256((payload + "\n").encode()).hexdigest()


class SecondIntervals(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        plan, cls.operator = study.admit(ROOT, "second")
        cls.parameters = plan["parameters"] | plan["settings"]["stress"]
        cls.arms = ("cumulative_returns", "discounted_returns")

    def test_future_return_changes_neither_earlier_share_nor_digest(self):
        prefix = [[None, None], [0, None], [None, 0]]
        p = self.parameters | {"ticks": 5}

        def run(pair):
            return list(decisions([*prefix, pair, [None, None]], p, self.operator))

        left, right = run([1, None]), run([0, None])
        self.assertEqual(left[:3], right[:3])
        self.assertNotEqual(left[3]["inputs"], right[3]["inputs"])
        for arm in self.arms:
            self.assertEqual(left[0]["forager_share"][arm], 0.5)
            self.assertEqual(left[3]["forager_share"][arm], 1 - p["exploration"])
            self.assertEqual(right[3]["forager_share"][arm], p["exploration"])

    def test_exact_policy_arguments_and_release_order(self):
        reports = [[None, None], [1, None], [0, 1], [None, 0]]
        p = self.parameters | {"ticks": len(reports)}
        seen = []

        def inspect(obs, settings, arm):
            seen.append((obs, arm))
            self.assertEqual(settings, {k: p[k] for k in ("retention", "exploration")})
            return self.operator.decide(obs, settings, arm)

        def arrivals():
            for tick, pair in enumerate(reports):
                self.assertEqual(len(seen), 2 * tick)
                yield pair

        audited = SimpleNamespace(SPEC=self.operator.SPEC, decide=inspect)
        rows = list(decisions(arrivals(), p, audited))
        self.assertEqual(len(seen), 2 * len(reports))
        for tick, row in enumerate(rows):
            prefix = reports[: tick + 1]
            self.assertEqual(row["tick"], tick)
            self.assertEqual(row["sentinel_returns"], tuple(reports[tick]))
            self.assertEqual(row["inputs"], inputs_digest(prefix))
            for i, arm in enumerate(self.arms):
                obs, name = seen[2 * tick + i]
                self.assertEqual(name, arm)
                self.assertEqual(obs, {"sentinel_returns": tuple(map(tuple, prefix))})
        reports[1][0] = 0
        self.assertEqual(seen[2][0]["sentinel_returns"][1], (1, None))

    def test_generators_delay_returns_exactly_one_tick(self):
        p = self.parameters | dict(
            ticks=6, high=1, low=0, sampling=1, turnover=2, turnover_jitter=0
        )
        for generate in (self.operator.generate, validation.generate):
            with self.subTest(generator=generate.__module__):
                world = generate(10001, p)
                rows = list(decisions(world["sentinel_returns"], p, self.operator))
                expected = [(None, None), *map(tuple, world["patch_reward"][:-1])]
                self.assertEqual([row["sentinel_returns"] for row in rows], expected)
                self.assertNotEqual(expected[2], expected[3])
                self.assertEqual(rows[0]["forager_share"], dict.fromkeys(self.arms, 0.5))

    def test_trace_reconstructs_the_historical_row_from_interval_shares(self):
        ledger = json.loads((ROOT / "evidence/second.json").read_bytes())
        expected = ledger["phases"]["stress"]["rows"][0]
        row = trace("second")
        intervals = row.pop("intervals")
        self.assertEqual(row, expected)
        self.assertEqual(len(intervals), self.parameters["ticks"])
        released = []
        for item in intervals:
            released.append(item["sentinel_returns"])
            self.assertEqual(item["inputs"], inputs_digest(released))
        for arm in self.arms:
            action = {"forager_share": [item["forager_share"][arm] for item in intervals]}
            self.assertEqual(study.sha(study.encode(action)), expected["arms"][arm]["action"])

    def test_registered_stress_actions_with_the_independent_generator(self):
        ledger = json.loads((ROOT / "evidence/public-second.json").read_bytes())
        expected = ledger["phases"]["stress"]["rows"][0]
        world = validation.generate(expected["seed"], self.parameters)
        rows = list(decisions(world["sentinel_returns"], self.parameters, self.operator))
        self.assertEqual(rows[-1]["inputs"], expected["inputs"])
        for i, arm in enumerate(self.arms):
            action = {"forager_share": [r["forager_share"][arm] for r in rows]}
            self.assertEqual(study.sha(study.encode(action)), expected["actions"][i])
            result = validation.score(world, action, self.parameters)
            self.assertEqual(result["score"], expected["scores"][i])
            self.assertEqual(result["recovery"], expected["recoveries"][i])

    def test_rejects_premature_start_and_wrong_horizon(self):
        p = self.parameters | {"ticks": 2}
        for reports in (
            [[1, 0], [0, 1]],
            [[None, None], [1]],
            [[None, None]],
            [[None, None], [0, 1], [1, 0]],
        ):
            with self.subTest(reports=reports), self.assertRaises(ValueError):
                list(decisions(reports, p, self.operator))
