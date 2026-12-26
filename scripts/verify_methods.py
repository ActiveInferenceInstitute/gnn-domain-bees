"""Verify shared methods and formal dependency hashes against methods.lock.json."""

from pathlib import Path
import sys


def main():
    root = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(root / "vendor"))
    from gnn_research.evidence import verify_package

    try:
        print(verify_package(root))
    except (OSError, ValueError) as exc:
        raise SystemExit(f"methods lock check failed: {exc}") from exc


if __name__ == "__main__":
    main()
