---
name: shared-files
description: "What the owner's repositories share: template, license, wordmark, Renovate preset, scripts, workflows, images, charts. Use when creating a repository, or adding or changing its license, README, renovate.json or one of these."
license: Apache-2.0
---

# shared-files

Adds to `readme`, `dependency-updates`, `checks`, `agents-md`, `repo-files`, `github-actions`, `container-images` and `helm-chart` of the plugin `ostendorf-cloud-skills`.

## New repository

- Start from `scaffold` and take later changes from there.
- License of a larger SaaS tool: Elastic-2.0. Of a personal site: section "Personal site". Of a business site: all rights reserved. Of most others: Apache-2.0.

## Personal site

- Code: Apache-2.0. Content: all rights reserved. Content is texts (also legal), pictures, personal data and logos (also drawn in code).
- `LICENSE`: unchanged Apache-2.0 text.
- `NOTICE`: copyright line, "All rights reserved", every content path. No other content license file.
- README license section: code Apache-2.0, content reserved, links to `LICENSE` and `NOTICE`. Badge: Apache-2.0.
- A file with code and content is content. Where simple, move the content out.
- Content in a type `scripts/license_files.py` covers: no SPDX line, path in `EXEMPT_PATHS` with reason.
- Image with content: license label `Apache-2.0 AND LicenseRef-Proprietary`.

## Where shared things live

- What belongs to an own product lives in the repository of the product, also its images and charts.
- Images for open source tools of others live in `images`.
- An own chart that belongs to no own product lives in `charts`. What becomes a chart: `kubernetes-resources`.
- General scripts live in `scripts`.
- A workflow that repeats lives in `workflows`. The other repositories include it from there.
- Images and charts are published to GitHub, later also to the own Harbor.

## README

- Make the wordmark with `scripts/wordmark.py`.
- Badges have the color `00656e`.

## Renovate

- `renovate.json` extends `github>ostendorf-cloud/skills//renovate/default`, without a ref, and no other preset.

## Scripts

- These are the same file in every repository: `scripts/check_spelling.py`, `scripts/check_wording.py`, `scripts/check_agents_md.py`, `scripts/license_files.py`.
- In `check_spelling.py` and `check_wording.py` only the exempt paths differ.
