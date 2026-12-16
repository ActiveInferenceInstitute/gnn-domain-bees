"""Synchronous episode generator with separate public and evaluator records."""

from dataclasses import asdict, dataclass, field

from .quorum import Quorum, score
from .scouts import Action, Decision, Policy, ScoutView, SiteView, choose
from .sites import Assessment, Config, Noise, addressed_rng

PUBLIC_SCHEMA = "gnn-swarm-choice/public-v1"
EVALUATOR_SCHEMA = "gnn-swarm-choice/evaluator-v1"
TIME_UNIT = "tick"


@dataclass(frozen=True, slots=True)
class Trip:
    site: int
    arrival: int
    departure: int
    lineage: int


@dataclass(frozen=True, slots=True)
class Dance:
    scout: int
    assessment: Assessment


@dataclass(frozen=True, slots=True)
class Stop:
    scout: int
    site: int


@dataclass(slots=True)
class Scout:
    lineage: int
    dances_left: int
    stops_left: int
    revisits_left: int
    trip: Trip | None = None
    last: Assessment | None = None
    memory: dict[int, Assessment] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class Episode:
    public: dict[str, object]
    evaluator: dict[str, object]


def _view_record(view: ScoutView, labels: tuple[str, str]) -> dict[str, object]:
    return {
        "tick": view.tick,
        "last_site": None if view.last_site is None else labels[view.last_site],
        "sites": {
            label: {
                "own_visit_available": row.own_rating is not None,
                "dances": row.dances,
                "stops": row.stops,
                "reachable": row.reachable,
            }
            for label, row in zip(labels, view.sites, strict=True)
        },
        "dances_left": view.dances_left,
        "stops_left": view.stops_left,
        "revisits_left": view.revisits_left,
    }


def generate(config: Config, seed: int, policy: Policy = Policy.LOCAL) -> Episode:
    """Generate from a config and seed without reading files or a global RNG."""
    policy = Policy(policy)
    world = Noise.draw(config, seed)
    labels = config.sites[0].label, config.sites[1].label
    rules = config.rules
    quorum = Quorum(labels, config.quorum)
    scouts = [
        Scout(i % config.lineage_count, rules.dance_budget, rules.stop_budget, rules.revisit_budget)
        for i in range(config.scout_count)
    ]
    dances: list[Dance] = []
    stops: list[Stop] = []
    events: list[dict[str, object]] = []
    assessments: dict[tuple[int, int, int], Assessment] = {}
    visits: list[dict[str, int]] = []
    endorsements: list[dict[str, int]] = []
    private_views: list[dict[str, object]] = []
    travel_ticks = 0
    for tick in range(rules.deadline_ticks + 1):
        departures: list[tuple[int, int]] = []
        arrivals: list[tuple[int, int]] = []
        for i, scout in enumerate(scouts):
            trip = scout.trip
            if trip is None:
                continue
            if tick == trip.departure:
                departures.append((i, trip.site))
                scout.trip = None
            elif tick == trip.arrival:
                arrivals.append((i, trip.site))
                key = (i, trip.site, trip.lineage)
                if key not in assessments:
                    assessments[key] = Assessment(
                        len(assessments),
                        tick,
                        i,
                        trip.site,
                        trip.lineage,
                        world.assess(config, trip.site, i, trip.lineage),
                    )
                scout.last = scout.memory[trip.site] = assessments[key]

        quorum.apply_batch(departures, arrivals)
        for kind, batch in (("departure", departures), ("arrival", arrivals)):
            for scout, site in batch:
                if kind == "arrival":
                    visits.append(
                        {"event": len(events), "assessment": scouts[scout].memory[site].id}
                    )
                events.append({"tick": tick, "kind": kind, "scout": scout, "site": labels[site]})
        outcome = quorum.check(tick, rules.deadline_ticks)
        if outcome is not None:
            break

        next_dances: list[Dance] = []
        next_stops: list[Stop] = []
        for i, scout in enumerate(scouts):
            if scout.trip is not None:
                continue
            # Only signals from the previous tick are eligible. Their identities stay here.
            visible = [
                [
                    dance
                    for dance in dances
                    if dance.assessment.site == site
                    and dance.scout != i
                    and addressed_rng(seed, "dance_contact", tick, dance.scout, i).random()
                    < config.contact_probability
                ]
                for site in (0, 1)
            ]
            received = sum(
                stop.scout != i
                and scout.last is not None
                and stop.site == scout.last.site
                and addressed_rng(seed, "stop_contact", tick, stop.scout, i).random()
                < config.contact_probability
                for stop in stops
            )
            site_views = [
                SiteView(
                    scout.memory[site].value if site in scout.memory else None,
                    len(visible[site]),
                    received if scout.last is not None and scout.last.site == site else 0,
                    tick + config.sites[site].travel_ticks <= rules.deadline_ticks,
                )
                for site in (0, 1)
            ]
            view = ScoutView(
                tick,
                scout.last.site if scout.last else None,
                (site_views[0], site_views[1]),
                scout.dances_left,
                scout.stops_left,
                scout.revisits_left,
            )
            if tick == 0 and i < config.lineage_count:
                decision = Decision(Action.VISIT, i, "founder")
            elif tick == 0:
                decision = Decision(Action.WAIT, reason="initialization")
            else:
                decision = choose(view, rules, policy, addressed_rng(seed, "policy", tick, i))

            site = decision.site
            duration = 0
            if decision.action == Action.VISIT:
                assert site is not None
                if decision.reason == "recruitment":
                    sponsor = addressed_rng(seed, "sponsor", tick, i).choice(visible[site])
                    scout.lineage = sponsor.assessment.lineage
                if decision.reason in {"uncertain", "received_stop"}:
                    scout.revisits_left -= 1
                duration = config.sites[site].travel_ticks
                travel_ticks += duration
                scout.trip = Trip(
                    site, tick + duration, tick + duration + config.dwell_ticks, scout.lineage
                )
            elif decision.action == Action.DANCE:
                assert scout.last is not None
                scout.dances_left -= 1
                next_dances.append(Dance(i, scout.last))
                endorsements.append({"event": len(events), "assessment": scout.last.id})
            elif decision.action == Action.INHIBIT:
                assert site is not None
                scout.stops_left -= 1
                next_stops.append(Stop(i, site))

            if scout.memory:
                private_views.append(
                    {
                        "event": len(events),
                        "own_assessments": {labels[s]: a.id for s, a in scout.memory.items()},
                    }
                )
            events.append(
                {
                    "tick": tick,
                    "kind": "action",
                    "scout": i,
                    "view": _view_record(view, labels),
                    "decision": {
                        "action": decision.action,
                        "reason": decision.reason,
                        "site": labels[site] if site is not None else None,
                    },
                    "cost": {
                        "travel_ticks": duration,
                        "travel_cost": duration * config.travel_cost_per_tick,
                    },
                }
            )
        dances, stops = next_dances, next_stops

    assert outcome is not None
    public = {
        "schema": PUBLIC_SCHEMA,
        "seed": seed,
        "policy": policy,
        "config_sha256": config.digest,
        "time_unit": TIME_UNIT,
        "sites": list(labels),
        "quorum": config.quorum,
        "deadline": rules.deadline_ticks,
        "events": events,
        "outcome": asdict(outcome),
    }
    evaluator = {
        "schema": EVALUATOR_SCHEMA,
        "seed": seed,
        "policy": policy,
        "config_sha256": config.digest,
        "qualities": {site.label: site.quality for site in config.sites},
        "base_noise": asdict(world),
        "assessments": [asdict(a) | {"site": labels[a.site]} for a in assessments.values()],
        "visits": visits,
        "endorsements": endorsements,
        "private_views": private_views,
        "score": score(config, outcome, travel_ticks),
    }
    return Episode(public, evaluator)
