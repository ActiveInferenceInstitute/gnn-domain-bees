"""Independent inspection draws and event-based physical quorum."""
from collections import Counter
from random import Random
from statistics import fmean


def generate(seed, p):
    paths = Random(f"access/{seed}")
    ratings = Random(f"value/{seed}")
    better, distant = paths.getrandbits(1), paths.getrandbits(1)
    value = [.5 + (int(i == better) - .5) * p["quality_gap"] for i in range(2)]
    founding = [[ratings.normalvariate(v, p["report_noise"]) for _ in range(p["founders"])] for v in value]
    copied = [paths.randrange(len(site)) for site in founding]
    cells = []
    for mask in range(8):
        packets = []
        for site, sample in enumerate(founding):
            messages = [dict(origin=i, value=x) for i, x in enumerate(sample)]
            if mask & 4:
                messages.extend(dict(messages[copied[site]]) for _ in range(p["copies"] - 1))
                messages.sort(key=lambda m: m["origin"])
            packets.append(messages)
        route = [p["near"]] * 2
        if mask & 2:
            route[distant] = p["far"]
        cells.append(dict(routes=route, quorum=p["quorum_high" if mask & 1 else "quorum_low"],
                          recruitment_packets=packets))
    return dict(site_quality=value, conditions=cells,
                hesitation=paths.choices(range(1 + p["hesitation"]), k=p["scouts"]))


def score(world, decision, p):
    correct, misses, shortfall = [], [], []
    for case, site in zip(world["conditions"], decision["dispatch_site"], strict=True):
        if site not in (0, 1):
            raise ValueError("unknown site")
        events = Counter()
        for scout, pause in enumerate(world["hesitation"]):
            arrival = pause + (scout >> 1) + case["routes"][site]
            events[arrival] += 1
            events[arrival + p["dwell"]] -= 1
        now = peak = 0
        for t in sorted(events):
            if t > p["deadline"]:
                break
            now += events[t]
            peak = max(peak, now)
        superior = site == int(world["site_quality"][1] > world["site_quality"][0])
        correct.append(superior and peak >= case["quorum"])
        misses.append(superior and peak < case["quorum"])
        shortfall.append(1 - min(1, int(superior) * peak / case["quorum"]))
    return dict(score=fmean(correct), recovery=fmean(shortfall), access_failures=fmean(misses))


def diagnostics(op):
    out = {}
    for copies in (1, 5, 8):
        p = op.SPEC["parameters"] | dict(copies=copies)
        flips = []
        for seed in range(10000, 10032):
            w = generate(seed, p)
            obs = op.observe(w, p)
            a, b = [op.decide(obs, p, op.SPEC[k])["dispatch_site"] for k in ("baseline", "proposal")]
            if b[:4] != b[4:] or a[:4] != b[:4]:
                raise ArithmeticError("lineage or no-copy control failed")
            flips.append(a[0] != a[4])
        out[f"dispatch_flip_copies{copies}"] = fmean(flips)
    return out
