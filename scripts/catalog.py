# SPDX-License-Identifier: Apache-2.0
"""The catalog pages of the documentation, from the skills.

Every skill has one page with its description and its full text. The pages exist in English and in
German, and they are generated so that they cannot drift from the skills. The text of a skill stays
English on the German page, which says so.

Usage:
    python scripts/catalog.py write
    python scripts/catalog.py check

`write` writes the files and removes the ones it no longer writes. `check` writes nothing and fails
when a file differs from what `write` would write, when a file of the catalog folders is not one of
them, or when there is no skill.
"""

from __future__ import annotations

import json
import sys
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# The folder of the catalog below `docs/` and below `docs/de/`.
FOLDER = "02.catalog"
FOLDERS = (Path("docs") / FOLDER, Path("docs/de") / FOLDER)

PLUGIN = "skills-ostendorf-cloud"
REPOSITORY = "https://github.com/ostendorf-cloud/skills-ostendorf-cloud"

TEXTS: Mapping[str, Mapping[str, str]] = {
    "en": {
        "folder": "Catalog",
        "title": "The skill {name}",
        "description": "{description}",
        "note": "",
        "call": "Call it in Claude Code:",
        "source": "[SKILL.md on GitHub]({url})",
    },
    "de": {
        "folder": "Katalog",
        "title": "Der Skill {name}",
        "description": "Der Skill {name} aus dem Plugin {plugin} mit seinem vollen Text.",
        "note": "Die Beschreibung und der Text des Skills sind das englische Original.",
        "call": "Aufruf in Claude Code:",
        "source": "[SKILL.md auf GitHub]({url})",
    },
}


@dataclass(frozen=True)
class Skill:
    name: str
    description: str
    body: str


def frontmatter(text: str) -> dict[str, str]:
    """The top level keys of the front matter of a skill file."""
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        return {}
    keys = {}
    for line in lines[1:]:
        if line == "---":
            break
        if line[:1] in (" ", "-", "#") or ":" not in line:
            continue
        key, _, value = line.partition(":")
        value = value.strip()
        if value.startswith('"'):
            value = json.loads(value)
        keys[key.strip()] = value
    return keys


def skill_files(root: Path) -> list[Path]:
    return sorted(root.glob("skills/*/SKILL.md"))


def body(text: str) -> str:
    """A skill file without its front matter and without its `#` heading."""
    lines = text.splitlines()
    if lines and lines[0] == "---":
        lines = lines[lines.index("---", 1) + 1 :]
    while lines and not lines[0].strip():
        del lines[0]
    if lines and lines[0].startswith("# "):
        del lines[0]
    return "\n".join(lines).strip("\n")


def read_skills(root: Path) -> list[Skill]:
    """Every skill, ordered by name. No skill at all is an error."""
    skills = []
    for file in skill_files(root):
        text = file.read_text(encoding="utf-8")
        description = frontmatter(text).get("description", "")
        sections = [body(text)]
        for reference in sorted(file.parent.glob("references/*.md")):
            sections.append(reference.read_text(encoding="utf-8").strip("\n"))
        skills.append(
            Skill(name=file.parent.name, description=description, body="\n\n".join(sections))
        )
    if not skills:
        raise ValueError("no skill found under skills/<name>/SKILL.md")
    return sorted(skills, key=lambda skill: skill.name)


def render_page(language: str, skill: Skill) -> str:
    texts = TEXTS[language]
    description = texts["description"].format(
        description=skill.description, name=skill.name, plugin=PLUGIN
    )
    url = f"{REPOSITORY}/blob/main/skills/{skill.name}/SKILL.md"
    lines = [
        "---",
        f"title: {texts['title'].format(name=skill.name)}",
        # A JSON string is a double quoted YAML string: a description may hold a colon.
        f"description: {json.dumps(description, ensure_ascii=False)}",
        "icon: lucide:file-text",
        "---",
        "",
    ]
    if texts["note"]:
        lines += [texts["note"], ""]
    lines += [skill.description, ""]
    lines += [texts["call"], "", "```text", f"/{PLUGIN}:{skill.name}", "```", ""]
    lines += [texts["source"].format(url=url), "", skill.body]
    return "\n".join(lines).rstrip("\n") + "\n"


def render_navigation(language: str) -> str:
    return f"title: {TEXTS[language]['folder']}\nicon: lucide:library\n"


def render(root: Path) -> dict[Path, str]:
    """Every generated file below the repository root, with its text."""
    skills = read_skills(root)
    files: dict[Path, str] = {}
    for language, folder in zip(TEXTS, FOLDERS, strict=True):
        files[folder / ".navigation.yml"] = render_navigation(language)
        # The site sorts the file names as text, so the numbers need one width.
        width = max(2, len(str(len(skills))))
        for number, skill in enumerate(skills, start=1):
            files[folder / f"{number:0{width}d}.{skill.name}.md"] = render_page(language, skill)
    return files


def stale_files(root: Path, expected: Mapping[Path, str]) -> list[Path]:
    """Files in a catalog folder that `write` does not write."""
    found = []
    for folder in FOLDERS:
        directory = root / folder
        if directory.is_dir():
            found += [
                path.relative_to(root)
                for path in sorted(directory.iterdir())
                if path.is_file() and path.relative_to(root) not in expected
            ]
    return found


def check(root: Path) -> list[str]:
    """One line for each file that differs, is missing or must not be there."""
    try:
        expected = render(root)
    except ValueError as error:
        return [str(error)]
    problems = []
    for path, text in sorted(expected.items()):
        target = root / path
        if not target.is_file():
            problems.append(f"{path.as_posix()}: missing, run: task catalog")
        elif target.read_text(encoding="utf-8") != text:
            problems.append(f"{path.as_posix()}: differs from the skills, run: task catalog")
    problems += [
        f"{path.as_posix()}: not generated, remove it" for path in stale_files(root, expected)
    ]
    return problems


def write(root: Path) -> list[Path]:
    """Writes the files and removes stale ones. Returns what changed."""
    expected = render(root)
    changed = []
    for path in stale_files(root, expected):
        (root / path).unlink()
        changed.append(path)
    for path, text in expected.items():
        target = root / path
        if not target.is_file() or target.read_text(encoding="utf-8") != text:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            changed.append(path)
    return changed


def main(argv: Sequence[str]) -> int:
    if len(argv) == 2 and argv[1] == "write":
        try:
            changed = write(ROOT)
        except ValueError as error:
            print(f"catalog: {error}", file=sys.stderr)
            return 1
        for path in changed:
            print(f"catalog: wrote {path.as_posix()}")
        return 0
    if len(argv) == 2 and argv[1] == "check":
        problems = check(ROOT)
        for problem in problems:
            print(f"check catalog: {problem}", file=sys.stderr)
        return 1 if problems else 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
