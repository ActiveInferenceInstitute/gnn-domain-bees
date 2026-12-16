"""Independent public event replay and evaluator score calculation.

Physical replay, scoring, and the covariance audit run without the simulator.
The CLI also compares policy records against a separate, seeded simulator replay.
"""

import argparse
import json
from collections import defaultdict
from hashlib import sha256
from math import isfinite
from pathlib import Path
from typing import Any


def replay(public: dict, config: dict) -> tuple[dict[str, Any], int]:
    sites = tuple(row["label"] for row in config["sites"])
    horizon = config["deadline_ticks"]
    minimum = config["quorum"]
    if (tuple(public["sites"]), public["deadline"], public["quorum"]) != (sites, horizon, minimum):
        raise ValueError("Public axes or clock mismatch")

    events_by_time = defaultdict(list)
    previous = -1
    for event in public["events"]:
        tick = event["tick"]
        if not previous <= tick <= horizon or tick < 0:
            raise ValueError("Events out of time order or horizon")
        previous = tick
        events_by_time[tick].append(event)

    ballots = {site: set() for site in sites}
    bookings = {}
    due_departures = {}
    travel = 0
    for tick in range(horizon + 1):
        events = events_by_time[tick]
        # Check all due departures and arrivals before applying either kind of record.
        leaving = {(row["scout"], row["site"]) for row in events if row["kind"] == "departure"}
        arriving = {(row["scout"], row["site"]) for row in events if row["kind"] == "arrival"}
        if leaving != {
            (scout, site) for scout, (when, site) in due_departures.items() if when == tick
        }:
            raise ValueError("Invalid departure batch")
        if arriving != {(scout, site) for scout, (when, site) in bookings.items() if when == tick}:
            raise ValueError("Invalid arrival batch")
        if sum(row["kind"] != "action" for row in events) != len(leaving) + len(arriving):
            raise ValueError("Repeated or unknown physical event")
        for scout, site in leaving:
            ballots[site].remove(scout)
            del due_departures[scout]
        for scout, site in arriving:
            ballots[site].add(scout)
            due_departures[scout] = (tick + config["dwell_ticks"], site)
            del bookings[scout]

        reached = tuple(site for site in sites if len(ballots[site]) >= minimum)
        actions = [row for row in events if row["kind"] == "action"]
        if reached or tick == horizon:
            if actions or previous > tick:
                raise ValueError("Actions or events after terminal batch")
            winner = reached[0] if len(reached) == 1 else None
            status = (
                ("decided" if winner is not None else "simultaneous") if reached else "deadline"
            )
            return {
                "status": status,
                "tick": tick,
                "winner": winner,
                "reached": reached,
                "occupancy": {site: len(ballots[site]) for site in sites},
            }, travel

        acting = set()
        travel_by_site = {row["label"]: row["travel_ticks"] for row in config["sites"]}
        for row in actions:
            scout = row["scout"]
            action, site = row["decision"]["action"], row["decision"]["site"]
            if (
                not 0 <= scout < config["scout_count"]
                or scout in acting
                or scout in bookings
                or scout in due_departures
            ):
                raise ValueError("Scout cannot act in this batch")
            acting.add(scout)
            if action not in {"visit", "dance", "inhibit", "wait"}:
                raise ValueError("Unknown action")
            if (action == "wait" and site is not None) or (action != "wait" and site not in sites):
                raise ValueError("Invalid action site")
            duration = 0
            if action == "visit":
                duration = travel_by_site[site]
                if tick + duration > horizon:
                    raise ValueError("Late arrival booking")
                bookings[scout] = (tick + duration, site)
                travel += duration
            if row["cost"] != {
                "travel_ticks": duration,
                "travel_cost": duration * config["travel_cost_per_tick"],
            }:
                raise ValueError("Invalid cost")
    raise AssertionError("Missing deadline")


def tally(public: dict, evaluator: dict, config: dict) -> dict[str, object]:
    outcome, travel = replay(public, config)
    quality = evaluator["qualities"]
    if quality != {row["label"]: row["quality"] for row in config["sites"]}:
        raise ValueError("Evaluator qualities do not match configuration")
    maximum = max(quality.values())
    best = [site for site in public["sites"] if quality[site] == maximum]
    winner = outcome["winner"]
    loss = maximum - quality[winner] if winner is not None else None
    return {
        "best_sites": best,
        "quality_loss": loss,
        "travel_cost": config["travel_cost_per_tick"] * travel,
        "travel_ticks": travel,
        "unresolved": outcome["status"] in {"deadline", "simultaneous"},
        "wrong_site": winner not in best if winner is not None and len(best) == 1 else None,
    }


def effective_count(ids: list[int], lineages: dict[int, int], rho: float) -> float:
    """Variance-equivalent sample count for same-site fixed endorsements."""
    if not ids:
        raise ValueError("At least one endorsement is required")
    summed = 0.0
    for first in ids:
        for second in ids:
            if first == second:
                summed += 1
            elif lineages[first] == lineages[second]:
                summed += rho
    return len(ids) ** 2 / summed


def read_trace(path: Path) -> dict:
    def unique(pairs: list[tuple[str, object]]) -> dict:
        record = dict(pairs)
        if len(record) != len(pairs):
            raise ValueError("Duplicate JSON field in replay input")
        return record

    def finite(token: str) -> float:
        value = float(token)
        if not isfinite(value):
            raise ValueError("Nonfinite number in replay input")
        return value

    record = json.loads(
        path.read_bytes(), object_pairs_hook=unique, parse_float=finite, parse_constant=finite
    )
    if not isinstance(record, dict):
        raise ValueError("Expected a JSON object for replay input")
    return record


def main() -> None:
    from seeded_trace import verify_seeded_trace

    parser = argparse.ArgumentParser(description=__doc__)
    for name in ["config", "public", "evaluator"]:
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    config, public, evaluator = (
        read_trace(path) for path in (args.config, args.public, args.evaluator)
    )
    source = dict(public)
    source.pop("execution")
    digest = sha256((json.dumps(source, allow_nan=False, indent=2, sort_keys=True) + "\n").encode())
    if digest.hexdigest() != evaluator["public_sha256"]:
        raise ValueError("Public and evaluator traces do not match")
    for field in ("model_sha256", "config_sha256", "seed", "policy"):
        if public[field] != evaluator[field]:
            raise ValueError(f"Trace mismatch for {field}")
    config_digest = sha256(
        (json.dumps(config, allow_nan=False, indent=2, sort_keys=True) + "\n").encode()
    )
    if public["config_sha256"] != config_digest.hexdigest():
        raise ValueError("Config digest mismatch")
    outcome, _ = replay(public, config)
    outcome["reached"] = list(outcome["reached"])
    if outcome != public["outcome"] or tally(public, evaluator, config) != evaluator["score"]:
        raise ValueError("Independent outcome or score mismatch")
    verify_seeded_trace(public, evaluator, config)
    print(json.dumps({"outcome": outcome, "score": evaluator["score"]}, sort_keys=True))


if __name__ == "__main__":
    main()
