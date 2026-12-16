"""Independent acceptance checks for the two-site domain process."""

import json
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from dataclasses import asdict, replace
from hashlib import sha256
from pathlib import Path
from random import Random
from types import SimpleNamespace
from unittest.mock import patch

from independent_scorer import effective_count, replay, tally
from replay_cases import SMALL, action, arrival_microcase, config_data, endorsements, physical, tape

from src.gnn_swarm_choice.binding import MODEL, ROOT, check_model
from src.gnn_swarm_choice.quorum import Quorum
from src.gnn_swarm_choice.scouts import Action, Policy, ScoutView, SiteView, belief, choose
from src.gnn_swarm_choice.simulation import generate
from src.gnn_swarm_choice.sites import Noise, json_bytes, load_config, parse_config


class DomainTests(unittest.TestCase):
    def setUp(self) -> None:
        self.source = config_data()
        self.config = load_config(SMALL)

    def test_hand_computed_arrival_microcase(self) -> None:
        public = arrival_microcase()
        expected = {
            "status": "decided",
            "tick": 2,
            "winner": "A",
            "reached": ("A",),
            "occupancy": {"A": 4, "B": 1},
        }
        self.assertEqual(replay(public, self.source), (expected, 10))
        stamp = Quorum(("A", "B"), 4)
        stamp.apply_batch([], [(i, 0 if i < 4 else 1) for i in range(5)])
        self.assertEqual(asdict(stamp.check(2, 30)), expected)
        score = tally(public, {"qualities": {"A": 0.4, "B": 0.65}}, self.source)
        self.assertEqual(
            (score["quality_loss"], score["wrong_site"], score["travel_cost"]), (0.25, True, 0.50)
        )

    def test_five_dances_fail_as_quorum_and_sources_differ(self) -> None:
        public, repeated, distinct, lineages = endorsements()
        result, cost = replay(public, self.source)
        self.assertEqual(len(public["events"]), 5)
        self.assertGreaterEqual(len(public["events"]), self.config.quorum)
        self.assertEqual(
            (result["status"], result["winner"], result["occupancy"], cost),
            ("deadline", None, {"A": 0, "B": 0}, 0),
        )
        self.assertEqual(effective_count(repeated, lineages, rho=0.6), 1)
        self.assertAlmostEqual(effective_count(distinct, lineages, rho=0.6), 25 / 9.8)
        self.assertEqual(effective_count(distinct, lineages, rho=0), 5)

    def test_equal_quality_and_simultaneous_batches(self) -> None:
        for order in (list(range(8)), list(reversed(range(8)))):
            state = Quorum(("A", "B"), 4)
            state.apply_batch([], [(i, i // 4) for i in order])
            result = state.check(2, 30)
            self.assertEqual(
                (result.status, result.winner, result.reached), ("simultaneous", None, ("A", "B"))
            )
        result, _ = replay(arrival_microcase(simultaneous=True), self.source)
        self.assertEqual((result["status"], result["winner"]), ("simultaneous", None))
        equal = self._equal_quality()
        score = tally(arrival_microcase(), {"qualities": {"A": 0.4, "B": 0.4}}, equal)
        self.assertEqual((score["wrong_site"], score["quality_loss"]), (None, 0))

    def test_departures_are_half_open_and_deadline_arrival_counts(self) -> None:
        state = Quorum(("A", "B"), 4)
        state.apply_batch([], [(i, 0) for i in range(3)])
        state.apply_batch([(0, 0)], [(3, 0)])
        self.assertIsNone(state.check(3, 30))
        state.apply_batch([], [(4, 0)])
        result = state.check(30, 30)
        self.assertEqual((result.status, result.winner), ("decided", "A"))
        scripted = tape(
            [action(0, i, "visit", "A", 2) for i in range(3)]
            + [action(2, 3, "visit", "A", 2)]
            + [physical(4, i, "departure", "A") for i in range(3)]
            + [physical(4, 3, "arrival", "A"), physical(6, 3, "departure", "A")]
        )
        scripted["events"][3:3] = [physical(2, i, "arrival", "A") for i in range(3)]
        result, _ = replay(scripted, self.source)
        self.assertEqual((result["status"], result["occupancy"]), ("deadline", {"A": 0, "B": 0}))

    def test_site_relabeling_swaps_winner_frequencies(self) -> None:
        def renamed(config: dict) -> dict:
            sites = [
                row | {"label": "B" if row["label"] == "A" else "A"} for row in config["sites"]
            ]
            return config | {"sites": sites}

        for source in (self.source, self._equal_quality()):
            for policy in Policy:
                base, swapped = Counter(), Counter()
                for seed in range(10):
                    a = generate(parse_config(source), seed, policy).public["outcome"]
                    b = generate(parse_config(renamed(source)), seed, policy).public["outcome"]
                    base[a["winner"]] += 1
                    swapped[b["winner"]] += 1
                    self.assertEqual((a["tick"], a["status"]), (b["tick"], b["status"]))
                self.assertGreater(base["A"] + base["B"], 0)
                self.assertEqual(
                    (base["A"], base["B"], base[None]), (swapped["B"], swapped["A"], swapped[None])
                )

    def test_policy_boundary_and_allowed_update(self) -> None:
        alone = SiteView(0.8, 0, 0, True)
        blank = SiteView(None, 0, 0, True)
        view = ScoutView(5, 0, (alone, blank), 2, 1, 1)
        rules = replace(self.config.rules, uncertainty_width=0)
        self.assertEqual(choose(view, rules, Policy.LOCAL, Random(1)).action, Action.DANCE)
        with self.assertRaises(TypeError):
            choose(SimpleNamespace(**asdict(view), quality=0.65), rules, Policy.LOCAL, Random(1))
        with self.assertRaises(TypeError):
            ScoutView(5, 0, (SimpleNamespace(**asdict(alone), lineage=1), blank), 2, 1, 1)
        with self.assertRaises(AttributeError):
            _ = view.lineage
        with self.assertRaises(AttributeError):
            _ = view.sites[0].quality

        def read_hidden(policy_view: ScoutView, *_: object) -> object:
            return policy_view.other_scout_visits

        with patch("src.gnn_swarm_choice.simulation.choose", side_effect=read_hidden):
            with self.assertRaises(AttributeError):
                generate(self.config, 17)
        with_stop = replace(view, sites=(replace(alone, stops=1), blank))
        response = choose(with_stop, rules, Policy.LOCAL, Random(1))
        self.assertEqual(
            (response.action, response.site, response.reason), (Action.VISIT, 1, "received_stop")
        )
        self.assertEqual(choose(with_stop, rules, Policy.COUNT, Random(1)).action, Action.DANCE)
        self.assertEqual(belief(None, rules).mean, 0.5)
        self.assertAlmostEqual(belief(0.8, rules).mean, 0.65)
        competitive = replace(view, sites=(alone, replace(blank, dances=1)))
        response = choose(competitive, rules, Policy.LOCAL, Random(1))
        self.assertEqual((response.action, response.site), (Action.INHIBIT, 1))
        uncertain = replace(view, sites=(replace(alone, own_rating=0.5), blank))
        self.assertEqual(
            choose(uncertain, self.config.rules, Policy.LOCAL, Random(1)).reason, "uncertain"
        )

    def test_paired_world_noise_and_repeat_assessments(self) -> None:
        independent = replace(self.config, common_fraction=0.0)
        common_only = replace(self.config, common_fraction=1.0)
        manual = Noise((1.0, -1.0), (-1.0,) + (0.0,) * 11)
        self.assertAlmostEqual(manual.assess(independent, 1, 0, 0), 0.35)
        self.assertAlmostEqual(manual.assess(common_only, 1, 0, 0), 0.95)
        self.assertEqual(manual.assess(common_only, 1, 0, 0), manual.assess(common_only, 1, 1, 0))
        self.assertEqual(Noise.draw(self.config, 17), Noise.draw(independent, 17))
        base, paired = [generate(config, 17) for config in (self.config, independent)]
        self.assertEqual(base.evaluator["qualities"], paired.evaluator["qualities"])
        self.assertEqual(base.evaluator["base_noise"], paired.evaluator["base_noise"])
        self.assertEqual(base.public["events"][:12], paired.public["events"][:12])
        saw_repeat = False
        for seed in range(10):
            episode = generate(self.config, seed)
            ids = [event["assessment"] for event in episode.evaluator["visits"]]
            saw_repeat |= len(ids) > len(set(ids))
        self.assertTrue(saw_repeat)

    def test_generated_reference_and_public_privacy(self) -> None:
        for policy in Policy:
            for seed in range(10):
                episode = generate(self.config, seed, policy)
                self.assertEqual(replay(episode.public, self.source)[0], episode.public["outcome"])
                self.assertEqual(
                    tally(episode.public, episode.evaluator, self.source),
                    episode.evaluator["score"],
                )
        episode = generate(self.config, 17)
        self.assertEqual(
            (episode.public["outcome"]["winner"], episode.public["outcome"]["tick"]), ("B", 11)
        )
        self.assertEqual(episode.public["outcome"]["occupancy"], {"A": 2, "B": 7})
        self.assertEqual(episode.evaluator["score"]["travel_ticks"], 38)
        self.assertFalse(episode.evaluator["score"]["wrong_site"])
        for forbidden in (b'"lineage"', b'"own_rating"', b'"qualities"', b'"assessments"'):
            self.assertNotIn(forbidden, json_bytes(episode.public))
        self.assertEqual(
            sum(a["kind"] == "arrival" for a in episode.public["events"]),
            len(episode.evaluator["visits"]),
        )

    def test_cli_replay_bytes_and_pair_checksum(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            for name in ("first", "second"):
                run = [
                    sys.executable,
                    "experiment.py",
                    "--config",
                    str(SMALL),
                    "--seed",
                    "17",
                    "--output",
                    str(directory / f"{name}.json"),
                ]
                subprocess.run(run, check=True, cwd=ROOT, capture_output=True)
            for extension in ("json", "evaluator.json"):
                a, b = [
                    json.loads((directory / f"{name}.{extension}").read_bytes())
                    for name in ("first", "second")
                ]
                revision = a.pop("execution")["revision"]
                self.assertEqual(len(revision), 40)
                b.pop("execution")
                self.assertEqual(json_bytes(a), json_bytes(b))
            cmd = [
                sys.executable,
                "tests/independent_scorer.py",
                str(SMALL),
                str(directory / "first.json"),
                str(directory / "first.evaluator.json"),
            ]
            subprocess.run(cmd, check=True, cwd=ROOT, capture_output=True)
            a["public_sha256"] = "0" * 64
            (directory / "first.evaluator.json").write_bytes(json_bytes(a))
            failure = subprocess.run(cmd, cwd=ROOT, capture_output=True)
            self.assertNotEqual(failure.returncode, 0)
            self.assertIn(b"traces do not match", failure.stderr)

    def test_trace_checker_rejects_tampered_views_reasons_and_private_links(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            public_file = Path(temporary) / "run.json"
            evaluator_file = public_file.with_suffix(".evaluator.json")
            subprocess.run(
                [
                    sys.executable,
                    "experiment.py",
                    "--config",
                    str(SMALL),
                    "--seed",
                    "17",
                    "--output",
                    str(public_file),
                ],
                cwd=ROOT,
                check=True,
                capture_output=True,
            )
            public_bytes = public_file.read_bytes()
            evaluator_bytes = evaluator_file.read_bytes()
            check = [
                sys.executable,
                "tests/independent_scorer.py",
                str(SMALL),
                str(public_file),
                str(evaluator_file),
            ]
            for field in (
                "dances",
                "own_visit_available",
                "own_rating",
                "reason",
                "private_views",
                "duplicate",
            ):
                with self.subTest(field=field):
                    public = json.loads(public_bytes)
                    evaluator = json.loads(evaluator_bytes)
                    event = public["events"][0]
                    if field == "reason":
                        event["decision"]["reason"] = "exploration"
                    elif field == "private_views":
                        evaluator[field][0]["own_assessments"]["A"] = 1
                    elif field == "own_visit_available":
                        event["view"]["sites"]["A"][field] = True
                    elif field != "duplicate":
                        event["view"]["sites"]["A"][field] = 99
                    body = {key: value for key, value in public.items() if key != "execution"}
                    evaluator["public_sha256"] = sha256(json_bytes(body)).hexdigest()
                    record = json_bytes(public)
                    if field == "duplicate":
                        record = record.replace(b'"view":', b'"view":{"own_rating":9},"view":', 1)
                    public_file.write_bytes(record)
                    evaluator_file.write_bytes(json_bytes(evaluator))
                    result = subprocess.run(check, cwd=ROOT, capture_output=True)
                    self.assertNotEqual(result.returncode, 0)
                    diagnostic = b"Duplicate" if field == "duplicate" else b"seeded"
                    self.assertIn(diagnostic, result.stderr)

    def test_config_and_binding_fail_closed_on_drift(self) -> None:
        with self.assertRaisesRegex(ValueError, "Unexpected"):
            parse_config(self.source | {"hidden": "forbidden"})
        with self.assertRaisesRegex(ValueError, "common_fraction"):
            parse_config(self.source | {"common_fraction": float("nan")})
        self.assertEqual(check_model(), sha256(MODEL.read_bytes()).hexdigest())
        with tempfile.TemporaryDirectory() as temporary:
            bad = Path(temporary) / "model.gnn.md"
            bad.write_text(MODEL.read_text().replace("dances[12,2", "dances[12,3"))
            with self.assertRaisesRegex(ValueError, "StateSpaceBlock"):
                check_model(bad)
            bad.write_text(MODEL.read_text().replace("common_fraction=0.6", "common_fraction=0.7"))
            with self.assertRaisesRegex(ValueError, "InitialParameterization"):
                check_model(bad)

    def _equal_quality(self) -> dict:
        return self.source | {"sites": [row | {"quality": 0.4} for row in self.source["sites"]]}
