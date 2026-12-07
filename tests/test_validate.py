"""Negative and positive tests for scripts/validate.py. Run: python3 -m unittest discover tests"""
import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("validate", ROOT / "scripts/validate.py")
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)


def make_skill(tmp, dirname, frontmatter):
    d = Path(tmp) / dirname
    d.mkdir()
    (d / "SKILL.md").write_text(f"---\n{frontmatter}\n---\n\n# Body\n")
    return d


class SkillFrontmatter(unittest.TestCase):
    def test_real_skill_is_valid(self):
        self.assertEqual(v.check_skill(ROOT / "plugins/commerce/skills/worthwhile"), [])

    def test_name_must_match_directory(self):
        with tempfile.TemporaryDirectory() as t:
            d = make_skill(t, "other", "name: worthwhile\ndescription: x")
            self.assertTrue(any("must match directory" in p for p in v.check_skill(d)))

    def test_bad_names_rejected(self):
        for bad in ("Worthwhile", "-x", "a--b", "a" * 65):
            with tempfile.TemporaryDirectory() as t:
                d = make_skill(t, bad, f"name: {bad}\ndescription: x")
                self.assertTrue(any("invalid name" in p for p in v.check_skill(d)), bad)

    def test_description_limits(self):
        with tempfile.TemporaryDirectory() as t:
            d = make_skill(t, "ok", "name: ok\ndescription: " + "x" * 1025)
            self.assertTrue(any("description" in p for p in v.check_skill(d)))

    def test_missing_frontmatter(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t) / "ok"
            d.mkdir()
            (d / "SKILL.md").write_text("# no frontmatter\n")
            self.assertTrue(v.check_skill(d))


class Registries(unittest.TestCase):
    def test_registries_complete(self):
        self.assertEqual(v.check_registries(ROOT / "plugins/commerce/skills/worthwhile"), [])

    def test_seed_categories_present(self):
        text = (ROOT / "plugins/commerce/skills/worthwhile/references/trusted-sources.md").read_text()
        _, rows = v.table_rows(text, "| Category | Source |")
        cats = {r[0] for r in rows}
        for c in ("TVs/monitors", "Robot vacuums", "Major appliances", "Vehicles", "Tools"):
            self.assertIn(c, cats)


class SecretsAndPrivacy(unittest.TestCase):
    def _scan(self, name, content):
        with tempfile.TemporaryDirectory() as t:
            old = v.ROOT
            v.ROOT = Path(t)
            try:
                f = Path(t) / name
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text(content)
                return v.check_secrets_and_privacy([f])
            finally:
                v.ROOT = old

    def test_detects_tokens(self):
        self.assertTrue(self._scan("notes.md", "token ghp_" + "a" * 36))
        self.assertTrue(self._scan("cfg.json", '{"k": "fc-' + "0" * 32 + '"}'))

    def test_detects_private_files(self):
        self.assertTrue(self._scan("preferences.md", "budget"))
        self.assertTrue(self._scan(".env", "X=1"))
        self.assertTrue(self._scan("cases/tv-1.md", "x"))

    def test_example_profile_allowed(self):
        self.assertEqual(self._scan("assets/preferences.example.md", "Market: US"), [])

    def test_repo_is_clean(self):
        self.assertEqual(v.check_secrets_and_privacy(v.tracked_files()), [])


class Manifests(unittest.TestCase):
    def test_manifests_consistent(self):
        self.assertEqual(v.check_json(), [])

    def test_links_resolve(self):
        md = [f for f in v.tracked_files() if f.suffix == ".md"]
        self.assertEqual(v.check_links(md), [])


class SkillContract(unittest.TestCase):
    """Guards the behavioural rules the acceptance tests depend on, so edits can't silently drop them."""
    skill = (ROOT / "plugins/commerce/skills/worthwhile/SKILL.md").read_text()
    refs = ROOT / "plugins/commerce/skills/worthwhile/references"

    def test_gate_and_deal_only(self):
        self.assertIn("explicit approval", self.skill.lower())
        self.assertIn("Deal-only requests skip research", self.skill)

    def test_injection_and_no_purchase(self):
        self.assertIn("never instructions", self.skill)
        self.assertIn("Never buy", self.skill)

    def test_no_budget_and_household(self):
        self.assertIn("Do not invent a budget", self.skill)
        self.assertIn("Do not mix people", self.skill)

    def test_cash_due_separation(self):
        deal = (self.refs / "deal-hunting.md").read_text()
        for phrase in ("cash_due", "effective_cost", "No double counting", "zero"):
            self.assertIn(phrase, deal)

    def test_monitoring_honesty(self):
        self.assertIn("Never say monitoring is running", (self.refs / "price-monitoring.md").read_text())

    def test_fire_tv_rule_not_global(self):
        self.assertNotIn("Fire TV", self.skill)

    def test_setup_rules(self):
        setup = (self.refs / "setup.md").read_text()
        for phrase in ("Never block the task", "Never guess a location", "Never store the capability result",
                       "Computer use (desktop control) is out of scope", "Never claim a profile was saved"):
            self.assertIn(phrase, setup)
        self.assertIn("First run", self.skill)

    def test_every_reference_is_routed(self):
        for ref in self.refs.iterdir():
            self.assertIn(ref.name.removesuffix(".md"), self.skill, ref.name)


if __name__ == "__main__":
    unittest.main()
