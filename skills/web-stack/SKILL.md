---
name: web-stack
description: "The owner's parts for every web app and site: UI library, file server, statistics, legal links. Use when creating or changing a web frontend, its image, its statistics or its footer."
license: Apache-2.0
---

# web-stack

Adds to `web-app`, `ui-components`, `container-images`, `nuxt`, `website`, `duxt` and `statistics` of the plugin `ostendorf-cloud-skills`.

- The shared UI library of every web app is `ui`.
- A page of a web app has one of two widths, both left-aligned: full for lists and charts, 48rem for reading and forms.
- Static frontends run on `static-server`.
- Every website collects statistics. This wins over a ban on tracking in `website` and `duxt`.
- How they are wired is in `statistics`. The tool is not chosen yet: ask the owner.
- Imprint and privacy link to the central legal site.

## Never

- Legal text in a site.
- The name of the legal site in the code. It is a setting.
