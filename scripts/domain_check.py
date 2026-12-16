"""Exhaust the effect of serializing arrivals that share one decision tick."""

import json
import sys
from collections import Counter
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.gnn_swarm_choice.quorum import Quorum

LABELS = ("A", "B")
ARRIVAL_COUNT = 8
THRESHOLDS = (3, 4, 5)


def decide(assignments, threshold, *, batched, reverse=False):
    quorum = Quorum(LABELS, threshold)
    arrivals = list(enumerate(assignments))
    if reverse:
        arrivals.reverse()  # Preserve the ID attached to each site.
    if batched:
        quorum.apply_batch([], arrivals)
        return quorum.check(1, 1).reached
    for arrival in arrivals:
        quorum.apply_batch([], [arrival])
        outcome = quorum.check(1, 2)
        if outcome is not None:
            return outcome.reached
    return ()


def label(outcome):
    if not outcome:
        return "deadline"
    if len(outcome) == len(LABELS):
        return "simultaneous"
    return outcome[0]


def build():
    rows = {}
    for threshold in THRESHOLDS:
        outcomes = Counter()
        serialized = Counter()
        switches = 0
        for order in product(range(len(LABELS)), repeat=ARRIVAL_COUNT):
            batch = decide(order, threshold, batched=True)
            stream = decide(order, threshold, batched=False)
            expected = tuple(
                name for index, name in enumerate(LABELS) if order.count(index) >= threshold
            )
            reverse = decide(order, threshold, reverse=True, batched=True)
            swapped = decide(tuple(1 - site for site in order), threshold, batched=True)
            if batch != expected or reverse != batch:
                raise ArithmeticError("A synchronous outcome depends on serialization")
            if swapped != tuple(name for name, original in zip(LABELS, reversed(LABELS))
                                if original in batch):
                raise ArithmeticError("Site relabeling changed batch resolution")
            if len(batch) != 2 and stream != batch:
                raise ArithmeticError("Serialization disagreed outside simultaneous quorums")
            outcomes[label(batch)] += 1
            serialized[label(stream)] += 1
            if len(batch) == 2:
                switches += stream != decide(order, threshold, reverse=True, batched=False)
        rows[str(threshold)] = {
            "batch": dict(outcomes),
            "first_crossing": dict(serialized),
            "simultaneous_to_unique": outcomes["simultaneous"],
            "winner_switches_under_reversal": switches,
        }
    return {
        "schema": "gnn-swarm-choice/arrival-serialization-v1",
        "question": "Can serializing same-tick arrivals create an artificial unique quorum?",
        "finding": "First crossing converts every simultaneous batch quorum to a unique winner. "
                   "At quorum four, reversing row order changes 40 of the 70 artificial winners.",
        "limitation": "This exhausts binary assignments of eight arrivals within a single tick, "
                      "with no prior occupants or departures. It does not estimate field frequencies.",
        "measures": {"arrivals": ARRIVAL_COUNT, "orders_per_threshold": 2 ** ARRIVAL_COUNT,
                     "thresholds": rows},
    }


def recompute():
    return (json.dumps(build(), indent=2, sort_keys=True, allow_nan=False) + "\n").encode()


if __name__ == "__main__":
    (ROOT / "evidence/domain-check.json").write_bytes(recompute())
