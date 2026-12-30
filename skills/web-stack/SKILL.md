---
name: web-stack
description: "The owner's parts for every web app and site: UI library, file server, statistics, imprint and privacy page. Use when creating or changing a web frontend, a landing page, its image, its statistics, its footer or its legal pages."
license: Apache-2.0
---

# web-stack

Adds to `web-app`, `web-design`, `ui-components`, `container-images`, `nuxt`, `website`, `duxt`, `landing-page` and `statistics` of the plugin `ostendorf-cloud-skills`.

- The shared UI library of every web app is `ui`.
- When a choice menu, select, or list has more than 10 entries, give it a search field. Use `CustomSelect` from `ui` to enable search automatically.
- Follow “Web apps” in `web-design` for adaptive page widths and for placing source documents beside fields during transcription.
- Follow “Check” in `web-design` for screenshot review on wide screens.
- Static frontends run on `static-server`.
- Every website collects statistics. This wins over a ban on tracking in `website` and `duxt`.
- How they are wired is in `statistics`. The tool is not chosen yet: ask the owner.
- Every site and web app has its own imprint and privacy page, built from `CustomLegalPage`, `CustomLegalOperator` and the `Legal*` blocks of `ui`. How: `docs/using-in-an-app.md` of `ui`, section "Shared parts of a site".
- `imprint_url` and `privacy_url` point to these pages. A product that has none yet keeps the addresses of the central legal site.

Before planning, building or reviewing a page or a visible change of a web app, read `references/app-look.md`.

When creating or editing a product landing page, read `references/landing-pages.md`.

## Never

- Legal text beyond the `Legal*` blocks, except a description of data that only this site handles.
- Operator data in a repository, an image or a default. It is set at run time.
- The name of the central legal site in the code. It is a setting.
