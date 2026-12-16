"""Primary-study decision policies. Only the GNN observation branch reaches these kernels."""

from itertools import product

import jax

from jax import lax

import jax.numpy as jnp

import numpy as np

jax.config.update("jax_enable_x64", True)

def _batch(fn, *values):
    arrays = jax.jit(jax.vmap(fn))(*(jnp.asarray(v) for v in values))
    return jax.tree.map(lambda v: np.asarray(v).tolist(), arrays)

def bees(rows, p, proposed):
    # Keep the first packet of each origin under the no-copy policy. Repeats
    # have exactly the same value under the declared generator.
    n = p["founders"] + p["copies"] - 1
    values = np.zeros((len(rows), len(rows[0]["conditions"]), 2, n))
    valid = np.zeros_like(values, dtype=bool)
    routes = []
    for i, obs in enumerate(rows):
        routes.append([c["routes"] for c in obs["conditions"]])
        for c, case in enumerate(obs["conditions"]):
            for k, site in enumerate(case["recruitment_packets"]):
                seen = {}
                for j, packet in enumerate(site):
                    source, v = packet["origin"], packet["value"]
                    if source in seen and seen[source] != v:
                        raise ValueError("conflicting copied report")
                    values[i, c, k, j] = v
                    valid[i, c, k, j] = not proposed or source not in seen
                    seen[source] = v

    def choose(x, mask, route):
        ratings = jnp.where(mask, x, 0).sum(-1) / mask.sum(-1)
        tie = ratings[:, 0] == ratings[:, 1]
        return jnp.where(tie, route[:, 0] > route[:, 1], ratings[:, 1] > ratings[:, 0]).astype(
            jnp.int64
        )

    return [{"dispatch_site": x} for x in _batch(choose, values, valid, routes)]

KERNELS = {"bees": bees}
