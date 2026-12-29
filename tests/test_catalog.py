# SPDX-License-Identifier: Apache-2.0
"""Tests of the catalog pages, on skills written for the test."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import catalog  # noqa: E402 - after the path above

DESCRIPTION = 'Which tool: "release-me". Use before a release.'


def skill(root: Path, name: str, description: str = DESCRIPTION) -> None:
    folder = root / "skills" / name
    folder.mkdir(parents=True, exist_ok=True)
    text = (
        f"---\nname: {name}\ndescription: {json.dumps(description)}\nlicense: Apache-2.0\n---\n\n"
        f"# {name}\n\nAdds to `releases`.\n\n## Never\n\n- A thing.\n"
    )
    (folder / "SKILL.md").write_text(text, encoding="utf-8")


def pages(root: Path, folder: str) -> list[str]:
    return sorted(path.name for path in (root / folder / "02.catalog").iterdir())


class Catalog(unittest.TestCase):
    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        skill(self.root, "beta")
        skill(self.root, "alpha")

    def read(self, path: str) -> str:
        return (self.root / path).read_text(encoding="utf-8")

    def test_writes_sorted_pages_in_both_languages(self) -> None:
        catalog.write(self.root)
        want = [".navigation.yml", "01.alpha.md", "02.beta.md"]
        self.assertEqual(pages(self.root, "docs"), want)
        self.assertEqual(pages(self.root, "docs/de"), want)
        self.assertEqual(catalog.check(self.root), [])

    def test_a_page_holds_the_full_text_without_the_top_heading(self) -> None:
        catalog.write(self.root)
        for path in ("docs/02.catalog/01.alpha.md", "docs/de/02.catalog/01.alpha.md"):
            text = self.read(path)
            self.assertIn("Adds to `releases`.\n\n## Never\n\n- A thing.\n", text)
            self.assertNotIn("\n# alpha\n", text)
            self.assertNotIn("license: Apache-2.0", text)
            self.assertIn("/skills-ostendorf-cloud:alpha", text)
            self.assertIn("/blob/main/skills/alpha/SKILL.md", text)

    def test_only_the_owning_skill_includes_references_in_filename_order(self) -> None:
        catalog.write(self.root)
        folders = ("docs/02.catalog", "docs/de/02.catalog")
        alpha = [self.read(f"{folder}/01.alpha.md") for folder in folders]
        beta = [self.read(f"{folder}/02.beta.md") for folder in folders]
        refs = self.root / "skills/alpha/references"
        refs.mkdir()
        (refs / "b.md").write_text("## Apple\n\n- Second.\n", encoding="utf-8")
        (refs / "a.md").write_text("## Pear\n\n- First.\n", encoding="utf-8")
        catalog.write(self.root)
        for index, folder in enumerate(folders):
            self.assertEqual(
                self.read(f"{folder}/01.alpha.md"),
                alpha[index] + "\n## Pear\n\n- First.\n\n## Apple\n\n- Second.\n",
            )
            self.assertEqual(self.read(f"{folder}/02.beta.md"), beta[index])

        (refs / "a.md").write_text("## Pear\n\n- Changed.\n", encoding="utf-8")
        self.assertCountEqual(
            catalog.check(self.root),
            [
                f"{folder}/01.alpha.md: differs from the skills, run: task catalog"
                for folder in folders
            ],
        )

    def test_a_description_with_a_colon_and_quotes_is_quoted(self) -> None:
        catalog.write(self.root)
        line = self.read("docs/02.catalog/01.alpha.md").splitlines()[2]
        key, _, value = line.partition(": ")
        self.assertEqual(key, "description")
        self.assertEqual(json.loads(value), DESCRIPTION)

    def test_the_german_page_says_that_the_text_is_english(self) -> None:
        catalog.write(self.root)
        text = self.read("docs/de/02.catalog/01.alpha.md")
        self.assertIn("englische Original", text)
        self.assertIn(DESCRIPTION, text)

    def test_titles_are_unique_across_languages(self) -> None:
        catalog.write(self.root)
        titles = [
            path.read_text(encoding="utf-8").splitlines()[1]
            for path in sorted(self.root.glob("docs/**/*.md"))
        ]
        self.assertEqual(len(titles), 4)
        self.assertEqual(len(set(titles)), 4)

    def test_a_changed_skill_makes_the_page_stale(self) -> None:
        catalog.write(self.root)
        skill(self.root, "alpha", "Something else.")
        problems = catalog.check(self.root)
        self.assertEqual(len(problems), 2)
        self.assertTrue(all("differs from the skills" in problem for problem in problems))

    def test_a_page_of_a_removed_skill_fails_and_write_removes_it(self) -> None:
        catalog.write(self.root)
        (self.root / "skills" / "beta" / "SKILL.md").unlink()
        problems = catalog.check(self.root)
        self.assertIn("docs/02.catalog/02.beta.md: not generated, remove it", problems)
        catalog.write(self.root)
        self.assertEqual(catalog.check(self.root), [])
        self.assertEqual(pages(self.root, "docs"), [".navigation.yml", "01.alpha.md"])

    def test_a_missing_page_fails(self) -> None:
        catalog.write(self.root)
        (self.root / "docs" / "02.catalog" / "01.alpha.md").unlink()
        self.assertEqual(
            catalog.check(self.root),
            ["docs/02.catalog/01.alpha.md: missing, run: task catalog"],
        )


class ManySkills(unittest.TestCase):
    def test_the_file_names_of_more_than_nine_pages_sort_like_the_skill_names(self) -> None:
        names = [f"skill-{letter}" for letter in "abcdefghijk"]
        with tempfile.TemporaryDirectory() as temp:
            for name in names:
                skill(Path(temp), name)
            catalog.write(Path(temp))
            found = [name for name in pages(Path(temp), "docs") if name.endswith(".md")]
        self.assertEqual([name.split(".")[1] for name in found], names)


class NoSkill(unittest.TestCase):
    def test_finding_no_skill_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            problems = catalog.check(Path(temp))
        self.assertEqual(problems, ["no skill found under skills/<name>/SKILL.md"])


class Repository(unittest.TestCase):
    def test_every_skill_of_this_repository_has_a_description(self) -> None:
        found = catalog.read_skills(ROOT)
        self.assertTrue(all(skill.description for skill in found))


if __name__ == "__main__":
    unittest.main()
