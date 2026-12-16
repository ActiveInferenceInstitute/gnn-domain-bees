"""Run a paired seed check for unique better-site selection by the deadline."""
import json
import sys
from collections import Counter
from dataclasses import replace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tests")]

from independent_scorer import replay  # noqa: E402
from src.gnn_swarm_choice.binding import FIXTURE  # noqa: E402
from src.gnn_swarm_choice.scouts import Policy  # noqa: E402
from src.gnn_swarm_choice.simulation import generate  # noqa: E402
from src.gnn_swarm_choice.sites import load_config  # noqa: E402

SEEDS = range(64)
OUTCOMES = ("better", "worse", "simultaneous", "deadline")


def classify(outcome: dict, better: str, worse: str) -> str:
    if outcome["status"] == "decided":
        return {better: "better", worse: "worse"}[outcome["winner"]]
    if outcome["status"] in ("simultaneous", "deadline") and outcome["winner"] is None:
        return outcome["status"]
    raise ValueError("Terminal outcome has inconsistent status or winner")


def paired_counts(before: list[str], after: list[str]) -> dict:
    transitions = Counter(zip(before, after, strict=True))
    return {source: {target: transitions[source, target] for target in OUTCOMES} for source in OUTCOMES}


def measure() -> dict:
    config_input = json.loads(FIXTURE.read_text(encoding="utf-8"))
    config = load_config(FIXTURE)
    fractions = (0.0, config.common_fraction)
    lower, higher = sorted(config_input["sites"], key=lambda site: site["quality"])
    if lower["quality"] == higher["quality"]:
        raise ValueError("The sensitivity analysis requires two sites with distinct qualities")
    conditions = {}
    for policy in Policy:
        for fraction in fractions:
            label = f"{policy.title()} {fraction:.2f}"
            current = replace(config, common_fraction=fraction)
            scenario = config_input | {"common_fraction": fraction}
            outcomes = []
            for seed in SEEDS:
                episode = generate(current, seed, policy)
                terminal, _ = replay(episode.public, scenario)
                if terminal != episode.public["outcome"]:
                    raise ValueError(f"Independent replay disagreement for {label}, seed {seed}")
                outcomes.append(classify(terminal, higher["label"], lower["label"]))
            conditions[label] = {
                "policy": str(policy), "shared_variance_fraction": fraction,
                "counts": {category: outcomes.count(category) for category in OUTCOMES},
                "outcomes_by_seed": outcomes,
            }

    contrasts = {}
    for policy in Policy:
        before, after = (conditions[f"{policy.title()} {fraction:.2f}"]["outcomes_by_seed"]
                         for fraction in fractions)
        transitions = paired_counts(before, after)
        gained = sum(transitions[source]["better"] for source in OUTCOMES if source != "better")
        lost = sum(transitions["better"][target] for target in OUTCOMES if target != "better")
        contrasts[str(policy)] = {
            "transitions": transitions, "gained_better": gained, "lost_better": lost,
            "change_in_better": gained - lost,
        }
    counts = [condition["counts"]["better"] for condition in conditions.values()]
    return {
        "question": "How does shared rating error change unique better-site selection across paired seeds?",
        "finding": (
            f"Across {len(SEEDS)} paired seeds, raising shared error from {fractions[0]:.2f} to "
            f"{fractions[1]:.2f} changed better-site selections from {counts[0]} to {counts[1]} "
            f"under count and from {counts[2]} to {counts[3]} under local."
        ),
        "limitation": "These paired synthetic worlds use one quality gap, travel setting, and decision deadline.",
        "panel": {
            "title": "Unique better-site selection by policy",
            "unit": "worlds selecting better site",
            "labels": list(conditions), "values": counts,
            "caption": "Counts use all seeded worlds at each setting, including deadlines and simultaneous quorums.",
        },
        "inputs": {"fixture": config_input, "shared_variance_fractions": list(fractions),
                   "seeds": list(SEEDS), "better_site": higher["label"]},
        "conditions": conditions,
        "paired_contrasts": contrasts,
    }


def recompute() -> bytes:
    """Recompute the follow-up without changing the saved evidence."""
    result = measure()
    return (json.dumps(result, indent=2, sort_keys=True, allow_nan=False) + "\n").encode("utf-8")


if __name__ == "__main__":
    target = Path(__file__).resolve().parents[1] / "evidence/robustness.json"
    target.write_bytes(recompute())
