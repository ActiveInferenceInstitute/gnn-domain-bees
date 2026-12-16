"""Patch-level potential observations and a direct discounted-history diagnostic."""
from math import fsum
from random import Random
from statistics import fmean


def generate(seed, p):
    clock = Random(f"patch/{seed}")
    j = p["turnover_jitter"]
    t = clock.randrange(p["turnover"] - j, p["turnover"] + j + 1)
    pair = [p["low"], p["high"]]
    if clock.getrandbits(1):
        pair.reverse()
    path = [pair.copy() if i < t else pair[::-1] for i in range(p["ticks"])]
    obs = [[None, None] for _ in path]
    for site in range(2):
        draw, seen = (Random(f"{s}/{site}/{seed}") for s in ("load", "seen"))
        for k, row in enumerate(path[:-1], start=1):
            load = int(draw.random() < row[site])
            if seen.random() < p["sampling"]:
                obs[k][site] = load
    return dict(sentinel_returns=obs, turnover=t, patch_reward=path)


def score(world, decision, p):
    regrets = []
    for x, (a, b) in zip(decision["forager_share"], world["patch_reward"], strict=True):
        if not 0 <= x <= 1:
            raise ValueError("bad share")
        regrets.append(p["foragers"] * abs(a - b) * (x if b > a else 1 - x))
    t = world["turnover"]
    return dict(score=fmean(regrets), recovery=fmean(regrets[t:t + 6] or regrets),
                first_interval=regrets[t] if 0 <= t < len(regrets) else 0)


def diagnostics(op):
    out = {}
    for rate in (0., .62, 1.):
        p = op.SPEC["parameters"] | dict(sampling=rate, turnover_jitter=0)
        gains = []
        for seed in range(10000, 10032):
            w = generate(seed, p)
            obs = op.observe(w, p)
            scores = []
            for arm, retention in (("baseline", 1.), ("proposal", p["retention"])):
                d = op.decide(obs, p, op.SPEC[arm])
                for t, choice in enumerate(d["forager_share"]):
                    estimates = []
                    for site in range(2):
                        terms = [(retention**(t-i), signal[site])
                                 for i, signal in enumerate(w["sentinel_returns"][:t+1])
                                 if signal[site] is not None]
                        estimates.append((.5 + fsum(x*y for x,y in terms))/(1+fsum(x for x,_ in terms)))
                    diff = estimates[0] - estimates[1]
                    if abs(diff) > 1e-12 and ((choice - .5) * diff <= 0):
                        raise ArithmeticError("direct discounted sum disagrees")
                scores.append(score(w, d, p)["recovery"])
            gains.append(scores[0] - scores[1])
        out[f"recovery_gain_sampling{round(rate*100)}"] = fmean(gains)
    return out
