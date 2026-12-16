"""Factorial site-access intervention with paired travel accounting."""
import json
import sys
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.robustness import FIXTURE, OUTCOMES, Policy, classify, generate, replay
from src.gnn_swarm_choice.sites import parse_config


def travel_cell(start, a, b):
    fixture = json.loads(FIXTURE.read_bytes())
    sites = {site["label"]: site for site in fixture["sites"]}
    if sites["A"]["quality"] >= sites["B"]["quality"]:
        raise ValueError("Expected a better site B")
    sites["A"]["travel_ticks"], sites["B"]["travel_ticks"] = a, b
    config = parse_config(fixture)
    seeds = list(range(start, start + 64))
    cell = {"start": start, "seeds": seeds, "travel": [a, b], "config_sha256": config.digest}
    for policy in Policy:
        outcomes, effort, elapsed = [], [], []
        for seed in seeds:
            tape = generate(config, seed, policy).public
            terminal, ticks = replay(tape, fixture)
            if terminal != tape["outcome"]:
                raise ValueError(f"Replay failed for {seed}, {policy}, {a}, {b}")
            outcomes.append(classify(terminal, "B", "A"))
            effort.append(ticks)
            elapsed.append(terminal["tick"])
        cell[str(policy)] = {
            "outcomes": outcomes, "travel_ticks": effort, "elapsed_ticks": elapsed,
            "counts": {outcome: outcomes.count(outcome) for outcome in OUTCOMES},
        }
    count, local = cell["count"], cell["local"]
    deltas = [(x == "better") - (y == "better")
              for x, y in zip(local["outcomes"], count["outcomes"], strict=True)]
    cell.update(local_only=deltas.count(1), count_only=deltas.count(-1),
                win_difference=sum(deltas),
                travel_difference=sum(local["travel_ticks"]) - sum(count["travel_ticks"]))
    return cell


def recompute() -> bytes:
    rows = [travel_cell(start, a, b) for start, a, b in product((0, 64), (2, 4), (2, 4))]
    near = [r["win_difference"] for r in rows if r["travel"] == [4, 2]]
    far = [r["win_difference"] for r in rows if r["travel"] == [2, 4]]
    out = {
        "question": "Does the advantage of local recruitment survive unequal access to the sites?",
        "finding": (f"When the better site took longer to reach, local minus count yielded "
                    f"{far[0]:+d} and {far[1]:+d} better-site wins in two blocks of 64 seeds. "
                    f"When the worse site took longer, the differences were {near[0]:+d} and {near[1]:+d}."),
        "limitation": "The comparison keeps the quality gap and shared error fixed and allows unequal travel expenditure.",
        "cells": rows, "episodes": sum(len(row["seeds"]) * 2 for row in rows),
        "positive_effort_cells": sum(r["travel_difference"] > 0 for r in rows),
    }
    return (json.dumps(out, indent=2, sort_keys=True, allow_nan=False) + "\n").encode("utf-8")


if __name__ == "__main__":
    (ROOT / "evidence/model-study.json").write_bytes(recompute())
