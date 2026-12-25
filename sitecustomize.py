"""Guard repository commands with the supported Python range and methods lock.

The preregistered round pins ``run.sh`` and ``round.lock.json`` in its protocol
inputs, so the checks cannot live in those entry points without changing the
frozen registration. ``run.sh`` places this checkout on ``PYTHONPATH``, which
loads this module for every repository command, including ``round verify``.
"""

import os
from pathlib import Path
import sys


def _fail(message):
    sys.stderr.write(message + "\n")
    sys.stderr.flush()
    os._exit(1)


def _check_version():
    if not ((3, 14) <= sys.version_info[:2] < (3, 16)):
        _fail("Use Python 3.14 or 3.15")


def _check_methods():
    root = Path(__file__).resolve().parent
    if not (root / "methods.lock.json").is_file():
        return
    try:
        from gnn_research.evidence import verify_package
    except ImportError:
        return
    try:
        verify_package(root)
    except Exception as exc:
        _fail(f"shared methods lock check failed: {exc}")


_check_version()
_check_methods()
