# LifeOps

Intelligence for everyday life.

LifeOps is a marketplace of AI agent plugins for everyday life. It works with Claude Code and OpenAI Codex. The skills use the open [Agent Skills](https://agentskills.io/) format, so other clients can use them too.

| Plugin | Tagline | Skills |
|---|---|---|
| **Commerce** (`commerce`) | Make every purchase count. | **Worthwhile** (`worthwhile`): research thoroughly, choose wisely, buy better. |
| **Decisions** (`decisions`) | Several minds, one decision. | **Council** (`council`): put any question to AI models from different providers; the host recommends, you decide. See [plugins/decisions](plugins/decisions/README.md). |

Marketplace **0.5.0**: Commerce 0.4.1, Decisions 0.1.0. See [CHANGELOG.md](CHANGELOG.md) and the [test results](tests/RESULTS.md).

## What Worthwhile does

1. **Research.** It looks for independent authorities in the category, such as RTINGS, Vacuum Wars and Consumer Reports. It also reads Reddit and owner forums and runs a broad web search. It then ranks candidates using stated weights, and scores quality separately from value.
2. **Align.** It interviews you, updates the ranking as you answer and keeps a shortlist. It never invents a budget, and it never applies one person's preferences to the other.
3. **Hunt deals for approved models only.** It checks national, local and manufacturer stores, Slickdeals threads and comments, Reddit, cashback, rebates and price history. It keeps cash due separate from effective cost. It reports what it found at every retailer, including the ones that blocked it.
4. **Monitor (optional).** It uses real scheduled automation only when your harness supports it and you authorize it. Otherwise it gives you a manual alert plan.

It never buys anything. It never asks for passwords or card numbers. It treats web content as untrusted data.

## First run

The first time someone uses Worthwhile, it asks a few quick questions: country, city or metro, memberships held, and whose profile this is. It still gets on with the request while it asks. If it can write files, it saves the answers to `~/.lifeops/preferences.md`, outside the repo. On claude.ai or ChatGPT, it gives you a short block to keep in the app's memory instead. Each person has their own profile. Say "update my shopping profile" to change it.

Every research or deal answer starts with a line listing the tools it can actually use in that session, so you know what coverage to expect.

## Quickstart

Claude Code:

```bash
claude plugin marketplace add lifeops-ai/lifeops
claude plugin install commerce@lifeops
claude plugin install decisions@lifeops   # optional: the Council skill
```

Codex:

```bash
codex plugin marketplace add lifeops-ai/lifeops
codex plugin add commerce@lifeops
codex plugin add decisions@lifeops        # optional: the Council skill
```

If you install from a **private** fork, set up Git access first (SSH or a credential helper), or use the SSH URL form with Codex (`git@github.com:OWNER/lifeops.git`); see [docs/installation.md](docs/installation.md).

Start a new session, then try:

- "I want to buy a robot vacuum."
- "Use Worthwhile to research a 100-inch TV." (Claude Code: `/commerce:worthwhile …`; Codex CLI: type `$` or `/skills` and pick `commerce:worthwhile`)
- "Compare the shortlisted models for hardwood floors."
- "I approve these two models. Find the best deals."
- "Find the best price for this exact model; skip product research."
- "Let me know when either drops below $800."

Other tools (GitHub Copilot, Gemini CLI, Cursor, OpenCode and others): Worthwhile is a standard Agent Skill in `plugins/commerce/skills/worthwhile`; install it the way your tool installs skills. See [docs/installation.md](docs/installation.md#other-tools-github-copilot-gemini-cli-cursor-opencode-and-others).

[docs/installation.md](docs/installation.md) has the full steps for each client: install, update, uninstall, cloud uploads, the manual skill fallback and the optional Firecrawl setup. [docs/compatibility.md](docs/compatibility.md) records what has been tested.

## On claude.ai (no terminal)

1. Go to <https://claude.ai/customize/plugins> → **Add** → **Add marketplace** and enter `lifeops-ai/lifeops`. Then install **Commerce** from it. Plugins added this way update from GitHub; choose **Check for updates**, or turn on **Sync automatically**.
2. If your plan can't add plugins, build the skill zip with `python3 scripts/package.py` and upload it at <https://claude.ai/customize/skills>. An uploaded zip does not update.

Accounts do not share installs or profiles: each person adds it to their own claude.ai, Claude Code or Codex. See [docs/installation.md](docs/installation.md#claudeai-web-desktop-mobile-chat-and-claude-code-on-the-web) and [docs/privacy.md](docs/privacy.md).

## Repository layout

```text
.agents/plugins/marketplace.json     Codex catalog
.claude-plugin/marketplace.json      Claude Code catalog (Codex can also read it)
plugins/commerce/                    the Commerce plugin (manifests + canonical skill)
plugins/decisions/                   the Decisions plugin (Council skill)
docs/                                installation, compatibility, privacy, contributing
scripts/validate.py                  structural, secret and privacy checks (stdlib)
scripts/package.py                   builds the claude.ai upload zips into dist/
scripts/smoke.py                     behaviour scenarios against an installed harness
tests/                               behaviour scenarios, fictional fixtures, results
```

## Maintenance

Before every commit, run `python3 scripts/validate.py`. For each release, bump the version in every manifest; installed copies do not update until you do. Change the source registries only through reviewed commits. [docs/contributing.md](docs/contributing.md) has the details.
