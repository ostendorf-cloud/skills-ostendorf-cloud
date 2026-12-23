# SPDX-License-Identifier: Apache-2.0
"""Builds the documentation with the placeholders of its image.

The environment of the build is in `build/docs/build.env`. The image build reads the same file, so a
check never tests a build that differs from the image: there is one place for the placeholders.

Usage:
    python scripts/site_build.py build
    python scripts/site_build.py verify
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from collections.abc import Mapping, Sequence
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "apps" / "docs"

# What the built site must hold, below `.output/public`.
EXPECTED = ("index.html", "robots.txt", "sitemap_index.xml", "200.html", "404.html")


def parse_environment(text: str) -> dict[str, str]:
    """The `KEY=value` lines of an environment file. Blank lines and comments are skipped."""
    values: dict[str, str] = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        key, separator, value = line.partition("=")
        if separator and key:
            values[key.strip()] = value.strip()
    return values


def build_command() -> list[str]:
    return ["pnpm", "--filter", "@skills-ostendorf-cloud/docs", "exec", "nuxt", "generate"]


def missing_files(public: Path) -> list[str]:
    """Files that the build of the site must have written and did not."""
    return [relative for relative in EXPECTED if not (public / relative).is_file()]


def source_maps(public: Path) -> list[str]:
    """Source maps in a build. An image never ships them."""
    return sorted(path.relative_to(public).as_posix() for path in public.rglob("*.map"))


def build(env: Mapping[str, str] | None = None) -> int:
    values = parse_environment((ROOT / "build" / "docs" / "build.env").read_text(encoding="utf-8"))
    shutil.rmtree(APP / ".output", ignore_errors=True)
    merged = {**os.environ, **(env or {}), **values}
    result = subprocess.run(build_command(), check=False, env=merged, cwd=ROOT)
    return result.returncode


def verify() -> int:
    public = APP / ".output" / "public"
    problems = [f"{relative} is missing" for relative in missing_files(public)]
    problems += [f"{relative} is a source map" for relative in source_maps(public)]
    for problem in problems:
        print(f"site build: {problem}", file=sys.stderr)
    return 1 if problems else 0


def main(argv: Sequence[str]) -> int:
    if len(argv) != 2 or argv[1] not in ("build", "verify"):
        print("usage: site_build.py build|verify", file=sys.stderr)
        return 2
    return build() if argv[1] == "build" else verify()


if __name__ == "__main__":
    sys.exit(main(sys.argv))
