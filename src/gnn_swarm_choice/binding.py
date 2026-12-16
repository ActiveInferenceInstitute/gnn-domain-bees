"""Offline conformance check for the domain specification's executable subset."""

import json
import re
from dataclasses import asdict
from hashlib import sha256
from pathlib import Path

from .quorum import Quorum, score
from .scouts import Action, SiteView, belief, choose
from .simulation import TIME_UNIT, generate
from .sites import Config, Noise, Rules, Site, load_config

ROOT = Path(__file__).resolve().parents[2]
MODEL = ROOT / "models/swarm-choice.gnn.md"
FIXTURE = ROOT / "fixtures/small.json"

_FACTORS = {
    "quality": ("site", Site.quality, "float"),
    "lineage_noise": ("lineage", Noise.draw, "float"),
    "private_noise": ("scout", Noise.draw, "float"),
    "rating": ("scout,site", Noise.assess, "float"),
    "dances": ("scout,site", SiteView.dances, "int"),
    "stops": ("scout,site", SiteView.stops, "int"),
    "occupancy": ("site", Quorum.apply_batch, "int"),
    "memory": ("scout,site", SiteView.own_rating, "float"),
    "preference": ("scout,site", belief, "float"),
    "action": ("scout", choose, "int"),
    "clock": ("clock", generate, "int"),
    "terminal": ("scalar", Quorum.check, "int"),
    "score": ("scalar", score, "float"),
}


def _symbol(bound: object) -> str:
    if hasattr(bound, "__qualname__"):
        return bound.__qualname__
    return f"{bound.__objclass__.__qualname__}.{bound.__name__}"


def _parameters(config: Config) -> dict[str, object]:
    expected = asdict(config)
    expected.update(expected.pop("rules"))
    del expected["schema"]
    del expected["sites"]
    expected["qualities"] = [site.quality for site in config.sites]
    expected["travel_ticks"] = [site.travel_ticks for site in config.sites]
    return expected


def check_model(path: Path = MODEL, fixture: Path = FIXTURE) -> str:
    """Check specification bindings against runtime types and the exact small fixture."""
    raw = path.read_bytes()
    blocks = re.split(r"^## (.+)$", raw.decode(), flags=re.MULTILINE)
    if len(set(blocks[1::2])) != len(blocks[1::2]):
        raise ValueError("Duplicate specification section")
    sections = {
        name: content.strip().splitlines()
        for name, content in zip(blocks[1::2], blocks[2::2], strict=True)
    }
    config = load_config(fixture)
    sizes = {
        "site": len(config.sites),
        "scout": config.scout_count,
        "lineage": config.lineage_count,
        "clock": config.rules.deadline_ticks + 1,
        "action": len(Action),
        "scalar": 1,
    }
    axes = [
        ("site", _symbol(Config.sites)),
        ("scout", _symbol(Config.scout_count)),
        ("lineage", _symbol(Config.lineage_count)),
        ("clock", _symbol(Rules.deadline_ticks) + "+1"),
        ("action", _symbol(Action)),
    ]
    expected = {
        "AxisBindings": [f"{axis}={sizes[axis]}:{source}" for axis, source in axes],
        "FactorBindings": [
            f"{name}={axis}:{_symbol(source)}" for name, (axis, source, _) in _FACTORS.items()
        ],
        "StateSpaceBlock": [
            f"{name}[{','.join(str(sizes[a]) for a in axis.split(','))},type={dtype}]"
            for name, (axis, _, dtype) in _FACTORS.items()
        ],
        "ActionSpace": list(Action),
        "Time": [
            "Dynamic",
            "DiscreteTime",
            f"ModelTimeHorizon={config.rules.deadline_ticks}",
            f"TimeUnit={TIME_UNIT}",
        ],
    }
    for name, values in expected.items():
        if sections.get(name) != values:
            raise ValueError(f"Specification drift in {name}")
    parameter_lines = sections.get("InitialParameterization", [])
    pairs = [line.split("=", 1) for line in parameter_lines]
    parameters = {name: json.loads(value) for name, value in pairs}
    if len(pairs) != len(parameters) or parameters != _parameters(config):
        raise ValueError("Specification drift in InitialParameterization")
    connections = sections.get("Connections", [])
    if not connections or len(connections) != len(set(connections)):
        raise ValueError("Missing or duplicated Connections")
    for edge in connections:
        pair = edge.split(">")
        if len(pair) != 2 or any(factor not in _FACTORS for factor in pair):
            raise ValueError(f"Unknown Connections endpoint in {edge}")
    return sha256(raw).hexdigest()
