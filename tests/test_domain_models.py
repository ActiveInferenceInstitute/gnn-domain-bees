import unittest

from studies.primary import operators as quorum
from studies.second import operators as forage


class QuorumTest(unittest.TestCase):
    def test_origin_deduplication_and_concurrent_quorum(self):
        p = dict(quorum.SPEC["parameters"], dwell=1, deadline=4)
        case = dict(routes=[2, 3], quorum=2, recruitment_packets=[
            [{"origin": 0, "value": 0.2}] * 4 + [{"origin": 1, "value": 1.0}],
            [{"origin": 0, "value": 0.5}],
        ])
        world = dict(conditions=[case], hesitation=[0, 0], site_quality=[0.7, 0.5])
        view = quorum.observe(world, p)
        self.assertEqual(set(view), {"conditions"})
        old = quorum.decide(view, p, "packet_mean")
        new = quorum.decide(view, p, "origin_mean")
        self.assertEqual(old["dispatch_site"], [1])
        self.assertEqual(new["dispatch_site"], [0])
        self.assertEqual(quorum.score(world, old, p), {"score": 0, "recovery": 1})
        self.assertEqual(quorum.score(world, new, p), {"score": 1, "recovery": 0})
        self.assertEqual(quorum.score(dict(world, hesitation=[0, 1]), new, p),
                         {"score": 0, "recovery": 0.5})
        self.assertEqual(quorum.score(dict(world, conditions=[dict(case, routes=[5, 3])]), new, p),
                         {"score": 0, "recovery": 1})

    def test_copies_access_and_quorum_are_crossed(self):
        p = quorum.SPEC["parameters"]
        world = quorum.generate(799, p)
        cases = world["conditions"]
        self.assertEqual(len(cases), 8)
        self.assertEqual(cases[0]["recruitment_packets"], cases[3]["recruitment_packets"])
        self.assertNotEqual(cases[0]["routes"], cases[2]["routes"])
        self.assertNotEqual(cases[0]["quorum"], cases[1]["quorum"])
        self.assertEqual(cases[0]["routes"], cases[4]["routes"])
        self.assertNotEqual(cases[0]["recruitment_packets"], cases[4]["recruitment_packets"])
        obs = {"conditions": cases[:4]}
        self.assertEqual(quorum.decide(obs, p, "packet_mean"), quorum.decide(obs, p, "origin_mean"))


class ForagingTest(unittest.TestCase):
    def test_recent_return_reverses_allocation(self):
        p = dict(forage.SPEC["parameters"], retention=0, exploration=0.25, foragers=4)
        world = dict(turnover=3, patch_reward=[[1, 0]] * 3 + [[0, 1]],
                     sentinel_returns=[[None, None], [1, 0], [1, 0], [0, 1]])
        obs = forage.observe(world, p)
        self.assertEqual(set(obs), {"sentinel_returns"})
        old = forage.decide(obs, p, "cumulative_returns")
        new = forage.decide(obs, p, "discounted_returns")
        self.assertEqual(old["forager_share"], [0.5, 0.75, 0.75, 0.75])
        self.assertEqual(new["forager_share"], [0.5, 0.75, 0.75, 0.25])
        self.assertEqual(forage.score(world, old, p), {"score": 1.75, "recovery": 3})
        self.assertEqual(forage.score(world, new, p), {"score": 1.25, "recovery": 1})

    def test_sentinel_feedback_lags_the_turnover(self):
        p = dict(forage.SPEC["parameters"], turnover=1, turnover_jitter=0,
                 high=1, low=0, sampling=1, ticks=3)
        world = forage.generate(9, p)
        returns = world["sentinel_returns"]
        self.assertEqual(returns[0], [None, None])
        self.assertEqual(returns[1], world["patch_reward"][0])
        self.assertEqual(returns[2], world["patch_reward"][1])
        self.assertNotEqual(returns[1], returns[2])


if __name__ == "__main__":
    unittest.main()
