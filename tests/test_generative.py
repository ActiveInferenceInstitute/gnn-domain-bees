from fractions import Fraction as F
from unittest import TestCase

from scripts.generative import (LABELS, SPEC, Settings, inspection, microcase,
                                posterior_site, simulate, world)


class TestGenerativeSwarm(TestCase):
    def test_hand_computed_gaussian_comparison(self):
        result = microcase()
        self.assertEqual(result["copy_variance_change"], 0)
        self.assertAlmostEqual(result["distinct_variance"], float(1 / (25 + 2 / F(725, 10000))))
        self.assertAlmostEqual(result["revisit_variance"],
                               float(1 / (25 + 1 / (F(4, 100) + F(1, 100) + F(225, 20000)))))
        self.assertLess(result["distinct_variance"], result["revisit_variance"])
        self.assertEqual(result["same_tick_winners"], 2)

    def test_copied_identity_differs_from_new_inspection(self):
        a = inspection(13, 0.6, 0, 0, 0, 1, 0.04)
        b = inspection(13, 0.6, 0, 0, 0, 2, 0.04)
        self.assertNotEqual(a.identity, b.identity)
        self.assertNotEqual(a.value, b.value)
        self.assertEqual(posterior_site((a, a), 0.04, use_provenance=True),
                         posterior_site((a,), 0.04, use_provenance=True))
        self.assertLess(posterior_site((a, a), 0.04, use_provenance=False)[1],
                        posterior_site((a,), 0.04, use_provenance=False)[1])

    def test_batch_replay_and_roundtrip_budget(self):
        setting = Settings(travel_budget=44, quorum=3)
        row = simulate(42, setting, "provenance")
        present = {}
        booked = 0
        for event in row["policy_trace"]:
            actor, site = event["actor"], event["site"]
            if event["action"] == "visit":
                booked += 2 * setting.routes[site]
                self.assertEqual(event["cumulative_booked"], booked)
            if event["action"] == "inspect":
                self.assertNotIn(actor, present)
                present[actor] = site
            if event["action"] == "depart":
                self.assertEqual(present.pop(actor), site)
        winners = [LABELS[i] for i in range(2) if list(present.values()).count(i) >= setting.quorum]
        self.assertEqual(row["winner"], winners[0] if len(winners) == 1 else None)
        self.assertEqual(booked, row["travel"])
        self.assertLessEqual(booked, setting.travel_budget)

    def test_contacts_follow_a_dance_and_do_not_book_travel(self):
        row = simulate(12, Settings(quorum=8), "count")
        dance = {(ev["time"], tuple(ev["report"])): ev for ev in row["policy_trace"]
                 if ev["action"] == "dance"}
        self.assertTrue(row["contacts"])
        for contact in row["contacts"]:
            source = dance[contact["time"] - 1, tuple(contact["report"])]
            self.assertEqual(contact["copies"], source["messages"])
            self.assertNotEqual(contact["actor"], source["actor"])

    def test_no_travel_no_decision(self):
        row = simulate(1, Settings(travel_budget=0), "anonymous")
        self.assertEqual((row["time"], row["status"], row["travel"], row["inspections"]),
                         (36, "deadline", 0, 0))

    def test_paired_world_is_reproducible_and_separates_truth(self):
        row = world(77, SPEC["heldout"])
        self.assertEqual(row, world(77, SPEC["heldout"]))
        self.assertNotIn("quality", row["public"])
        self.assertNotIn("better_site", repr(row["public"]))
        for name, policy in row["public"].items():
            self.assertEqual(row["scores"][name], float(policy["winner"] == row["truth"]["better_site"]))
        with self.assertRaises(ValueError):
            world(77, "future-scenario")
