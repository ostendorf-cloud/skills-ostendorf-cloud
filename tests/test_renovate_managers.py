# SPDX-License-Identifier: Apache-2.0
"""The local managers of renovate.json find the pins that no built-in manager reads."""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = json.loads((ROOT / "renovate.json").read_text(encoding="utf-8"))

# Each file with a pin of its own, and the image that its manager has to find there.
PINS = {
    "build/docs/Containerfile": "ghcr.io/ostendorf-cloud/static-server",
    "charts/skills-ostendorf-cloud/values.yaml": "curlimages/curl",
    "scripts/chart_install.py": "docker.io/rancher/k3s",
}


def found(path: str) -> list[dict[str, str]]:
    """What the managers that cover a path read from it."""
    text = (ROOT / path).read_text(encoding="utf-8")
    matches = []
    for manager in CONFIG["customManagers"]:
        if not any(re.search(p.strip("/"), path) for p in manager["managerFilePatterns"]):
            continue
        for pattern in manager["matchStrings"]:
            # Renovate writes a named group as (?<name>), Python as (?P<name>).
            python = re.sub(r"\(\?<(?=[A-Za-z])", "(?P<", pattern)
            matches += [match.groupdict() for match in re.finditer(python, text)]
    return matches


class Managers(unittest.TestCase):
    def test_every_pin_is_found_once_with_its_tag_and_digest(self) -> None:
        for path, image in PINS.items():
            with self.subTest(path):
                matches = found(path)
                self.assertEqual([m["depName"] for m in matches], [image])
                self.assertTrue(matches[0]["currentValue"])
                self.assertRegex(matches[0]["currentDigest"], r"^sha256:[a-f0-9]{64}$")

    def test_the_dockerfile_manager_leaves_the_base_image_to_the_local_one(self) -> None:
        rule = CONFIG["packageRules"][0]
        self.assertEqual(rule["matchManagers"], ["dockerfile"])
        self.assertEqual(rule["matchPackageNames"], [PINS["build/docs/Containerfile"]])
        self.assertFalse(rule["enabled"])


if __name__ == "__main__":
    unittest.main()
