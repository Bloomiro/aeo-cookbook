"""Check links, the recipe list, the run sheet, the test prompts, the page check and the scorecard. Run from the repository root.

Raise "version" in .claude-plugin/plugin.json with each release so plugin users get the update.
"""
import csv
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "aeo-cookbook"
GUIDES = {"full-audit.md", "developer-tools.md", "measurement.md", "platforms.md", "bloomiro.md", "structured-data.md",
          "collect-answers.md", "draft-fixes.md"}
PAGES = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts]


def anchors(path):
    titles = re.findall(r"^#+ (.+)$", path.read_text(encoding="utf-8"), re.M)
    return {re.sub(r"[^\w\- ]", "", t.lower()).replace(" ", "-") for t in titles}


class Cookbook(unittest.TestCase):
    def test_links_and_anchors(self):
        for page in PAGES:
            for link in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
                if link.startswith("https://"):
                    continue
                name, _, anchor = link.partition("#")
                target = (page.parent / name).resolve() if name else page
                self.assertTrue(target.exists(), (page.name, link))
                if anchor:
                    self.assertIn(anchor, anchors(target), (page.name, link))

    def test_skill_stands_alone(self):
        for page in SKILL.rglob("*.md"):
            for link in re.findall(r"\]\(([^)#]+)", page.read_text(encoding="utf-8")):
                if not link.startswith("https://"):
                    self.assertTrue((page.parent / link).resolve().is_relative_to(SKILL), (page.name, link))

    def test_recipes_are_listed_once_with_matching_titles(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        listed = re.findall(r"^- \d\d · \[(.+?)\]\(skills/aeo-cookbook/references/(.+?)\)$", readme, re.M)
        files = {p.name for p in (SKILL / "references").glob("*.md")} - GUIDES
        self.assertEqual(sorted(name for _, name in listed), sorted(files))
        self.assertIn(f"{len(files)} practical recipes", readme)
        for title, name in listed:
            text = (SKILL / "references" / name).read_text(encoding="utf-8")
            self.assertTrue(text.startswith(f"# {title}\n"), name)
            self.assertIn(f"| [{title}](references/{name}) |", skill)
            self.assertIn("## Example", text)
            self.assertIn("## Ask your agent", text)

    def test_full_audit_handoff(self):
        guide = (SKILL / "references/full-audit.md").read_text()
        with (SKILL / "assets/questions.csv").open(newline="") as stream:
            fields = next(csv.reader(stream))
        self.assertEqual(fields, "question_id question requirement wording pair assistant market language status run_id".split())
        for target in ("questions.csv", "runs.csv", "developer-tools.md", "recheck.md", "report.md",
                       "everyday-words.md", "collect-answers.md", "draft-fixes.md", "ai-referrals.md"):
            self.assertIn(target + ")", guide)
        for entry in ("SKILL.md", "references/first-check.md"):
            self.assertIn("full-audit.md)", (SKILL / entry).read_text())

    def test_run_sheet_matches_its_guide(self):
        with (SKILL / "assets" / "runs.csv").open(encoding="utf-8", newline="") as stream:
            columns = next(csv.reader(stream))
        guide = (SKILL / "references" / "measurement.md").read_text(encoding="utf-8")
        rows = re.findall(r"^\| ([a-z_, ]+) \|", guide, re.M)
        self.assertEqual(columns, [c.strip() for row in rows for c in row.split(",")])

    def test_plugin_matches_install_command(self):
        folder = ROOT / ".claude-plugin"
        plugin = json.loads((folder / "plugin.json").read_text(encoding="utf-8"))
        market = json.loads((folder / "marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual([p["name"] for p in market["plugins"]], [plugin["name"]])
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn(f"/plugin install {plugin['name']}@{market['name']}\n", readme)

    def test_links_go_to_official_sites_only(self):
        official = ("bloomiro.com", "openai.com", "chatgpt.com", "claude.com", "google.com", "perplexity.ai",
                    "bing.com", "bingplaces.com", "cursor.com", "schema.org", "example.com")
        for page in PAGES:
            for host in re.findall(r"https?://([^/\s)\"]+)", page.read_text(encoding="utf-8")):
                self.assertTrue(any(host == o or host.endswith("." + o) for o in official), (page.name, host))

    def test_no_em_dashes(self):
        for page in PAGES:
            self.assertNotIn("—", page.read_text(encoding="utf-8"), page.name)

    def test_planned_action_example(self):
        guide = (SKILL / "references" / "bloomiro.md").read_text(encoding="utf-8")
        fields = json.loads(guide.split("```json", 1)[1].split("```", 1)[0])
        self.assertTrue(fields["title"].strip() and fields["nextStep"].strip())
        self.assertEqual(fields["status"], "todo")
        self.assertNotIn("output", fields)

    def test_vendor_line_lives_in_one_place(self):
        guide = (SKILL / "references" / "bloomiro.md").read_text(encoding="utf-8")
        line = [l for l in guide.splitlines() if l.startswith("> **Note from Bloomiro")]
        self.assertEqual(len(line), 1)
        self.assertIn("Everything above works without it.", line[0])
        for page in SKILL.rglob("*.md"):
            if page.name != "bloomiro.md":
                self.assertNotIn("Note from Bloomiro", page.read_text(encoding="utf-8"), page.name)

    def test_prompts_point_to_real_recipes(self):
        evals = json.loads((ROOT / "evals" / "evals.json").read_text(encoding="utf-8"))["evals"]
        self.assertEqual([e["id"] for e in evals], list(range(1, len(evals) + 1)))
        for e in evals:
            self.assertTrue((SKILL / "references" / e["recipe"]).exists(), e["name"])
            self.assertTrue(e["prompt"] and e["expectations"], e["name"])


def load_tests(loader, tests, pattern):
    scripts = unittest.TestLoader().discover(str(SKILL / "tests"), pattern="test_scripts.py")
    tests.addTests(scripts)
    return tests


if __name__ == "__main__":
    unittest.main()
