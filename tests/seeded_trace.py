"""Verify recorded policy inputs and outputs against deterministic simulator replay."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.gnn_swarm_choice.simulation import generate  # noqa: E402
from src.gnn_swarm_choice.sites import json_bytes, parse_config  # noqa: E402


def verify_seeded_trace(public: dict, evaluator: dict, config: dict) -> None:
    expected = generate(parse_config(config), public["seed"], public["policy"])
    events = public["events"]
    expected_events = expected.public["events"]
    if len(events) != len(expected_events):
        raise ValueError("Public event count differs from seeded replay")
    for index, (actual, reference) in enumerate(zip(events, expected_events, strict=True)):
        if json_bytes(actual) == json_bytes(reference):
            continue
        for key in ("view", "decision"):
            if json_bytes(actual.get(key)) != json_bytes(reference.get(key)):
                raise ValueError(f"Public {key} differs from seeded replay at event {index}")
        raise ValueError(f"Public event {index} differs from seeded replay")

    trace_fields = {"model_sha256", "execution"}
    public_run = {key: value for key, value in public.items() if key not in trace_fields}
    if json_bytes(public_run) != json_bytes(expected.public):
        raise ValueError("Public episode metadata differs from seeded replay")

    excluded = trace_fields | {"public_sha256", "score"}
    observed_world = {key: value for key, value in evaluator.items() if key not in excluded}
    expected_world = {key: value for key, value in expected.evaluator.items() if key != "score"}
    for field in observed_world.keys() | expected_world.keys():
        if (
            field not in observed_world
            or field not in expected_world
            or json_bytes(observed_world[field]) != json_bytes(expected_world[field])
        ):
            raise ValueError(f"Evaluator {field} differs from seeded replay")
