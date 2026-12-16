"""Generate or check a deterministic two-site scout experiment."""

import argparse
import subprocess
import tempfile
from hashlib import sha256
from pathlib import Path

from src.gnn_swarm_choice.binding import ROOT, check_model
from src.gnn_swarm_choice.scouts import Policy
from src.gnn_swarm_choice.simulation import generate
from src.gnn_swarm_choice.sites import json_bytes, load_config


def _revision() -> dict[str, str | bool]:
    ident = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    changes = subprocess.run(
        ["git", "status", "--porcelain", "--untracked-files=no"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return {"revision": ident.stdout.strip(), "tracked_changes": bool(changes.stdout.strip())}


def _write(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        temporary = Path(stream.name)
        try:
            stream.write(data)
            stream.close()
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-model", action="store_true", help="Check the offline GNN binding")
    parser.add_argument("--config", type=Path)
    parser.add_argument("--seed", type=int)
    parser.add_argument("--policy", choices=list(Policy), default=Policy.LOCAL)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    model_sha256 = check_model()
    if args.check_model:
        print(f"Matched executable domain binding {model_sha256}")
        return
    if args.config is None or args.seed is None or args.output is None:
        parser.error("--config, --seed and --output are required for generation")
    episode = generate(load_config(args.config), args.seed, args.policy)
    metadata = _revision()
    public = episode.public | {"model_sha256": model_sha256}
    evaluator = episode.evaluator | {
        "model_sha256": model_sha256,
        "public_sha256": sha256(json_bytes(public)).hexdigest(),
    }
    output = args.output
    truth_output = output.with_name(f"{output.stem}.evaluator.json")
    _write(truth_output, json_bytes(evaluator | {"execution": metadata}))
    _write(output, json_bytes(public | {"execution": metadata}))
    print(f"Wrote {output} and {truth_output}")


if __name__ == "__main__":
    main()
