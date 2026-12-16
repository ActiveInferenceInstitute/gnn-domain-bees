"""Scout policy over own observations, with a fixed input boundary."""

from dataclasses import dataclass
from enum import StrEnum
from math import exp, sqrt
from random import Random

from .sites import Rules


class Action(StrEnum):
    WAIT = "wait"
    VISIT = "visit"
    DANCE = "dance"
    INHIBIT = "inhibit"


class Policy(StrEnum):
    COUNT = "count"
    LOCAL = "local"


@dataclass(frozen=True, slots=True)
class SiteView:
    own_rating: float | None
    dances: int
    stops: int
    reachable: bool


@dataclass(frozen=True, slots=True)
class ScoutView:
    tick: int
    last_site: int | None
    sites: tuple[SiteView, SiteView]
    dances_left: int
    stops_left: int
    revisits_left: int

    def __post_init__(self) -> None:
        if type(self.sites) is not tuple or len(self.sites) != 2:
            raise TypeError("Expected two immutable site observations")
        if any(type(site) is not SiteView for site in self.sites):
            raise TypeError("Expected SiteView records")


@dataclass(frozen=True, slots=True)
class Decision:
    action: Action
    site: int | None = None
    reason: str = ""


@dataclass(frozen=True, slots=True)
class Belief:
    mean: float
    variance: float


def belief(rating: float | None, rules: Rules) -> Belief:
    prior_variance = rules.prior_sd**2
    if rating is None:
        return Belief(rules.prior_mean, prior_variance)
    obs_variance = rules.assessment_sd**2
    gain = prior_variance / (prior_variance + obs_variance)
    return Belief(rules.prior_mean + gain * (rating - rules.prior_mean), obs_variance * gain)


def cue_weight(site: SiteView, estimate: Belief, rules: Rules) -> float:
    # A bounded consistency weight plus diminishing returns from an anonymous count.
    agreement = max(-40, min(40, (estimate.mean - rules.prior_mean) / rules.prior_sd))
    trust = 2 / (1 + exp(-agreement))
    repeat_discount = 1 + rules.redundancy_discount * max(0, site.dances - 1)
    return trust * site.dances / (repeat_discount * (1 + site.stops))


def choose(view: ScoutView, rules: Rules, policy: Policy, rng: Random) -> Decision:
    if type(view) is not ScoutView:
        raise TypeError("Policy accepts only ScoutView")
    reachable = [i for i, site in enumerate(view.sites) if site.reachable]
    if not reachable:
        return Decision(Action.WAIT, reason="time_limit")
    local = policy == Policy.LOCAL
    estimates = tuple(belief(site.own_rating, rules) for site in view.sites)
    if view.last_site is None:
        weights = [
            cue_weight(view.sites[i], estimates[i], rules) if local else view.sites[i].dances
            for i in reachable
        ]
        if sum(weights):
            site = rng.choices(reachable, weights=weights)[0]
            return Decision(Action.VISIT, site, "recruitment")
        if rng.random() < rules.explore_probability:
            return Decision(Action.VISIT, rng.choice(reachable), "exploration")
        return Decision(Action.WAIT, reason="no_contact")

    last = view.last_site
    other = 1 - last
    current, alternative = estimates[last], estimates[other]
    gap = current.mean - alternative.mean
    if local and view.revisits_left and other in reachable:
        uncertain = view.sites[other].own_rating is None and abs(
            gap
        ) <= rules.uncertainty_width * sqrt(current.variance + alternative.variance)
        if view.sites[last].stops or uncertain:
            return Decision(
                Action.VISIT, other, "received_stop" if view.sites[last].stops else "uncertain"
            )

    if gap >= 0:
        if local and view.stops_left and view.sites[other].dances and not view.sites[last].stops:
            return Decision(Action.INHIBIT, other, "competing_dance")
        if view.dances_left and (not local or not view.sites[last].stops):
            return Decision(Action.DANCE, last, "own_assessment")
    best = max(reachable, key=lambda site: (estimates[site].mean, rng.random()))
    return Decision(Action.VISIT, best, "return_to_site")
