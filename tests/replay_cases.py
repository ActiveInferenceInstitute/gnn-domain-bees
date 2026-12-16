"""Short scripted tapes for hand-checking the public and evaluator protocols."""

import json
from pathlib import Path

SMALL = Path(__file__).resolve().parents[1] / "fixtures/small.json"


def config_data() -> dict:
    return json.loads(SMALL.read_text(encoding="utf-8"))


def action(tick: int, scout: int, verb: str, site: str, travel: int = 0) -> dict:
    return {
        "tick": tick,
        "scout": scout,
        "kind": "action",
        "decision": {"action": verb, "site": site},
        "cost": {"travel_ticks": travel, "travel_cost": travel * 0.05},
    }


def physical(tick: int, scout: int, kind: str, site: str) -> dict:
    return {"tick": tick, "scout": scout, "kind": kind, "site": site}


def tape(events: list[dict]) -> dict:
    return {"sites": ["A", "B"], "quorum": 4, "deadline": 30, "events": events}


def endorsements() -> tuple[dict, list[int], list[int], dict[int, int]]:
    """Same five public dances with two alternative evaluator source records."""
    public = tape([action(tick, tick, "dance", "A") for tick in range(5)])
    return public, [0] * 5, list(range(5)), {0: 0, 1: 0, 2: 0, 3: 1, 4: 1}


def arrival_microcase(simultaneous: bool = False) -> dict:
    destinations = ["A"] * 4 + ["B"] * (4 if simultaneous else 1)
    bookings = [action(0, scout, "visit", site, 2) for scout, site in enumerate(destinations)]
    arrivals = [physical(2, scout, "arrival", site) for scout, site in enumerate(destinations)]
    return tape(bookings + arrivals)
