---
name: shared-files
description: "What the owner's repositories share: template, license, wordmark, Renovate preset, scripts, workflows, images, charts. Use when creating a repository, or adding or changing its license, README, documentation, renovate.json or one of these."
license: Apache-2.0
---

# shared-files

Adds to `readme`, `docs`, `dependency-updates`, `checks`, `agents-md`, `repo-files`, `github-actions`, `container-images` and `helm-chart` of the plugin `ostendorf-cloud-skills`.

## New repository

- Start from `scaffold` and take later changes from there.
- License of a larger SaaS tool: Elastic-2.0. Of every website: section "Website". Of most others: Apache-2.0.

## Website

- Code: Apache-2.0. Content: all rights reserved. Content is texts (also legal), pictures, personal data and logos (also drawn in code).
- `LICENSE`: unchanged Apache-2.0 text.
- `NOTICE`: copyright line, "All rights reserved", every content path. No other content license file.
- README license section: code Apache-2.0, content reserved, links to `LICENSE` and `NOTICE`. Badge: Apache-2.0.
- A file with code and content is content. Where simple, move the content out.
- Content in a type `scripts/license_files.py` covers: no SPDX line, path in `EXEMPT_PATHS` with reason.
- Image with content: license label `Apache-2.0 AND LicenseRef-Proprietary`.

## Where shared things live

- Keep each product and its images and charts in the product's repository.
- Keep images for third-party open source tools in `images`.
- Keep charts outside the owner's products in `charts`. See `kubernetes-resources` for chart criteria.
- General scripts live in `scripts`.
- Include reusable workflows from `workflows`.
- Images and charts are published to GitHub, later also to the own Harbor.

## README

- In product READMEs and docs, show Compose first where supported. You may then mention mise as a repository tool.
- Make all product limits easy to find in the docs.
- Make the wordmark with `scripts/wordmark.py`.
- Badges have the color `00656e`.

## Renovate

- `renovate.json` extends `github>ostendorf-cloud/skills//renovate/default`, without a ref, and no other preset.

## Scripts

- Keep these scripts identical across repositories: `scripts/check_spelling.py`, `scripts/check_wording.py`, `scripts/check_agents_md.py`, `scripts/license_files.py`.
- In `check_spelling.py` and `check_wording.py` only the exempt paths differ.
