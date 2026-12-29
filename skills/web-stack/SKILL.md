---
name: web-stack
description: "The owner's parts for every web app and site: UI library, file server, statistics, imprint and privacy page. Use when creating or changing a web frontend, a landing page, its image, its statistics, its footer or its legal pages."
license: Apache-2.0
---

# web-stack

Adds to `web-app`, `ui-components`, `container-images`, `nuxt`, `website`, `duxt`, `landing-page` and `statistics` of the plugin `ostendorf-cloud-skills`.

- The shared UI library of every web app is `ui`.
- Give menus, selects, and lists for choosing an option a search field when they have more than 10 entries. Use `CustomSelect` from `ui`, which enables search automatically above 10 options.
- A page of a web app has one of two widths, both left-aligned: full for lists and charts, 48rem for reading and forms.
- Static frontends run on `static-server`.
- Every website collects statistics. This wins over a ban on tracking in `website` and `duxt`.
- How they are wired is in `statistics`. The tool is not chosen yet: ask the owner.
- Every site and web app has its own imprint and privacy page, built from `CustomLegalPage`, `CustomLegalOperator` and the `Legal*` blocks of `ui`. How: `docs/using-in-an-app.md` of `ui`, section "Shared parts of a site".
- `imprint_url` and `privacy_url` point to these pages. A product that has none yet keeps the addresses of the central legal site.

## Product landing pages

- Where supported, show Compose with a Docker/Podman switch and Helm.
- Commands must start the product from a fresh clone with the standard tools alone.
- Never mention mise or `task` anywhere on the page.
- Sell real features without false claims or overpromises.
- Use a headline and a picture of the real product.
- Keep tiles to a few words. Fragments are fine.
- Omit disclaimer headings and sections, lists of missing capabilities and remarks that nobody has reviewed it.
- Use at most one plain sentence about limits, linked to the docs.

## Never

- Legal text beyond the `Legal*` blocks, except a description of data that only this site handles.
- Operator data in a repository, an image or a default. It is set at run time.
- The name of the central legal site in the code. It is a setting.
