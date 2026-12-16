"""Copied recruitment evidence crossed with access and physical quorum constraints."""

from itertools import product
from random import Random
from statistics import mean

SPEC = dict(
    name="Copied recruitment and physical quorum",
    question="Does counting each founding inspection once improve correct quorum under unequal access?",
    unit="fraction of swarms with timely quorum at superior site",
    direction="max",
    baseline="packet_mean",
    proposal="origin_mean",
    latent="site_quality",
    observation="recruitment_packets",
    action="dispatch_site",
    mechanism="Group copied dances by originating inspection before estimating site quality.",
    stress="Cross copy amplification, unequal route duration and physical quorum size.",
    recovery="Mean fraction of the required superior-site quorum missing by the dispatch deadline.",
    limitation="Known origin tags and one coordinated dispatch simplify asynchronous recruitment.",
    parameters=dict(quality_gap=0.17, report_noise=0.24, founders=4, scouts=8, copies=5,
                    near=2, far=5, quorum_low=3, quorum_high=5, deadline=10, dwell=4,
                    hesitation=3),
    settings=dict(development=dict(copies=3, far=4, report_noise=0.19),
                  mechanism=dict(copies=5, far=5, report_noise=0.24),
                  stress=dict(copies=8, far=6, hesitation=5, quorum_high=6)),
)


def generate(seed, p):
    rng = Random(seed)
    good = rng.randrange(2)
    quality = [0.5 - p["quality_gap"] / 2] * 2
    quality[good] += p["quality_gap"]
    slower = rng.randrange(2)
    ratings = [[q + rng.gauss(0, p["report_noise"]) for _ in range(p["founders"])] for q in quality]
    amplified = [rng.randrange(p["founders"]) for _ in quality]
    # Scout-specific latency is matched across all route and quorum treatments.
    hesitation = [rng.randrange(p["hesitation"] + 1) for _ in range(p["scouts"])]
    conditions = []
    for copies, unequal, quorum in product((1, p["copies"]), (False, True),
                                          (p["quorum_low"], p["quorum_high"])):
        routes = [p["near"], p["near"]]
        if unequal:
            routes[slower] = p["far"]
        packets = [[{"origin": origin, "value": value}
                    for origin, value in enumerate(values)
                    for _ in range(copies if origin == amplified[site] else 1)]
                   for site, values in enumerate(ratings)]
        conditions.append(dict(recruitment_packets=packets, routes=routes, quorum=quorum))
    return dict(site_quality=quality, hesitation=hesitation, conditions=conditions)


def observe(world, p):
    return {"conditions": [{key: case[key] for key in ("recruitment_packets", "routes", "quorum")}
                           for case in world["conditions"]]}


def decide(obs, p, arm):
    sites = []
    for case in obs["conditions"]:
        values = []
        for packets in case["recruitment_packets"]:
            if arm == "origin_mean":
                evidence = list({packet["origin"]: packet["value"] for packet in packets}.values())
            else:
                evidence = [packet["value"] for packet in packets]
            values.append(mean(evidence))
        # Prefer the shorter route on a rating tie.
        sites.append(max((0, 1), key=lambda site: (values[site], -case["routes"][site])))
    return {"dispatch_site": sites}


def score(world, decision, p):
    best = max((0, 1), key=world["site_quality"].__getitem__)
    correct, shortfall = [], []
    for case, site in zip(world["conditions"], decision["dispatch_site"], strict=True):
        arrivals = [case["routes"][site] + idx // 2 + wait for idx, wait in enumerate(world["hesitation"])]
        peak = max(sum(arrival <= tick < arrival + p["dwell"] for arrival in arrivals)
                   for tick in range(p["deadline"] + 1))
        quorum = case["quorum"]
        superior_peak = peak if site == best else 0
        correct.append(superior_peak >= quorum)
        shortfall.append(max(0, quorum - superior_peak) / quorum)
    return dict(score=mean(correct), recovery=mean(shortfall))
