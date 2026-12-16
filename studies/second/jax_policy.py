"""Pure, batched JAX policies. Kernels consume only observations and disclosed parameters."""

from itertools import product

import jax

import jax.numpy as jnp

from jax import lax

jax.config.update("jax_enable_x64", True)

def as_float(x):
    return jnp.asarray(x, dtype=jnp.float64)

def batched(fn, *inputs):
    """Map observations over the seed axis, holding policy settings fixed."""
    values = jax.jit(jax.vmap(fn))(*inputs)
    return jax.device_get(values).tolist()

def bees(rows, p, proposed):
    x = as_float(
        [[[(-1 if n is None else n) for n in loads] for loads in o["sentinel_returns"]] for o in rows]
    )
    retention = p["retention"] if proposed else 1.0
    explore = p["exploration"]

    def policy(loads):
        def tick(state, sample):
            totals, counts = state
            totals = retention * totals + jnp.maximum(sample, 0)
            counts = retention * counts + (sample >= 0)
            a, b = (0.5 + totals) / (1 + counts)
            share = jnp.where(a == b, 0.5, jnp.where(a > b, 1.0 - explore, explore))
            return (totals, counts), share

        return lax.scan(tick, (jnp.zeros(2), jnp.zeros(2)), loads)[1]

    return [{"forager_share": x} for x in batched(policy, x)]

KERNELS = {"bees": bees}
