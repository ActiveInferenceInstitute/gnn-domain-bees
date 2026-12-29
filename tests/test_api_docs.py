"""Keep the checkout API guide aligned with local code, without importing optional backends."""

import ast
import doctest
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
API = ROOT / "docs/api"
GUIDES = {
    "simulator.md": [
        "src/gnn_swarm_choice/sites.py",
        "src/gnn_swarm_choice/scouts.py",
        "src/gnn_swarm_choice/quorum.py",
        "src/gnn_swarm_choice/simulation.py",
        "src/gnn_swarm_choice/binding.py",
        "tests/independent_scorer.py",
        "tests/seeded_trace.py",
    ],
    "studies.md": [
        "examples/trace.py",
        "studies/second/intervals.py",
        *[
            f"studies/{key}/{module}.py"
            for key in ("primary", "second")
            for module in ("operators", "validation", "jax_policy")
        ],
    ],
    "controls.md": [
        "reference.py",
        "scripts/generative.py",
        "scripts/paper_data.py",
        "scripts/robustness.py",
        "scripts/model_study.py",
        "scripts/extension.py",
        "scripts/domain_check.py",
        "exploratory/sensitivity.py",
    ],
}


def signatures(path):
    """Compare call syntax, retaining defaults, variadic and keyword-only parameters."""
    for node in ast.parse(path.read_text(encoding="utf-8")).body:
        if not isinstance(node, ast.FunctionDef):
            continue
        if node.name.startswith("_") or node.name == "main":
            continue
        # Only the study runner is part of the exploratory script's API.
        if path.name == "sensitivity.py" and node.name != "run":
            continue
        for arg in ast.walk(node.args):
            if isinstance(arg, ast.arg):
                arg.annotation = None
        yield f"{node.name}({ast.unparse(node.args)})"


class ApiDocs(unittest.TestCase):
    def test_navigation(self):
        self.assertIn("](api/README.md)", (ROOT / "docs/README.md").read_text(encoding="utf-8"))
        index = (API / "README.md").read_text(encoding="utf-8")
        for name in (*GUIDES, "cli.md", "second.md"):
            self.assertIn(f"]({name})", index)
        for page in API.glob("*.md"):
            for link in re.findall(r"\]\(([^)#]+)", page.read_text(encoding="utf-8")):
                if "://" not in link:
                    with self.subTest(page=page.name, link=link):
                        target = (page.parent / link).resolve()
                        self.assertTrue(target.is_relative_to(ROOT) and target.is_file())

    def test_first_party_signatures(self):
        for name, sources in GUIDES.items():
            with self.subTest(page=name):
                text = (API / name).read_text(encoding="utf-8")
                expected = set()
                for source in sources:
                    self.assertIn(f"](../../{source})", text)
                    expected.update(signatures(ROOT / source))
                documented = set(re.findall(r"`([a-z]\w*\([^()`\n]*\))`", text))
                self.assertEqual(documented, expected)

    def test_contract_names(self):
        from src.gnn_swarm_choice import scouts, simulation, sites
        from studies.primary import operators as primary
        from studies.second import operators as second

        simulator = (API / "simulator.md").read_text(encoding="utf-8")
        schemas = (sites.CONFIG_SCHEMA, simulation.PUBLIC_SCHEMA, simulation.EVALUATOR_SCHEMA)
        for value in (*schemas, *scouts.Policy, *scouts.Action):
            self.assertIn(f"`{value}`", simulator)
        studies = (API / "studies.md").read_text(encoding="utf-8")
        for operator in (primary, second):
            for key in ("baseline", "proposal", "latent", "observation", "action"):
                self.assertIn(f"`{operator.SPEC[key]}`", studies)

    def test_command_names(self):
        text = (API / "cli.md").read_text(encoding="utf-8")
        shell = (ROOT / "run.sh").read_text(encoding="utf-8")
        cases = re.findall(r"^\s*([a-z|]+)\)", shell, re.MULTILINE)
        self.assertIn("check", cases)
        for case in cases:
            for verb in case.split("|"):
                self.assertIn(f"`{verb}`", text)
        experiment = ast.parse((ROOT / "experiment.py").read_text(encoding="utf-8"))
        for node in ast.walk(experiment):
            if isinstance(node, ast.Call) and getattr(node.func, "attr", None) == "add_argument":
                self.assertIn(f"`{node.args[0].value}`", text)

    def test_examples(self):
        for name in GUIDES:
            with self.subTest(page=name):
                result = doctest.testfile(
                    str(API / name),
                    module_relative=False,
                    encoding="utf-8",
                    report=False,
                    verbose=False,
                )
                self.assertGreater(result.attempted, 0)
                self.assertEqual(result.failed, 0)
