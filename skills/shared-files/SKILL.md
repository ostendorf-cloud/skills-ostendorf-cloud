---
name: shared-files
description: "Files and values that are the same in every repository of the owner: wordmark, badge color, Renovate preset, check scripts. Use when creating a repository or changing its README, renovate.json or a shared script."
license: Apache-2.0
---

# shared-files

Adds to `readme`, `dependency-updates`, `checks`, `agents-md` and `repo-files` of the plugin `ostendorf-cloud-skills`.

## README

- Make the wordmark with `scripts/wordmark.py`.
- Badges have the color `00656e`.

## Renovate

- `renovate.json` extends `github>ostendorf-cloud/skills//renovate/default`, without a ref, and no other preset.

## Scripts

- These are the same file in every repository: `scripts/check_spelling.py`, `scripts/check_wording.py`, `scripts/check_agents_md.py`, `scripts/license_files.py`.
- In `check_spelling.py` and `check_wording.py` only the exempt paths differ.
