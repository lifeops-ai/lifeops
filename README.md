# LifeOps

Intelligence for everyday life.

LifeOps is a household marketplace of AI agent plugins. It works with Claude Code and OpenAI Codex. The skills use the open [Agent Skills](https://agentskills.io/) format, so other clients can use them too.

| Plugin | Tagline | Skills |
|---|---|---|
| **Commerce** (`commerce`) | Make every purchase count. | **Worthwhile** (`worthwhile`): research thoroughly, choose wisely, buy better. |

Version **0.2.0**. See [CHANGELOG.md](CHANGELOG.md) and the [test results](tests/RESULTS.md).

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
claude plugin marketplace add karthicraghupathi/lifeops
claude plugin install commerce@lifeops
```

Codex:

```bash
codex plugin marketplace add karthicraghupathi/lifeops
codex plugin add commerce@lifeops
```

If you install from a **private** fork, run `gh auth setup-git` first, or use the SSH URL form with Codex (`git@github.com:OWNER/lifeops.git`); see [docs/installation.md](docs/installation.md).

Start a new session, then try:

- "I want to buy a robot vacuum."
- "Use Worthwhile to research a 100-inch TV." (Claude Code: `/commerce:worthwhile …`; Codex CLI: type `$` or `/skills` and pick `commerce:worthwhile`)
- "Compare the shortlisted models for hardwood floors."
- "I approve these two models. Find the best deals."
- "Find the best price for this exact model; skip product research."
- "Let me know when either drops below $800."

[docs/installation.md](docs/installation.md) has the full steps for each client: install, update, uninstall, cloud uploads, the manual skill fallback and the optional Firecrawl setup. [docs/compatibility.md](docs/compatibility.md) records what has been tested.

## Spouse onboarding

1. To contribute changes, the repo owner adds the other person as a collaborator under GitHub **Settings → Collaborators**. Use their own account, and confirm it is the right one before you invite them. To only *use* the plugin from a public repo, no GitHub account is needed for the Quickstart.
2. On each machine, they follow the Quickstart. People who do not use a terminal can upload the skill zip to claude.ai instead (see [docs/installation.md](docs/installation.md#claudeai-web-desktop-mobile-chat-and-claude-code-on-the-web--untested)).
3. Optional: they copy [the example preferences](plugins/commerce/skills/worthwhile/assets/preferences.example.md) to `~/.lifeops/preferences.md` and fill in only their own section. This file stays out of the repo. See [docs/privacy.md](docs/privacy.md).
4. Cloud accounts (claude.ai, ChatGPT) do not sync with each other. Each person adds the plugin to each of their own accounts.

## Repository layout

```text
.agents/plugins/marketplace.json     Codex catalog
.claude-plugin/marketplace.json      Claude Code catalog (Codex can also read it)
plugins/commerce/                    the Commerce plugin (manifests + canonical skill)
docs/                                installation, compatibility, privacy, contributing
scripts/validate.py                  structural, secret and privacy checks (stdlib)
scripts/package.py                   builds the claude.ai upload zips into dist/
scripts/smoke.py                     behaviour scenarios against an installed harness
tests/                               unit tests, scenarios, fictional fixtures, results
```

## Maintenance

Before every commit, run `python3 scripts/validate.py && python3 -m unittest discover -s tests`. For each release, bump the version in every manifest; installed copies do not update until you do. Change the source registries only through reviewed commits. [docs/contributing.md](docs/contributing.md) has the details.
