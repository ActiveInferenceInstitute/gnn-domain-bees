"""Cross physical quorum and site access on common addressable noise tapes."""
import json
import sys
from itertools import product
from pathlib import Path
from statistics import mean, stdev

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.robustness import FIXTURE, Policy, classify, generate, replay
from src.gnn_swarm_choice.sites import parse_config

SEEDS = tuple(range(256, 288))
QUORUMS = (2, 4, 6)
ACCESS = {"B near": (4, 2), "Equal": (3, 3), "B far": (2, 4)}


def summarize(values):
    return {"mean": mean(values), "se": stdev(values) / len(values) ** 0.5}


def episode(seed, policy, threshold, travel):
    raw = json.loads(FIXTURE.read_bytes())
    raw["quorum"] = threshold
    for site, duration in zip(raw["sites"], travel, strict=True):
        site["travel_ticks"] = duration
    public = generate(parse_config(raw), seed, policy).public
    terminal, effort = replay(public, raw)
    if terminal != public["outcome"]:
        raise ArithmeticError("Independent quorum replay differs")
    result = classify(terminal, "B", "A")
    return {"outcome": result, "better": int(result == "better"),
            "unresolved": int(result in ("deadline", "simultaneous")),
            "tick": terminal["tick"], "travel": effort}


def build():
    cells = {}
    for threshold, access in product(QUORUMS, ACCESS):
        rows = []
        for seed in SEEDS:
            values = {str(policy): episode(seed, policy, threshold, ACCESS[access]) for policy in Policy}
            rows.append({"seed": seed, **values})
        cells[f"{threshold}:{access}"] = {
            "travel": ACCESS[access], "quorum": threshold, "worlds": rows,
            "contrasts": {metric: summarize([r["local"][metric] - r["count"][metric] for r in rows])
                          for metric in ("better", "unresolved", "tick", "travel")},
        }
    interaction = {}
    for threshold in QUORUMS:
        near = cells[f"{threshold}:B near"]["worlds"]
        far = cells[f"{threshold}:B far"]["worlds"]
        interaction[threshold] = summarize([
            (f["local"]["better"] - f["count"]["better"]) -
            (n["local"]["better"] - n["count"]["better"])
            for f, n in zip(far, near, strict=True)
        ])
    # The threshold is used only by the stopping rule; changing it cannot change actions before stopping.
    for access, policy, index in product(ACCESS, Policy, range(len(SEEDS))):
        rows = [cells[f"{threshold}:{access}"]["worlds"][index][str(policy)] for threshold in QUORUMS]
        for key in ("tick", "travel"):
            if [r[key] for r in rows] != sorted(r[key] for r in rows):
                raise ArithmeticError(f"Quorum monotonicity failed for {key}")
    return {
        "cells": cells, "interaction": interaction,
        "plot": {
            "title": "Does quorum change the access penalty?",
            "unit": "percentage points",
            "labels": [f"Quorum {q}" for q in QUORUMS],
            "values": [100 * interaction[q]["mean"] for q in QUORUMS],
            "caption": "Local-minus-count better-site wins when B is farther, minus the same contrast when B is nearer. Each point uses 32 matched seeds.",
        },
    }


def recompute():
    return (json.dumps(build(), indent=2, sort_keys=True, allow_nan=False) + "\n").encode()


if __name__ == "__main__":
    (ROOT / "evidence/extension.json").write_bytes(recompute())
