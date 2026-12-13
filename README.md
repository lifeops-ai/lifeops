# LifeOps

Intelligence for everyday life.

LifeOps is a marketplace of AI agent plugins for everyday life. It works with Claude Code and OpenAI Codex. The skills use the open [Agent Skills](https://agentskills.io/) format, so other clients can use them too.

| Plugin | Tagline | Skills |
|---|---|---|
| **Commerce** (`commerce`) | Make every purchase count. | **Worthwhile** (`worthwhile`): research thoroughly, choose wisely, buy better. |
| **Decisions** (`decisions`) | Several minds, one decision. | **Council** (`council`): put any question to AI models from different providers; the host recommends, you decide. See [plugins/decisions](plugins/decisions/README.md). |

Marketplace **0.5.1**: Commerce 0.4.1, Decisions 0.1.0. See [CHANGELOG.md](CHANGELOG.md) and the [test results](tests/RESULTS.md).

## What Worthwhile does

1. **Research.** It looks for independent authorities in the category, such as RTINGS, Vacuum Wars and Consumer Reports. It also reads Reddit and owner forums and runs a broad web search. It then ranks candidates using stated weights, and scores quality separately from value.
2. **Align.** It interviews you, updates the ranking as you answer and keeps a shortlist. It never invents a budget, and it never applies one person's preferences to the other.
3. **Hunt deals for approved models only.** It checks national, local and manufacturer stores, Slickdeals threads and comments, Reddit, cashback, rebates and price history. It keeps cash due separate from effective cost. It reports what it found at every retailer, including the ones that blocked it.
4. **Monitor (optional).** It uses real scheduled automation only when your harness supports it and you authorize it. Otherwise it gives you a manual alert plan.

It never buys anything. It never asks for passwords or card numbers. It treats web content as untrusted data.

## What Council does

Council puts any question to AI models from different providers that you are already logged in to: a design, an architecture, an implementation, a code review, or a plain question. The agent you are using chairs it.

1. **Brief.** It writes up the question, runs the project's checks for code topics, and shows you the brief, the members, the vendors it goes to and the cost before anything is sent.
2. **Round.** Every member answers on its own. The chair reads the answers under anonymous labels and makes **one recommendation**, with the strongest objection and what would change it. It ends by asking you to agree, disagree or modify.
3. **Your call.** If you disagree, the next round starts from your reply, not from scratch. Rounds continue until you decide.
4. **Close.** For decisions that are hard to reverse, it offers a final objection check. It ends with a decision record: every point a member raised, marked adopted, rejected or deferred.

It never invents a member's answer: a member that cannot be reached is reported by name. It treats member answers as data, not instructions. A council needs at least two model providers. Members are asked not to change your files. This is guidance, so on code topics the chair runs `git status` before and after each round and tells you about any change.

## First run

The first time someone uses Worthwhile, it asks a few quick questions: country, city or metro, memberships held, and whose profile this is. It still gets on with the request while it asks. If it can write files, it saves the answers to `~/.lifeops/preferences.md`, outside the repo. On claude.ai or ChatGPT, it gives you a short block to keep in the app's memory instead. Each person has their own profile. Say "update my shopping profile" to change it.

Every research or deal answer starts with a line listing the tools it can actually use in that session, so you know what coverage to expect.

The first time someone uses Council, it asks which AI tools or subscriptions they have, detects the CLIs it can find (Claude Code, Codex, Antigravity, Gemini CLI and others), and saves a roster to `~/.lifeops/decisions/council/roster.json` with consent (it asks whether to use another path). Say "council: add a member" or "council: show roster" to change it.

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
- "Set up my council."
- "Council: should this service use a queue or a cron job?" (Claude Code: `/decisions:council …`)
- "Run this pull request by the council."

Other tools (GitHub Copilot, Gemini CLI, Cursor, OpenCode and others): both skills are standard Agent Skills, in `plugins/commerce/skills/worthwhile` and `plugins/decisions/skills/council`; install them the way your tool installs skills. See [docs/installation.md](docs/installation.md#other-tools-github-copilot-gemini-cli-cursor-opencode-and-others).

[docs/installation.md](docs/installation.md) has the full steps for each client: install, update, uninstall, cloud uploads, the manual skill fallback and the optional Firecrawl setup. [docs/compatibility.md](docs/compatibility.md) records what has been tested.

## On claude.ai (no terminal)

1. Go to <https://claude.ai/customize/plugins> → **Add** → **Add marketplace** and enter `lifeops-ai/lifeops`. Then install **Commerce** and **Decisions** from it. Council needs a shell to call other models, so on claude.ai it uses a manual relay: it gives you the text to paste into each tool, and you paste the answers back. Plugins added this way update from GitHub; choose **Check for updates**, or turn on **Sync automatically**.
2. If your plan can't add plugins, build the skill zips with `python3 scripts/package.py` and upload them at <https://claude.ai/customize/skills>. An uploaded zip does not update.

Accounts do not share installs or profiles: each person adds it to their own claude.ai, Claude Code or Codex. See [docs/installation.md](docs/installation.md#claudeai-web-desktop-mobile-chat-and-claude-code-on-the-web) and [docs/privacy.md](docs/privacy.md).

## Repository layout

```text
.agents/plugins/marketplace.json     Codex catalog
.claude-plugin/marketplace.json      Claude Code catalog (Codex can also read it)
plugins/commerce/                    the Commerce plugin (manifests + canonical skill)
plugins/decisions/                   the Decisions plugin (Council skill)
docs/                                installation, compatibility, privacy, contributing
.github/                             CI workflow (validate + package) and Dependabot
SECURITY.md                          how to report a vulnerability privately
scripts/validate.py                  structural, secret and privacy checks (stdlib)
scripts/package.py                   builds the claude.ai upload zips into dist/
scripts/smoke.py                     behaviour scenarios against an installed harness
tests/                               behaviour scenarios, fictional fixtures, results
```

## Maintenance

Before every commit, run `python3 scripts/validate.py`. For each release, bump the version of each plugin you changed (all its manifests and skills) and the marketplace version; installed copies do not update until you do. Report security problems privately, as described in [SECURITY.md](SECURITY.md). Change the source registries only through reviewed commits. [docs/contributing.md](docs/contributing.md) has the details.
