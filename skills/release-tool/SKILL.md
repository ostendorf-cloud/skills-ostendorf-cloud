---
name: release-tool
description: "The one tool that cuts releases in the owner's repositories. Use when choosing a release tool, adding or changing a release workflow, or before merging a release pull request."
license: Apache-2.0
---

# release-tool

Adds to `releases` and `release-candidate` of the plugin `ostendorf-cloud-skills`.

- Releases are cut with `release-me`. No other tool.

## Before the user merges the `release-me` pull request

- Require a passing candidate run for the current head of the default branch on which the pull request is based.
- Follow `release-candidate` for the procedure.
- For web apps, run each applicable browser check against the deployed images built for that commit.
- If the app supports sign-in, verify that sign-in succeeds in the browser.
- If the app supports deep links, verify that reloading a deep link in the browser opens the linked page.
