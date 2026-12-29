"""Replay a synthetic world with the evaluator kept off the decision branch."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def trace(key, phase="stress", seed=60000):
    # Match the historical ledger even when public_core is first on the import path.
    from vendor.gnn_execute import study

    plan, operator = study.admit(ROOT, key)
    if key != "second":
        return study.world(plan, operator, phase, seed)

    from studies.second.intervals import decisions

    parameters = plan["parameters"] | plan["settings"][phase]
    world = operator.generate(seed, parameters)
    intervals = list(decisions(world["sentinel_returns"], parameters, operator))

    # Summarize the committed shares using the historical ledger's encoding.
    arms = {}
    for arm in (operator.SPEC["baseline"], operator.SPEC["proposal"]):
        action = {"forager_share": [row["forager_share"][arm] for row in intervals]}
        digest = study.sha(study.encode(study.canonical(action)))
        arms[arm] = dict(operator.score(world, action, parameters), action=digest)
    return study.canonical(
        {"seed": seed, "inputs": intervals[-1]["inputs"], "arms": arms, "intervals": intervals}
    )


if __name__ == "__main__":
    sys.path[:0] = [str(ROOT / "vendor"), str(ROOT)]
    print(json.dumps(trace(sys.argv[1] if len(sys.argv) > 1 else "primary"), indent=2))
