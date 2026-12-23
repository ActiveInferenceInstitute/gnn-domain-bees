"""Keep historical evidence and verify the preprint metadata at release."""

from pathlib import Path
import hashlib
import json
import re
import struct
import sys
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "vendor"), str(ROOT / "packages"), str(ROOT)]
from gnn_research import test_publication as previous
from scripts.number_equations import prepare


class PublicationTests(previous.PublicationTests):
    def test_unreleased_author_metadata(self):
        """Compare the historical reservation with the final DOI and byline."""
        r = json.loads((ROOT / "docs/manuscript/reservation.json").read_bytes())
        self.assertFalse(r["submitted"])
        self.assertEqual(r["file_count"], 0)
        self.assertEqual(
            r["title"], json.loads((ROOT / "evidence/pilot.json").read_bytes())["title"]
        )
        self.assertEqual(r["doi"], "10.5281/zenodo." + str(r["deposition_id"]))
        self.assertEqual(
            r["doi"], json.loads((ROOT / "publication.json").read_bytes())["doi"]
        )
        text = (ROOT / "docs/manuscript/config.yaml").read_text()
        for line in [
            "email: daniel@activeinference.institute",
            "orcid: 0000-0001-6232-9096",
            "release_status: published",
            "doi: " + r["doi"],
        ]:
            self.assertIn(line, text)
        self.assertNotIn("(reserved)", text)
        self.assertNotIn("doi_status:", text)

    def test_citation(self):
        project = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]
        x = json.loads((ROOT / "publication.json").read_bytes())
        self.assertEqual(project["version"], x["version"])
        for key in ["doi", "version", "title"]:
            self.assertIn(x[key], (ROOT / "CITATION.cff").read_text())
        self.assertEqual(
            (ROOT / "README.md").read_text().splitlines()[0], "# " + x["title"]
        )

    def test_sensitivity_bindings(self):
        data = json.loads((ROOT / "data/measurements.json").read_bytes())
        self.assertIn("exploratory/margins.json", data["exploratory_sources"])
        for k, v in data["exploratory_sources"].items():
            self.assertEqual(
                hashlib.sha256((ROOT / k).read_bytes()).hexdigest(), v["sha256"]
            )
            self.assertEqual(json.loads((ROOT / k).read_bytes()), v["data"])
        if (ROOT / "domain.json").exists():
            for k in ("primary", "second"):
                x = json.loads((ROOT / "exploratory" / (k + ".json")).read_bytes())
                old = json.loads(
                    (ROOT / "evidence" / ("public-" + k + ".json")).read_bytes()
                )
                self.assertEqual(x["labels"], old["labels"])
                self.assertTrue(x["exploratory"])
                self.assertFalse(x["smoke"])
                self.assertEqual(x["n"], 512)
                self.assertEqual(len(x["levels"]) * 2, len(x["cells"]))
                for i, name in ((0, "stress"), (len(x["levels"]) - 1, "restored")):
                    self.assertEqual(
                        x["cells"][i]["gain"], old["phases"][name]["summary"]["gain"]
                    )

    def test_component_bindings(self):
        for p, h in json.loads((ROOT / "publication.json").read_bytes())[
            "components"
        ].items():
            self.assertEqual(hashlib.sha256((ROOT / p).read_bytes()).hexdigest(), h, p)

    def test_formal_and_equation_inventory(self):
        chapters = sorted((ROOT / "docs/manuscript").glob("0*.md"))
        body = "\n".join(path.read_text(encoding="utf-8") for path in chapters)
        formal = []
        for opening in re.findall(r"^:::\s*\{([^}]*)\}", body, re.M):
            classes = set(re.findall(r"\.([A-Za-z]+)", opening))
            if not classes & {
                "definition", "proposition", "theorem", "lemma", "corollary",
                "remark", "axiom", "claim", "example",
            }:
                continue
            formal.extend(
                re.findall(
                    r"#((?:def|prop|thm|lem|cor|rem|ax|claim|ex):[\w-]+)", opening
                )
            )
        self.assertEqual(len(formal), len(set(formal)))
        self.assertEqual(
            set(formal),
            {
                "def:effective-endorsement",
                "def:occupancy-stopping",
                "prop:swarm-v2-batch",
                "prop:quorum-prefix",
                "prop:threshold-decision-boundary",
                "prop:batch-order",
                "prop:regret-shift",
                "ex:quorum-winner-switch",
            },
        )
        for label in formal:
            self.assertRegex(body, r"\[@" + re.escape(label) + r"\]")
        self.assertNotRegex(
            body, r"\b(?:Definition|Proposition|Theorem|Lemma|Corollary|Example|Remark|Axiom|Claim)\s+\d+\b"
        )
        labels = prepare()
        self.assertEqual(len(labels), 17)
        self.assertIn("regret", labels)
        for key in labels:
            self.assertRegex(body, r"\[@eq:" + re.escape(key) + r"\]")
        table_ids = re.findall(r"\{#(tbl:[\w-]+)\}", body)
        table_refs = set(re.findall(r"@(tbl:[\w-]+)", body))
        self.assertEqual(len(table_ids), len(set(table_ids)))
        self.assertTrue(table_ids)
        self.assertFalse(table_refs - set(table_ids), table_refs - set(table_ids))
        self.assertFalse(set(table_ids) - table_refs)
        registry = json.loads(
            (ROOT / "docs/manuscript/figures/figure_registry.json").read_bytes()
        )["figures"]
        for row in registry:
            self.assertRegex(body, r"\[@" + re.escape(row["label"]) + r"\]")

    def test_figure_and_cover_metadata(self):
        registry = json.loads(
            (ROOT / "docs/manuscript/figures/figure_registry.json").read_bytes()
        )["figures"]
        self.assertEqual(len(registry), 10)
        expected = [f"fig:panel{i}" for i in range(1, 8)] + [
            "fig:paired",
            "fig:design",
            "fig:evidence-forest",
        ]
        self.assertEqual({r["label"] for r in registry}, set(expected))
        for row in registry:
            path = ROOT / "docs/manuscript/figures" / row["filename"]
            png = path.read_bytes()
            self.assertEqual(png[:8], b"\x89PNG\r\n\x1a\n")
            width, height = struct.unpack(">II", png[16:24])
            self.assertGreaterEqual(width, 1800, row["filename"])
            self.assertGreaterEqual(height, 650, row["filename"])
            self.assertEqual(png[25], 2, f"{row['filename']} must be RGB")
            self.assertTrue(row["caption"].strip())
            self.assertTrue(row["metadata"]["alt_text"].strip())
            self.assertNotIn("placeholder", json.dumps(row).lower())
        cover = (ROOT / "docs/manuscript/figures/cover.png").read_bytes()
        width, height = struct.unpack(">II", cover[16:24])
        self.assertGreaterEqual(width, 1800)
        self.assertGreaterEqual(height, 650)
        self.assertEqual(cover[25], 2)
        publication = json.loads((ROOT / "publication.json").read_bytes())
        config = (ROOT / "docs/manuscript/config.yaml").read_text()
        self.assertTrue(publication["heading"].strip())
        self.assertTrue(publication["alt"].strip())
        self.assertIn(publication["alt"], config)
        self.assertIn("title: " + publication["title"], config)

    def test_offline_receipt_pages(self):
        self.assertIn('"pages": pages', (ROOT / "scripts/offline.py").read_text())
        receipt_path = ROOT / "paper/receipt.json"
        if not receipt_path.is_file():
            self.skipTest("No committed offline receipt")
        receipt = json.loads(receipt_path.read_bytes())
        if "pages" not in receipt:
            self.skipTest("Committed receipt predates page-count field")
        self.assertIsInstance(receipt["pages"], int)
        self.assertGreater(receipt["pages"], 10)
        self.assertLessEqual(receipt["pages"], 200)

    def test_verified_new_references(self):
        bib = (ROOT / "docs/manuscript/references.bib").read_text()
        expected = {
            "seeley1999group": "10.1007/s002650050536",
            "sumpter2009quorum": "10.1098/rstb.2008.0204",
            "riley2005flight": "10.1038/nature03526",
            "biesmeijer2005use": "10.1007/s00265-005-0019-6",
            "donaldson2012habitat": "10.1007/s00265-011-1306-z",
            "pais2013mechanism": "10.1371/journal.pone.0073216",
            "conradt2003group": "10.1038/nature01294",
        }
        for key, doi in expected.items():
            self.assertIn("@" + "article{" + key + ",", bib)
            self.assertIn("doi = {" + doi + "}", bib)


if __name__ == "__main__":
    unittest.main()
