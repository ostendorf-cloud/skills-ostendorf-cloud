# skills-ostendorf-cloud

The skills apply and are not repeated here.

A plugin for Claude Code, Codex and Antigravity with the rules that need the owner's own tools and files. The general rules are in the plugin `ostendorf-cloud-skills`, which `.claude/settings.json` enables.

## Commands

- `task setup`: install the pinned tools and switch on the git hooks.
- `task check`: every check, in parallel. `task --list` names them, one `check:<name>` each.
- `task fmt`: format the Python code.
- `task gitignore:sync`: render the managed region of the `.gitignore` again.
- `task catalog`: write the catalog pages from the skills. `task dev:docs`: run the documentation site.
- `claude plugin validate .`: check the two files in `.claude-plugin/` and list the skills.

## Rules

- A skill is `skills/<name>/SKILL.md`. The programs find it there, `plugin.json` has no list.
- A changed skill needs `task catalog`. Never edit a catalog page by hand.
- Only the owner adds a rule. A rule that works for anyone goes to the repository `skills`.
- A skill names the general skill it adds to and does not repeat it.
- The repository is public: no secret, address, host or bucket name, also in pages, chart and examples. A domain of the owner and `my-skills.` and `skills.ostendorf.cloud` may be named. The skill `public-text` applies to every text here.
- The repository was made from the variant `collection` of the template `scaffold`. `.scaffold.json` records the tag and a hash of every file that the template keeps up to date.
- `python scripts/sync_template.py` shows what a newer tag of the template changes. `--apply` writes it. A managed file that you changed is reported and kept.
- A script in `scripts/` is Python, standard library only, with a test in `tests/`. The checks of `apps/docs/` are TypeScript.
- CI runs one job per check on `ubuntu-latest`. A new check is a task, a job and an entry in `.github/affected-checks.json`.
- No `CHANGELOG.md`: release-me writes it.

## Deviations from the skills

- `write-skill`: a skill here may name the owner's organization, repositories, domains and providers, because the rules are about them.
- `write-skill`: the rule on mirrored buckets has its reason in the same line, because the owner asked to keep it. The same holds for the other reasons the owner gave.
- `write-skill`: no group directories and no list in `plugin.json`, because the skills are few.
