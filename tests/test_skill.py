from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "write-pr" / "SKILL.md"
VISUALS = ROOT / "skills" / "write-pr" / "references" / "visuals.md"
OPENAI_YAML = ROOT / "skills" / "write-pr" / "agents" / "openai.yaml"
README = ROOT / "README.md"
README_KO = ROOT / "README.ko.md"
LICENSE = ROOT / "LICENSE"


class WritePrSkillTest(unittest.TestCase):
    def test_frontmatter_is_discoverable(self):
        text = SKILL.read_text(encoding="utf-8")
        self.assertRegex(text, r"(?m)^name: write-pr$")
        self.assertRegex(text, r"(?m)^description: Use when .+")
        self.assertIn("Korean triggers", text)
        self.assertNotIn("TODO", text)

    def test_workflow_and_template_are_explicit(self):
        text = SKILL.read_text(encoding="utf-8")
        for phrase in (
            "Read → Picture → Prove → Gap → Danger → Check",
            "## Summary",
            "## Evidence",
            "## Not verified",
            "## Merge danger",
            "smallest visual",
        ):
            self.assertIn(phrase, text)

    def test_evidence_is_never_claimed_without_a_run(self):
        text = SKILL.read_text(encoding="utf-8")
        for phrase in (
            "Never claim a check that was not run",
            "Name the exact command",
            "No run output",
            "Reasoning only",
            "not evidence",
        ):
            self.assertIn(phrase, text)

    def test_merge_danger_names_doors_and_blast_radius(self):
        text = SKILL.read_text(encoding="utf-8")
        for phrase in ("One-way door", "Two-way door", "Blast radius", "splitting"):
            self.assertIn(phrase, text)

    def test_visual_menu_is_complete(self):
        text = VISUALS.read_text(encoding="utf-8")
        for phrase in (
            "Pseudocode",
            "Call tree",
            "Component tree",
            "file tree",
            "Mermaid",
            "`diff` sketch",
            "next to the one sentence it supports",
            "Do not paste the real diff",
        ):
            self.assertIn(phrase, text)

    def test_ui_metadata_invokes_the_skill(self):
        text = OPENAI_YAML.read_text(encoding="utf-8")
        self.assertIn('display_name: "Write PR"', text)
        self.assertIn("short_description:", text)
        self.assertIn("$write-pr", text)

    def test_skill_stays_small(self):
        words = re.findall(r"\S+", SKILL.read_text(encoding="utf-8"))
        self.assertLessEqual(len(words), 700)


class PublicSurfaceTest(unittest.TestCase):
    def test_public_files_exist(self):
        for path in (README, README_KO, LICENSE):
            self.assertTrue(path.is_file(), path)

    def test_readmes_share_the_promise_and_install_path(self):
        english = README.read_text(encoding="utf-8")
        korean = README_KO.read_text(encoding="utf-8")
        self.assertIn("pull request bodies a reviewer can trust", english)
        self.assertIn("리뷰어가 믿을 수 있는 PR 본문", korean)
        for text in (english, korean):
            self.assertIn("npx skills add robfold/pr-body", text)
            self.assertIn("https://github.com/robfold/pr-body.git", text)
            self.assertIn("skills/write-pr", text)
            self.assertIn("$write-pr", text)

    def test_sources_are_attributed(self):
        for text in (
            README.read_text(encoding="utf-8"),
            README_KO.read_text(encoding="utf-8"),
        ):
            for phrase in (
                "Matt Pocock",
                "mattpocock/skills",
                "Dex Horthy",
                "show-me",
            ):
                self.assertIn(phrase, text)

    def test_license_is_mit_and_rob_owned(self):
        text = LICENSE.read_text(encoding="utf-8")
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
