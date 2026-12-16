"""Validated world configuration and evaluator-only assessment draws."""

import json
from dataclasses import asdict, dataclass
from hashlib import sha256
from math import isfinite, sqrt
from pathlib import Path
from random import Random
from typing import Any

CONFIG_SCHEMA = "gnn-swarm-choice/config-v1"


def json_bytes(value: object) -> bytes:
    return (json.dumps(value, allow_nan=False, indent=2, sort_keys=True) + "\n").encode()


def addressed_rng(seed: int, stream: str, *address: str | int) -> Random:
    """Keep exogenous and policy sampling aligned when event schedules diverge."""
    key = json.dumps([seed, stream, *address], separators=(",", ":")).encode()
    return Random(int.from_bytes(sha256(key).digest()))


@dataclass(frozen=True, slots=True)
class Site:
    label: str
    quality: float
    travel_ticks: int


@dataclass(frozen=True, slots=True)
class Rules:
    """Configuration available to both policies without evaluator state."""

    deadline_ticks: int
    assessment_sd: float
    prior_mean: float
    prior_sd: float
    explore_probability: float
    dance_budget: int
    stop_budget: int
    revisit_budget: int
    uncertainty_width: float
    redundancy_discount: float


@dataclass(frozen=True, slots=True)
class Config:
    schema: str
    scout_count: int
    lineage_count: int
    sites: tuple[Site, Site]
    dwell_ticks: int
    quorum: int
    common_fraction: float
    contact_probability: float
    travel_cost_per_tick: float
    rules: Rules

    @property
    def digest(self) -> str:
        record = asdict(self)
        record.update(record.pop("rules"))
        return sha256(json_bytes(record)).hexdigest()


def _exact_keys(data: object, keys: set[str], block: str) -> dict[str, Any]:
    if not isinstance(data, dict) or set(data) != keys:
        raise ValueError(f"Unexpected or missing {block} fields")
    return data


def _int(value: object, name: str, minimum: int) -> None:
    if type(value) is not int or value < minimum:
        raise ValueError(f"{name} must be an integer ≥ {minimum}")


def _number(value: Any, name: str, minimum: float, maximum: float) -> None:
    if type(value) not in (int, float) or not minimum <= value <= maximum or not isfinite(value):
        raise ValueError(f"{name} must be finite and in [{minimum}, {maximum}]")


def parse_config(value: object) -> Config:
    rule_keys = set(Rules.__dataclass_fields__)
    top_keys = set(Config.__dataclass_fields__) - {"rules"}
    data = dict(_exact_keys(value, top_keys | rule_keys, "config"))
    if data["schema"] != CONFIG_SCHEMA or data["lineage_count"] != 2:
        raise ValueError("Expected config-v1 with two founding lineages")
    _int(data["lineage_count"], "lineage_count", 2)
    for field in ("deadline_ticks", "dwell_ticks", "quorum", "scout_count"):
        _int(data[field], field, 1)
    for field in ("dance_budget", "stop_budget", "revisit_budget"):
        _int(data[field], field, 0)
    for field in ("explore_probability", "contact_probability", "common_fraction", "prior_mean"):
        _number(data[field], field, 0, 1)
    for field in ("assessment_sd", "prior_sd"):
        _number(data[field], field, 1e-6, 10)
    for field in ("uncertainty_width", "redundancy_discount", "travel_cost_per_tick"):
        _number(data[field], field, 0, 10)
    if not 2 <= data["scout_count"] or not 1 <= data["quorum"] <= data["scout_count"]:
        raise ValueError("A colony needs two founders and an attainable quorum")
    raw_sites = data["sites"]
    if not isinstance(raw_sites, list) or len(raw_sites) != 2:
        raise ValueError("Expected exactly two sites")
    sites: list[Site] = []
    for raw in raw_sites:
        site = _exact_keys(raw, set(Site.__dataclass_fields__), "site")
        if not isinstance(site["label"], str) or not site["label"].strip():
            raise ValueError("Site labels must be nonempty strings")
        _number(site["quality"], "quality", 0, 1)
        _int(site["travel_ticks"], "travel_ticks", 1)
        if site["travel_ticks"] > data["deadline_ticks"]:
            raise ValueError("Each site must be reachable by the deadline")
        sites.append(Site(**site))
    if sites[0].label == sites[1].label:
        raise ValueError("Site labels must be distinct")
    data["sites"] = (sites[0], sites[1])
    data["rules"] = Rules(**{name: data.pop(name) for name in rule_keys})
    return Config(**data)


def _unique_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key {key}")
        result[key] = value
    return result


def load_config(path: Path) -> Config:
    return parse_config(
        json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_unique_keys)
    )


@dataclass(frozen=True, slots=True)
class Noise:
    """One standard-normal draw per lineage and one per scout per episode."""

    lineage: tuple[float, ...]
    scout: tuple[float, ...]

    @classmethod
    def draw(cls, config: Config, seed: int) -> "Noise":
        return cls(
            tuple(
                addressed_rng(seed, "lineage", i).gauss(0, 1) for i in range(config.lineage_count)
            ),
            tuple(addressed_rng(seed, "scout", i).gauss(0, 1) for i in range(config.scout_count)),
        )

    def assess(self, config: Config, site: int, scout: int, lineage: int) -> float:
        rho = config.common_fraction
        noise = sqrt(rho) * self.lineage[lineage] + sqrt(1 - rho) * self.scout[scout]
        return config.sites[site].quality + config.rules.assessment_sd * noise


@dataclass(frozen=True, slots=True)
class Assessment:
    id: int
    tick: int
    scout: int
    site: int
    lineage: int
    value: float
