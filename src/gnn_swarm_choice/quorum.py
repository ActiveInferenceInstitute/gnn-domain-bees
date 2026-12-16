"""Physical interval accounting and evaluator-only terminal scoring."""

from dataclasses import dataclass
from typing import Literal

from .sites import Config


@dataclass(frozen=True, slots=True)
class Outcome:
    status: Literal["decided", "simultaneous", "deadline"]
    tick: int
    winner: str | None
    reached: tuple[str, ...]
    occupancy: dict[str, int]


class Quorum:
    def __init__(self, labels: tuple[str, str], threshold: int) -> None:
        self.labels = labels
        self.threshold = threshold
        self.present: dict[int, int] = {}

    def apply_batch(
        self, departures: list[tuple[int, int]], arrivals: list[tuple[int, int]]
    ) -> None:
        """Each record is (scout, site axis index)."""
        updated = self.present.copy()
        for scout, site in departures:
            if updated.get(scout) != site:
                raise ValueError("Departure without matching presence")
            del updated[scout]
        for scout, site in arrivals:
            if scout in updated or site not in (0, 1):
                raise ValueError("Duplicate or invalid arrival")
            updated[scout] = site
        self.present = updated

    def check(self, tick: int, deadline: int) -> Outcome | None:
        occupancy = {label: 0 for label in self.labels}
        for site in self.present.values():
            occupancy[self.labels[site]] += 1
        reached = tuple(label for label in self.labels if occupancy[label] >= self.threshold)
        if len(reached) == 1:
            return Outcome("decided", tick, reached[0], reached, occupancy)
        if len(reached) == 2:
            return Outcome("simultaneous", tick, None, reached, occupancy)
        if tick == deadline:
            return Outcome("deadline", tick, None, reached, occupancy)
        return None


def score(config: Config, outcome: Outcome, travel_ticks: int) -> dict[str, object]:
    high = max(site.quality for site in config.sites)
    best = [site.label for site in config.sites if site.quality == high]
    quality_loss = None
    wrong_site = None
    if outcome.winner is not None:
        quality = next(site.quality for site in config.sites if site.label == outcome.winner)
        quality_loss = high - quality
        if len(best) == 1:
            wrong_site = quality_loss > 0
    return {
        "best_sites": best,
        "quality_loss": quality_loss,
        "travel_cost": travel_ticks * config.travel_cost_per_tick,
        "travel_ticks": travel_ticks,
        "unresolved": outcome.status != "decided",
        "wrong_site": wrong_site,
    }
