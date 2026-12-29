"""Decision-time views for the synthetic second study, separate from frozen replay."""

from gnn_execute.study import encode, sha


def decisions(returns, parameters, operator):
    """Yield both shares and the digest of their shared observation at each deadline."""
    arms = (operator.SPEC["baseline"], operator.SPEC["proposal"])
    settings = {key: parameters[key] for key in ("retention", "exploration")}
    history = []
    # Both generators already place the sample from t - 1 in row t.
    for tick, pair in zip(range(parameters["ticks"]), returns, strict=True):
        pair = tuple(pair)
        if len(pair) != 2 or (tick == 0 and pair != (None, None)):
            raise ValueError("expected two sentinel returns per tick, both missing at tick zero")
        history.append(pair)
        observation = {"sentinel_returns": tuple(history)}
        inputs = sha(encode(observation))
        shares = {}
        for arm in arms:
            # Replay only the released prefix. Never revise an earlier allocation.
            action = operator.decide(observation.copy(), settings.copy(), arm)
            shares[arm] = action["forager_share"][-1]
        yield {"tick": tick, "sentinel_returns": pair, "inputs": inputs, "forager_share": shares}
