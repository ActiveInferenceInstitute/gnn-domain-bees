"""Closed-loop recruitment with explicit inspection records and round-trip costs."""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from math import fsum
from statistics import mean

from gnn_research.runtime import rng as addressed_rng
from src.gnn_swarm_choice.quorum import Quorum

SPEC = {
    "question": "Does provenance-aware recruitment improve correct physical quorum under copied reports and unequal access?",
    "finding": "Correct-quorum contrasts share founders, addressed draws, routes and round-trip travel caps across policies.",
    "limitation": "This synthetic colony has fixed anonymous contact probabilities and observed simulated source tags in the provenance policy. It does not quantify field performance.",
    "unit": "correct unique quorum per world",
    "baseline": "anonymous",
    "proposal": "provenance",
    "direction": "max",
    "development": "moderate-copy",
    "heldout": "high-copy-far-access",
    "roles": {"quality": "HiddenState", "rating": "Observation", "action": "Action", "clock": "Time"},
    "parameters": {"scouts": 8, "quorum": 4, "horizon": 36, "travel_budget": 96,
                   "prior_variance": 0.04, "scout_variance": 0.01, "visit_variance": 0.0225},
}
POLICIES = ("count", "private", "anonymous", "provenance")
LABELS = ("A", "B")
SCOUTS = SPEC["parameters"]["scouts"]
PRIOR_VARIANCE = SPEC["parameters"]["prior_variance"]
SCOUT_VARIANCE = SPEC["parameters"]["scout_variance"]
VISIT_VARIANCE = SPEC["parameters"]["visit_variance"]


@dataclass(frozen=True)
class Settings:
    routes: tuple[int, int] = (2, 4)
    shared_variance: float = 0.23**2
    copies: int = 3
    travel_budget: int = SPEC["parameters"]["travel_budget"]
    horizon: int = SPEC["parameters"]["horizon"]
    quorum: int = SPEC["parameters"]["quorum"]
    dwell: int = 4


@dataclass(frozen=True)
class Report:
    scout: int
    site: int
    lineage: int
    inspection: int
    value: float

    @property
    def identity(self) -> tuple[int, int, int]:
        return self.scout, self.site, self.inspection


@dataclass(frozen=True)
class Trip:
    site: int
    inspect: int
    leave: int
    return_at: int


@dataclass
class Scout:
    lineage: int
    trip: Trip | None = None
    own: list[Report] = field(default_factory=list)
    contacts: list[Report] = field(default_factory=list)
    danced: bool = False
    site_attempts: list[int] = field(default_factory=lambda: [0, 0])


def inspection(seed: int, quality: float, scout: int, site: int, lineage: int,
               index: int, shared_variance: float) -> Report:
    shared = addressed_rng(seed, "site_lineage", site, lineage).gauss(0, shared_variance**0.5)
    stable = addressed_rng(seed, "site_scout", site, scout).gauss(0, SCOUT_VARIANCE**0.5)
    residual = addressed_rng(seed, "inspection", site, scout, index).gauss(0, VISIT_VARIANCE**0.5)
    return Report(scout, site, lineage, index, quality + shared + stable + residual)


def posterior_site(reports: tuple[Report, ...], shared_variance: float,
                   *, use_provenance: bool) -> tuple[float, float]:
    """Gaussian update for a site, treating its measurement sample as given."""
    if use_provenance:
        by_lineage = defaultdict(lambda: defaultdict(list))
        unique = {report.identity: report for report in reports}
        for report in unique.values():
            by_lineage[report.lineage][report.scout].append(report.value)
        groups = []
        for scouts in by_lineage.values():
            cells = [(mean(values), 1 / (SCOUT_VARIANCE + VISIT_VARIANCE / len(values)))
                     for values in scouts.values()]
            precision = fsum(weight for _, weight in cells)
            center = fsum(value * weight for value, weight in cells) / precision
            groups.append((center, 1 / (shared_variance + 1 / precision)))
    else:
        weight = 1 / (shared_variance + SCOUT_VARIANCE + VISIT_VARIANCE)
        groups = [(report.value, weight) for report in reports]
    precision = 1 / PRIOR_VARIANCE + fsum(weight for _, weight in groups)
    location = (0.5 / PRIOR_VARIANCE + fsum(value * weight for value, weight in groups)) / precision
    return location, 1 / precision


def select(policy: str, own: tuple[Report, ...], heard: tuple[Report, ...],
           routes: tuple[int, int], feasible: tuple[int, ...], shared_variance: float,
           rng) -> int:
    if policy == "count":
        weights = [1 + sum(report.site == site for report in heard) for site in feasible]
        return rng.choices(feasible, weights=weights)[0]
    sample = own if policy == "private" else own + heard
    estimates = {
        site: posterior_site(tuple(report for report in sample if report.site == site),
                             shared_variance, use_provenance=policy != "anonymous")
        for site in feasible
    }
    return max(feasible, key=lambda site: (
        estimates[site][0] + 0.7 * estimates[site][1]**0.5 - 0.012 * routes[site],
        rng.random(),
    ))


def simulate(seed: int, settings: Settings, policy: str) -> dict:
    """Apply a policy to one colony, measuring choices only after arrival batches."""
    if policy not in POLICIES:
        raise ValueError(f"Unknown swarm policy: {policy}")
    best = addressed_rng(seed, "quality").randrange(2)
    qualities = (0.68, 0.38) if best == 0 else (0.38, 0.68)
    scouts = [Scout(index % 3) for index in range(SCOUTS)]
    quorum = Quorum(LABELS, settings.quorum)
    travel = 0
    reports_seen = 0
    reports_sent = 0
    event_log = []
    contact_log = []
    dances = []
    for tick in range(settings.horizon + 1):
        arrivals = []
        departures = []
        for index, scout in enumerate(scouts):
            trip = scout.trip
            if trip is None:
                continue
            if trip.inspect == tick:
                report = inspection(seed, qualities[trip.site], index, trip.site, scout.lineage,
                                    scout.site_attempts[trip.site], settings.shared_variance)
                scout.own.append(report)
                scout.danced = False
                arrivals.append((index, trip.site))
                event_log.append({"time": tick, "actor": index, "action": "inspect",
                                  "site": trip.site, "report": list(report.identity), "rating": report.value})
            if trip.leave == tick:
                departures.append((index, trip.site))
                event_log.append({"time": tick, "actor": index, "action": "depart", "site": trip.site})
            if trip.return_at == tick:
                scout.trip = None
                event_log.append({"time": tick, "actor": index, "action": "return", "site": trip.site})
        quorum.apply_batch(departures, arrivals)
        result = quorum.check(tick, settings.horizon)
        if result is not None:
            break

        next_dances = []
        for index, scout in enumerate(scouts):
            if scout.trip is not None:
                continue
            for report in dances:
                if report.scout == index:
                    continue
                draw = addressed_rng(seed, "contact", tick, report.scout, index)
                if draw.random() < 0.75:
                    scout.contacts.extend([report] * settings.copies)
                    reports_seen += settings.copies
                    contact_log.append({"time": tick, "actor": index,
                                        "report": list(report.identity), "rating": report.value,
                                        "lineage": report.lineage, "copies": settings.copies})
            if scout.own and not scout.danced:
                scout.danced = True
                report = scout.own[-1]
                next_dances.append(report)
                reports_sent += settings.copies
                event_log.append({"time": tick, "actor": index, "action": "dance",
                                  "site": report.site, "report": list(report.identity),
                                  "messages": settings.copies})
                continue

            feasible = tuple(site for site, route in enumerate(settings.routes)
                             if travel + 2 * route <= settings.travel_budget
                             and tick + route <= settings.horizon)
            if not feasible:
                continue
            rng = addressed_rng(seed, "policy", tick, index)
            if tick == 0:
                if index >= 2 or index not in feasible:
                    continue
                site = index
            elif (not scout.contacts and not scout.own and rng.random() >= 0.15):
                continue
            else:
                site = select(policy, tuple(scout.own), tuple(scout.contacts), settings.routes,
                              feasible, settings.shared_variance, rng)
            route = settings.routes[site]
            arrival = tick + route
            leave = arrival + settings.dwell
            travel += 2 * route
            scout.site_attempts[site] += 1
            scout.trip = Trip(site, arrival, leave, leave + route)
            event_log.append({"time": tick, "actor": index, "action": "visit", "site": site,
                              "booked": 2 * route, "cumulative_booked": travel})
        dances = next_dances
    won = result.winner == LABELS[best]
    return {
        "score": float(won),
        "winner": result.winner,
        "status": result.status,
        "time": result.tick,
        "travel": travel,
        "reports_sent": reports_sent,
        "reports_seen": reports_seen,
        "inspections": sum(len(scout.own) for scout in scouts),
        "policy_trace": event_log,
        "contacts": contact_log,
    }


def world(seed: int, scenario: str) -> dict:
    if scenario == SPEC["development"]:
        settings = Settings(copies=2)
    elif scenario == SPEC["heldout"]:
        settings = Settings(routes=(2, 5), shared_variance=0.30**2, copies=4)
    else:
        raise ValueError(f"Unknown scenario: {scenario}")
    runs = {policy: simulate(seed, settings, policy) for policy in POLICIES}
    scores = {policy: row.pop("score") for policy, row in runs.items()}
    recovery = {policy: row["time"] if row["status"] == "decided" else settings.horizon + 1
                for policy, row in runs.items()}
    best = addressed_rng(seed, "quality").randrange(2)
    return {"scores": scores, "recovery": recovery, "public": runs,
            "truth": {"better_site": LABELS[best],
                      "quality": [0.68, 0.38] if best == 0 else [0.38, 0.68]}}


def microcase() -> dict[str, float | int]:
    report = Report(0, 0, 0, 1, 0.8)
    independent = Report(1, 0, 1, 1, 0.8)
    reused = Report(0, 0, 0, 2, 0.8)
    shared = 0.04
    single = posterior_site((report,), shared, use_provenance=True)[1]
    copy = posterior_site((report, report), shared, use_provenance=True)[1]
    distinct = posterior_site((report, independent), shared, use_provenance=True)[1]
    revisit = posterior_site((report, reused), shared, use_provenance=True)[1]
    quorum = Quorum(LABELS, 2)
    quorum.apply_batch([], [(0, 0), (1, 0), (2, 1), (3, 1)])
    reached = len(quorum.check(2, 4).reached)
    return {"copy_variance_change": copy - single,
            "distinct_variance": distinct, "revisit_variance": revisit,
            "same_tick_winners": reached}
