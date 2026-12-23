"""Compatibility entry point for gnn_research.test_integration with upgraded figure inventory."""

from pathlib import Path
import json
import struct
import sys
import unittest

base = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(base / "vendor"), str(base)]
from gnn_research import test_integration as _previous  # noqa: E402


class PublicationIntegration(_previous.PublicationIntegration):
    def test_all_registered_images(self):
        figures = sorted((base / "docs/manuscript/figures").glob("*.png"))
        registry = json.loads(
            (base / "docs/manuscript/figures/figure_registry.json").read_text()
        )["figures"]
        self.assertEqual(len(figures), len(registry) + 1)  # registered figures plus cover
        self.assertEqual(len(figures), 11)
        names = {path.name for path in figures}
        for row in registry:
            self.assertIn(row["filename"], names)
        for path in figures:
            png = path.read_bytes()
            self.assertEqual(png[:8], b"\x89PNG\r\n\x1a\n")
            width, height = struct.unpack(">II", png[16:24])
            color_type = png[25]
            self.assertGreaterEqual(width, 1800, path.name)
            self.assertGreaterEqual(height, 650, path.name)
            self.assertEqual(color_type, 2, f"{path.name} must be RGB")


if __name__ == "__main__":
    unittest.main()
