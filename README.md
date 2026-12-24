<div align="center">

<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/wordmark-dark.svg">
    <img src=".github/assets/wordmark.svg" alt="skills-ostendorf-cloud" height="48">
  </picture>
</h1>

**The rules for coding agents that work on the repositories and services of ostendorf-cloud, for Claude Code, Codex and Antigravity**

[![License](https://img.shields.io/badge/license-Apache--2.0-00656e?style=flat-square&labelColor=24292f)](LICENSE)
[![CI](https://img.shields.io/github/actions/workflow/status/ostendorf-cloud/skills-ostendorf-cloud/check.yaml?label=CI&style=flat-square&labelColor=24292f)](https://github.com/ostendorf-cloud/skills-ostendorf-cloud/actions/workflows/check.yaml)
[![Scorecard](https://img.shields.io/ossf-scorecard/github.com/ostendorf-cloud/skills-ostendorf-cloud?label=scorecard&style=flat-square&labelColor=24292f&color=00656e)](https://scorecard.dev/viewer/?uri=github.com/ostendorf-cloud/skills-ostendorf-cloud)

**[📖 Documentation](https://my-skills.ostendorf.cloud)** · **[🤝 Contributing](CONTRIBUTING.md)** · **[🔒 Security](SECURITY.md)**

</div>

---

## ✨ What it is

skills-ostendorf-cloud holds the rules that need the tools and files of one owner, for example which release tool a repository uses and where data may live. They are for agents and people who work on the repositories of [ostendorf-cloud](https://github.com/ostendorf-cloud).

The general rules are in [skills](https://github.com/ostendorf-cloud/skills). Take those for your own projects. A skill here names the general skill it adds to.

## 📦 Install

For yourself, as a plugin:

```sh
# Claude Code
claude plugin marketplace add ostendorf-cloud/skills-ostendorf-cloud
claude plugin install skills-ostendorf-cloud@skills-ostendorf-cloud
# Codex
codex plugin marketplace add ostendorf-cloud/skills-ostendorf-cloud
codex plugin add skills-ostendorf-cloud@skills-ostendorf-cloud
# Antigravity
agy plugin install https://github.com/ostendorf-cloud/skills-ostendorf-cloud
```

For one repository, Claude Code installs the plugin with `--scope project`. The [skills CLI](https://skills.sh) covers all three programs and needs Node.js 22.20 or newer:

```sh
# Claude Code only
claude plugin marketplace add ostendorf-cloud/skills-ostendorf-cloud --scope project
claude plugin install skills-ostendorf-cloud@skills-ostendorf-cloud --scope project
# all three programs
npx skills add ostendorf-cloud/skills-ostendorf-cloud -a claude-code -a codex -a antigravity
```

Pick one way for a program, or it shows every skill twice.

- Call a skill of a plugin as `/skills-ostendorf-cloud:<skill>` in Claude Code, `$skills-ostendorf-cloud:<skill>` in Codex and `/<skill>` in Antigravity. A skill from the CLI is `/<skill>`, in Codex `$<skill>`.
- With Codex, [turn the skill descriptions on](docs/01.getting-started/2.install.md#codex-plugin).
- Install [skills](https://github.com/ostendorf-cloud/skills) the same way, because the rules here build on it.

## 🛠️ Development

Run `task setup` once, then `task check` before every push. CONTRIBUTING.md has the rest.

## 📄 License

The code and the skills are [Apache-2.0](LICENSE). The content of the documentation site, its own texts, pictures and logos, is all rights reserved, see [NOTICE](NOTICE).
