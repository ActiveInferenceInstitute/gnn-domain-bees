"""Compatibility entry point for gnn_research.test_edition plus upgraded figure inventory."""

from pathlib import Path
import json
import sys
import unittest

base = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(base / "vendor"), str(base)]
from gnn_research import test_edition as _previous  # noqa: E402

PAPER = base / "docs/manuscript"


class ManuscriptTests(_previous.ManuscriptTests):
    def test_publication_inputs(self):
        pilot = json.loads((base / "evidence/pilot.json").read_text())
        rows = json.loads((PAPER / "figures/figure_registry.json").read_text())["figures"]
        expected = [f"fig:panel{i}" for i in range(1, 8)] + [
            "fig:paired",
            "fig:design",
            "fig:evidence-forest",
        ]
        labels = [row["label"] for row in rows]
        self.assertEqual(set(labels), set(expected))
        self.assertEqual(len(labels), len(set(labels)))
        self.assertEqual(len(pilot["panels"]), 4)
        manuscript = "\n".join(
            path.read_text() for path in sorted(PAPER.glob("0*.md"))
        )
        for row in rows:
            path = PAPER / "figures" / row["filename"]
            self.assertTrue(path.is_file(), row["filename"])
            self.assertGreater(path.stat().st_size, 3000)
            self.assertEqual(row["generated_by"], "scripts/illustrate.py")
            self.assertTrue(row["caption"].strip())
            self.assertTrue(row["metadata"]["alt_text"].strip())
            self.assertNotIn("placeholder", row["caption"].lower())
            self.assertNotIn("placeholder", row["metadata"]["alt_text"].lower())
            self.assertIn(row["label"], manuscript)
            self.assertIn(row["caption"], manuscript)
            self.assertIn(row["metadata"]["alt_text"], manuscript)
        cover = PAPER / "figures/cover.png"
        self.assertTrue(cover.is_file())
        self.assertGreater(cover.stat().st_size, 10000)

        by_label = {row["label"]: row for row in rows}
        first = by_label["fig:panel1"]
        for value in pilot["panels"][0]["values"]:
            self.assertIn(f"{value:.2f}", first["caption"])
        self.assertIn("7", by_label["fig:panel2"]["caption"])
        self.assertIn("2", by_label["fig:panel2"]["caption"])
        for text in ("36", "26", "38", "28"):
            self.assertIn(text, by_label["fig:panel4"]["caption"])
        held = json.loads((base / "evidence/generative.json").read_text())["phases"]["heldout"]
        self.assertIn(f"{held['scores']['provenance']['mean']:.3f}", by_label["fig:panel7"]["caption"])
        self.assertIn(f"{held['scores']['anonymous']['mean']:.3f}", by_label["fig:panel7"]["caption"])
        self.assertIn(f"{held['contrast']['mean']:.4f}", by_label["fig:panel7"]["caption"])


if __name__ == "__main__":
    unittest.main()
