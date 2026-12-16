"""Patch allocation under temporally changing reward with delayed sentinel samples."""

from random import Random
from statistics import mean

SPEC = dict(
    name="Adaptive foraging under patch turnover",
    question="Does recent nectar evidence improve allocation after the rewarding patch changes?",
    unit="nectar units foregone per interval",
    direction="min",
    baseline="cumulative_returns",
    proposal="discounted_returns",
    latent="patch_reward",
    observation="sentinel_returns",
    action="forager_share",
    mechanism="Discount older nectar returns when estimating current patch value.",
    stress="Shift the rich patch at an unknown time and vary missingness in sentinel returns.",
    recovery="Mean allocation regret over the first six intervals beginning at turnover.",
    limitation="Sentinel exploration and expected patch yields omit depletion feedback and dance dynamics.",
    parameters=dict(ticks=30, turnover=13, turnover_jitter=3, high=0.83, low=0.33,
                    foragers=8, sampling=0.86, retention=0.73, exploration=0.15),
    settings=dict(development=dict(sampling=0.95, turnover_jitter=1),
                  mechanism=dict(sampling=0.86, turnover_jitter=3),
                  stress=dict(sampling=0.62, turnover_jitter=5, high=0.73)),
)


def generate(seed, p):
    rng = Random(seed)
    rich = rng.randrange(2)
    turnover = p["turnover"] + rng.randint(-p["turnover_jitter"], p["turnover_jitter"])
    previous, signals, reward = [None, None], [], []
    for t in range(p["ticks"]):
        current = rich if t < turnover else 1 - rich
        values = [p["high"] if site == current else p["low"] for site in (0, 1)]
        reward.append(values)
        signals.append(previous)
        samples = [(rng.random(), rng.random()) for _ in values]
        previous = [int(value > sample) if received < p["sampling"] else None
                    for value, (received, sample) in zip(values, samples)]
    return dict(patch_reward=reward, turnover=turnover, sentinel_returns=signals)


def observe(world, p):
    return {"sentinel_returns": world["sentinel_returns"]}


def decide(obs, p, arm):
    retention = p["retention"] if arm == "discounted_returns" else 1
    totals = [0.0, 0.0]
    counts = [0.0, 0.0]
    shares = []
    for returns in obs["sentinel_returns"]:
        for site, load in enumerate(returns):
            totals[site] *= retention
            counts[site] *= retention
            if load is not None:
                totals[site] += load
                counts[site] += 1
        # Fixed weak prior regularizes value when sentinel returns are sparse.
        values = [(0.5 + total) / (1 + count) for total, count in zip(totals, counts)]
        if values[0] == values[1]:
            shares.append(0.5)
        else:
            shares.append(1 - p["exploration"] if values[0] > values[1] else p["exploration"])
    return {"forager_share": shares}


def score(world, decision, p):
    missed = [p["foragers"] * (max(values) - share * values[0] - (1 - share) * values[1])
              for values, share in zip(world["patch_reward"], decision["forager_share"], strict=True)]
    start = world["turnover"]
    return dict(score=mean(missed), recovery=mean(missed[start:start + 6] or missed))
