import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_readme as br  # noqa: E402


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))

    def test_catalog_is_valid(self):
        br.validate(self.data)

    def test_names_are_repo_safe(self):
        for t in self.data["tools"]:
            self.assertRegex(t["name"], r"^[a-z0-9][a-z0-9-]*$")

    def test_every_project_has_tools(self):
        for p in self.data["projects"]:
            self.assertTrue(any(t["project"] == p["id"] for t in self.data["tools"]), p["id"])

    def test_duplicate_rejected(self):
        bad = copy.deepcopy(self.data)
        bad["tools"].append(copy.deepcopy(bad["tools"][0]))
        with self.assertRaises(br.CatalogError):
            br.validate(bad)

    def test_unknown_project_rejected(self):
        bad = copy.deepcopy(self.data)
        bad["tools"][0]["project"] = "nope"
        with self.assertRaises(br.CatalogError):
            br.validate(bad)

    def test_unknown_stage_rejected(self):
        bad = copy.deepcopy(self.data)
        bad["tools"][0]["stage"] = "Nope"
        with self.assertRaises(br.CatalogError):
            br.validate(bad)

    def test_empty_summary_rejected(self):
        bad = copy.deepcopy(self.data)
        bad["tools"][0]["summary"] = "  "
        with self.assertRaises(br.CatalogError):
            br.validate(bad)

    def test_no_em_dashes(self):
        text = (ROOT / "catalog.json").read_text(encoding="utf-8") + (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertNotIn("\u2014", text)


class RenderTests(unittest.TestCase):
    def setUp(self):
        self.data = br.load_catalog()

    def test_every_tool_linked_in_catalog(self):
        out = br.render_catalog(self.data)
        for t in self.data["tools"]:
            self.assertIn(f"https://github.com/{self.data['owner']}/{t['name']})", out)

    def test_every_tool_in_stage_matrix(self):
        out = br.render_stages(self.data)
        for t in self.data["tools"]:
            self.assertIn(f"`{t['name']}`", out)

    def test_counts_total(self):
        self.assertIn(f"**{len(self.data['tools'])} open-source tools**", br.render_counts(self.data))

    def test_build_is_idempotent(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        once = br.build(text, self.data)
        self.assertEqual(once, br.build(once, self.data))

    def test_readme_is_current(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertEqual(text, br.build(text, self.data), "run scripts/build_readme.py")

    def test_missing_marker_raises(self):
        with self.assertRaises(br.CatalogError):
            br.build("# no markers here\n", self.data)


if __name__ == "__main__":
    unittest.main()
