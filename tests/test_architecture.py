from __future__ import annotations

import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "cumcm"
SKILLS = {
    "cumcm-workflow",
    "problem-analysis",
    "model-research-selection",
    "implementation-research",
    "numerical-validation",
    "experiment-analysis",
    "paper-engineering",
}
REMOVED_SKILLS = {
    "problem-parser",
    "mechanism-analysis",
    "model-landscape",
    "algorithm-research",
    "model-algorithm-selection",
    "test-driven-modeling",
}
CASE_DIRS = {"problem", "research", "code", "results", "paper"}


class ArchitectureTests(unittest.TestCase):
    def test_plugin_manifest_and_exact_skill_set(self):
        manifest = json.loads((PLUGIN / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["name"], "cumcm")
        self.assertEqual(manifest["version"], "0.1.0")
        self.assertEqual(manifest["skills"], "./skills/")
        found = {path.parent.name for path in (PLUGIN / "skills").glob("*/SKILL.md")}
        self.assertEqual(found, SKILLS)
        self.assertTrue(REMOVED_SKILLS.isdisjoint(found))

    def test_registry_is_current(self):
        result = subprocess.run(
            [sys.executable, str(PLUGIN / "scripts" / "build-skill-index.py"), "--check"],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_single_workflow_has_human_gate_and_superpowers_dependencies(self):
        workflow_dir = ROOT / "workflow"
        self.assertEqual({path.name for path in workflow_dir.iterdir() if path.is_file()}, {"WORKFLOW.md"})
        workflow = (workflow_dir / "WORKFLOW.md").read_text(encoding="utf-8")
        self.assertIn("HUMAN GATE", workflow)
        for dependency in (
            "test-driven-development",
            "systematic-debugging",
            "verification-before-completion",
        ):
            self.assertIn(dependency, workflow)

    def test_template_is_minimal(self):
        template = ROOT / "projects" / "_template"
        found = {path.name for path in template.iterdir() if path.is_dir()}
        self.assertEqual(found, CASE_DIRS)
        status = (template / "STATUS.yaml").read_text(encoding="utf-8")
        self.assertIn("current_stage: problem-analysis", status)
        self.assertIn("human_gate:", status)

    def test_create_case(self):
        module_path = PLUGIN / "scripts" / "create-case.py"
        spec = importlib.util.spec_from_file_location("create_case", module_path)
        module = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(module)

        with tempfile.TemporaryDirectory() as temp:
            sandbox = Path(temp)
            shutil.copytree(ROOT / "projects" / "_template", sandbox / "projects" / "_template")
            created = module.create_case("smoke-case", "Smoke Case", sandbox)
            self.assertEqual({path.name for path in created.iterdir() if path.is_dir()}, CASE_DIRS)
            status = (created / "STATUS.yaml").read_text(encoding="utf-8")
            self.assertIn("case_id: smoke-case", status)
            self.assertIn('title: "Smoke Case"', status)


if __name__ == "__main__":
    unittest.main()
