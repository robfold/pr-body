from pathlib import Path
import json
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "show-the-proof"
SKILL = SKILL_DIR / "SKILL.md"
SKILL_KO = SKILL_DIR / "SKILL.ko.md"
REFS = SKILL_DIR / "references"
SOURCES = REFS / "sources.md"
SOURCES_KO = REFS / "sources.ko.md"
OPENAI_YAML = SKILL_DIR / "agents" / "openai.yaml"
README = ROOT / "README.md"
README_KO = ROOT / "README.ko.md"
LICENSE = ROOT / "LICENSE"
PLUGIN = ROOT / ".claude-plugin" / "plugin.json"
MARKET = ROOT / ".claude-plugin" / "marketplace.json"


def read(path):
    return path.read_text(encoding="utf-8")


def headings(text, level):
    body = re.sub(r"```.*?```", "", text, flags=re.S)
    return [l for l in body.splitlines() if l.startswith("#" * level + " ")]


def frontmatter(text):
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    return match.group(1) if match else None


class ShowTheProofSkillTest(unittest.TestCase):
    def test_frontmatter_is_discoverable(self):
        meta = frontmatter(read(SKILL))
        self.assertIsNotNone(meta)
        self.assertRegex(meta, r"(?m)^name: show-the-proof$")
        description = re.search(r"(?m)^description: (.+)$", meta).group(1)
        self.assertIn("Use when", description)
        self.assertIn("Korean triggers", description)
        self.assertNotIn(": ", description.replace("Korean triggers", ""))
        self.assertNotIn("TODO", read(SKILL))

    def test_house_shape(self):
        text = read(SKILL)
        self.assertIn("fail in three ways:", text)
        self.assertEqual(
            [h.strip() for h in headings(text, 2)],
            ["## Steps", "## Rules that hold at every size", "## Sources"],
        )
        self.assertEqual(len(headings(text, 3)), 7)

    def test_steps_carry_the_method(self):
        text = read(SKILL)
        for phrase in (
            "### 1. Read the change",
            "### 2. Write the first line",
            "### 3. Draw the smallest picture",
            "### 4. Prove it",
            "### 5. Name what was not verified",
            "### 6. Call the merge danger",
            "### 7. Check the body and read it back",
            "**change type**",
            "**one-way door**",
            "**two-way door**",
            "**blast radius**",
            "No run output",
            "**confirmed**",
            "**inferred**",
            "**unknown**",
        ):
            self.assertIn(phrase, text)

    def test_rules_hold_the_guardrails(self):
        text = read(SKILL)
        for phrase in (
            "**No run, no claim.**",
            "**A success line is a claim.**",
            "**One change, one issue.**",
            "**The one-way door goes first.**",
            "**Draft only.**",
        ):
            self.assertIn(phrase, text)

    def test_references_hold_the_detail(self):
        body = read(REFS / "body.md")
        for phrase in ("## Template", "## Summary", "## Evidence", "## Not verified", "## Merge danger", "## The first line"):
            self.assertIn(phrase, body)
        evidence = read(REFS / "evidence.md")
        for phrase in ("Reasoning only", "not evidence", "Name the exact command", "is a claim"):
            self.assertIn(phrase, evidence)
        danger = read(REFS / "danger.md")
        for phrase in ("One-way door", "Two-way door", "Blast radius", "Mixed doors"):
            self.assertIn(phrase, danger)
        types = read(REFS / "change-types.md")
        for phrase in ("Bug fix", "Rollback", "about 200", "Split signals"):
            self.assertIn(phrase, types)
        visuals = read(REFS / "visuals.md")
        for phrase in ("Pseudocode", "Call tree", "Mermaid", "next to the one sentence it supports", "Do not paste the real diff"):
            self.assertIn(phrase, visuals)

    def test_ui_metadata_invokes_the_skill(self):
        text = read(OPENAI_YAML)
        self.assertIn('display_name: "Show the Proof"', text)
        self.assertIn("short_description:", text)
        self.assertIn("$show-the-proof", text)

    def test_skill_stays_small(self):
        self.assertLessEqual(len(re.findall(r"\S+", read(SKILL))), 900)


class KoreanTextTest(unittest.TestCase):
    def test_skill_ko_mirrors_skill(self):
        english, korean = read(SKILL), read(SKILL_KO)
        self.assertIsNone(frontmatter(korean))
        self.assertTrue(korean.startswith("# Show the Proof (한국어)"))
        self.assertIn("[SKILL.md](SKILL.md)", korean)
        for level in (2, 3):
            self.assertEqual(len(headings(english, level)), len(headings(korean, level)), level)

    def test_sources_ko_mirrors_sources(self):
        english, korean = read(SOURCES), read(SOURCES_KO)
        for level in (2,):
            self.assertEqual(len(headings(english, level)), len(headings(korean, level)))


class SourcesTest(unittest.TestCase):
    def test_reading_and_upstream_are_named(self):
        text = read(SOURCES)
        reading = text.split("## Reading", 1)[1].split("## Upstream", 1)[0]
        self.assertIn("Software Engineering at Google", reading)
        self.assertIn("Chapter 9", reading)
        self.assertIn("the authors do not make that claim", reading)
        upstream = text.split("## Upstream", 1)[1]
        for phrase in ("mattpocock/skills", "Dex Horthy", "show-me"):
            self.assertIn(phrase, upstream)

    def test_practice_separates_events_from_advance_rules(self):
        practice = read(SOURCES).split("## Practice", 1)[1].split("## Reading", 1)[0]
        self.assertIn("| Rule | What happened |", practice)
        self.assertIn("| Rule | Reason |", practice)


class PublicSurfaceTest(unittest.TestCase):
    def test_public_files_exist(self):
        for path in (README, README_KO, LICENSE, PLUGIN, MARKET, SKILL_KO, SOURCES_KO):
            self.assertTrue(path.is_file(), path)

    def test_relative_links_resolve(self):
        files = [SKILL, SKILL_KO, README, README_KO, *REFS.glob("*.md")]
        for path in files:
            for target in re.findall(r"\]\(([^)\s]+)\)", read(path)):
                if re.match(r"(https?:|mailto:|#)", target):
                    continue
                resolved = (path.parent / target.split("#", 1)[0]).resolve()
                self.assertTrue(resolved.exists(), f"{path.name}: {target}")

    def test_plugin_manifests(self):
        plugin = json.loads(read(PLUGIN))
        market = json.loads(read(MARKET))
        self.assertEqual(plugin["name"], "show-the-proof")
        self.assertEqual(plugin["version"], "0.3.0")
        self.assertEqual(plugin["license"], "MIT")
        self.assertEqual(plugin["repository"], "https://github.com/robfold/show-the-proof")
        self.assertEqual(market["name"], "show-the-proof")
        self.assertEqual(market["plugins"][0]["name"], "show-the-proof")
        self.assertEqual(market["plugins"][0]["source"], "./")

    def test_readmes_share_the_promise_and_install_paths(self):
        english, korean = read(README), read(README_KO)
        self.assertIn("pull request bodies a reviewer can trust", english)
        self.assertIn("리뷰어가 믿을 수 있는 PR 본문", korean)
        for text in (english, korean):
            self.assertIn("/plugin marketplace add robfold/show-the-proof", text)
            self.assertIn("/plugin install show-the-proof@show-the-proof", text)
            self.assertIn("npx skills add robfold/show-the-proof", text)
            self.assertIn("SKILL.ko.md", text)
            self.assertIn("$show-the-proof", text)
            self.assertIn("mattpocock/skills", text)

    def test_old_names_stay_out(self):
        old_names = ("write-pr", "pr-body", "bug-diagnosis", "diagnose-bug")
        for path in ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts or "tests" in path.parts or path.suffix == ".pyc":
                continue
            text = path.read_text(encoding="utf-8")
            if path.name.startswith("sources"):
                text = re.sub(r"## Upstream.*?(?=\n## |\Z)", "", text, flags=re.S)
            for old in old_names:
                for pattern in ("$" + old, "skills/" + old, "robfold/" + old, "name: " + old, old + "@"):
                    self.assertNotIn(pattern, text, f"{path.relative_to(ROOT)}: {pattern}")

    def test_license_is_mit_and_rob_owned(self):
        text = read(LICENSE)
        self.assertIn("MIT License", text)
        self.assertIn("Copyright (c) 2026 Matt Pocock", text)
        self.assertIn("Copyright (c) 2026 Rob", text)

    def test_public_files_do_not_leak_private_lanes(self):
        private_lanes = ("Medi" + "builder", "Capi" + "tome")
        forbidden = re.compile(
            "/"
            + r"Users/|[A-Za-z0-9._%+-]+@(gmail|naver|daum)\.com|"
            + "|".join(private_lanes),
            re.IGNORECASE,
        )
        for path in ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts or path.suffix == ".pyc":
                continue
            text = path.read_text(encoding="utf-8")
            self.assertIsNone(forbidden.search(text), path)


if __name__ == "__main__":
    unittest.main()
