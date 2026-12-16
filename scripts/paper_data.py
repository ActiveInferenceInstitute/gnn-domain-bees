"""Regenerate manuscript panels from simulation and independent replay."""

import sys
from collections import Counter
from dataclasses import replace
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tests")]

from independent_scorer import effective_count, replay, tally  # noqa: E402
from replay_cases import arrival_microcase, config_data, endorsements  # noqa: E402

from src.gnn_swarm_choice.binding import FIXTURE, check_model  # noqa: E402
from src.gnn_swarm_choice.scouts import Policy  # noqa: E402
from src.gnn_swarm_choice.simulation import generate  # noqa: E402
from src.gnn_swarm_choice.sites import json_bytes, load_config  # noqa: E402


def build_evidence() -> dict:
    config = load_config(FIXTURE)
    raw_config = config_data()
    public, copies, distinct, lineages = endorsements()
    no_arrivals, _ = replay(public, raw_config)
    single, _ = replay(arrival_microcase(), raw_config)
    simultaneous, _ = replay(arrival_microcase(simultaneous=True), raw_config)
    rho = config.common_fraction
    counts = [
        effective_count(copies, lineages, rho),
        effective_count(distinct, lineages, rho),
        effective_count(distinct, lineages, 0),
    ]

    seed = 17
    runs = []
    for policy in Policy:
        for fraction in (0.0, rho):
            current = replace(config, common_fraction=fraction)
            episode = generate(current, seed, policy)
            scenario = raw_config | {"common_fraction": fraction}
            outcome, _ = replay(episode.public, scenario)
            score = tally(episode.public, episode.evaluator, scenario)
            if outcome != episode.public["outcome"] or score != episode.evaluator["score"]:
                raise ValueError("Manuscript result failed independent replay")
            action_counts = Counter(
                event["decision"]["action"]
                for event in episode.public["events"]
                if event["kind"] == "action"
            )
            runs.append(
                {
                    "label": f"{policy.title()} {fraction:g}",
                    "policy": policy,
                    "common_fraction": fraction,
                    "config_sha256": current.digest,
                    "event_sha256": sha256(json_bytes(episode.public["events"])).hexdigest(),
                    "outcome": outcome,
                    "score": score,
                    "actions": dict(action_counts),
                }
            )

    terminal = runs[-1]["outcome"]["occupancy"]
    run_labels = [run["label"] for run in runs]
    return {
        "title": "From Recruitment to Quorum Under Correlated Scout Assessments",
        "short": "Correlated Scout Assessments",
        "question": "How does shared error change what a fixed number of scout endorsements tells the swarm?",
        "findings": "Five endorsements had an effective count between one and five, and without physical arrivals they never elected a site.",
        "limits": "A scripted evidence fixture and one simulated seed cannot estimate colony-level error rates or identify how bees interpret dances.",
        "panels": [
            {
                "title": "Evidence from five endorsements",
                "unit": "effective samples",
                "labels": ["One source", "Shared lineage", "Independent"],
                "values": counts,
                "caption": "Five reports carry one effective sample if copied and 2.55 if five scouts share two correlated lineages.",
            },
            {
                "title": "Physical presence at terminal tick",
                "unit": "scouts",
                "labels": list(terminal),
                "values": list(terminal.values()),
                "caption": "In the default replay, site B crossed the four-scout threshold with seven scouts present.",
            },
            {
                "title": "Time to physical quorum",
                "unit": "ticks",
                "labels": run_labels,
                "values": [run["outcome"]["tick"] for run in runs],
                "caption": "Across the paired seed-17 illustrations, physical quorum occurred between ticks seven and eleven.",
            },
            {
                "title": "Travel booked before decision",
                "unit": "scout-ticks",
                "labels": run_labels,
                "values": [run["score"]["travel_ticks"] for run in runs],
                "caption": "Local-rule trajectories booked more scout travel in both of these matched-seed illustrations.",
            },
        ],
        "seed": seed,
        "model_sha256": check_model(),
        "fixture_config_sha256": config.digest,
        "runs": runs,
        "microcases": {
            "zero_arrivals": no_arrivals,
            "single_site": single,
            "two_sites": simultaneous,
            "fixed_endorsements": len(public["events"]),
            "repeated_ids": copies,
            "distinct_ids": distinct,
            "lineages": lineages,
        },
    }


def main() -> None:
    result = build_evidence()
    (ROOT / "evidence/pilot.json").write_bytes(json_bytes(result))
    print(
        f"Generated four panels from {len(result['runs'])} replays and three physical microcases."
    )


if __name__ == "__main__":
    main()
