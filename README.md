<div align="center">

<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/wordmark-dark.svg">
    <img src=".github/assets/wordmark.svg" alt="skills-ostendorf-cloud" height="48">
  </picture>
</h1>

**The rules for coding agents that work on the repositories and services of ostendorf-cloud, as a Claude Code plugin**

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

```sh
claude plugin marketplace add ostendorf-cloud/skills-ostendorf-cloud
claude plugin install skills-ostendorf-cloud@skills-ostendorf-cloud
```

The skills appear as `/skills-ostendorf-cloud:<skill>`. Install [skills](https://github.com/ostendorf-cloud/skills) too, because the rules here build on it.

## 🛠️ Development

Run `task setup` once, then `task check` before every push. CONTRIBUTING.md has the rest.

## 📄 License

The code and the skills are [Apache-2.0](LICENSE). The content of the documentation site, its own texts, pictures and logos, is all rights reserved, see [NOTICE](NOTICE).
