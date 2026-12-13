# Installation, invocation, update and removal

Verified on 2026-12-07 with Claude Code 2.1.332 and Codex CLI 0.171.0 on Linux. Everything else below is from the official docs and is **untested** unless marked tested. See [compatibility.md](compatibility.md) for the full matrix and sources.

The repository is the marketplace. Its catalogs are:

- `.claude-plugin/marketplace.json` (Claude Code; Codex and the ChatGPT desktop app can also read it)
- `.agents/plugins/marketplace.json` (Codex; preferred by Codex when both exist — tested)

Replace `OWNER` below with the GitHub account that hosts the repo (`lifeops-ai` for the original). The Git-access prerequisite below applies only to a **private** repo or fork.

## Prerequisite (private repos only): Git access

A **public** repo needs no setup: skip this section. For a private repo or fork, both CLIs fetch the marketplace with your machine's own Git credentials. Neither CLI has a token field. Any of these works:

- **SSH:** your key loads without a passphrase prompt and github.com is in `known_hosts`. Use the `git@github.com:OWNER/lifeops.git` form.
- **HTTPS with a credential helper:** for example Git Credential Manager (ships with Git for Windows and GitHub Desktop), or the GitHub CLI's `gh auth login && gh auth setup-git`.

Setting `GITHUB_TOKEN` alone does **not** authenticate Claude Code's background marketplace updates; it only works through a credential helper.

## Claude Code (CLI; desktop Code tab and VS Code use the same settings)

```bash
# From GitHub (private repo; tested over SSH — Claude Code probes SSH first, then HTTPS)
claude plugin marketplace add OWNER/lifeops
claude plugin install commerce@lifeops
claude plugin install decisions@lifeops   # Council skill (optional)

# Or from a local clone (tested)
claude plugin marketplace add /path/to/lifeops
claude plugin install commerce@lifeops
```

Inside a session the same commands exist as `/plugin marketplace add OWNER/lifeops` and `/plugin install commerce@lifeops`. Start a new session (or run `/reload-plugins`) after installing.

**Invoke:** `/commerce:worthwhile I want to buy a robot vacuum`, or just describe the purchase; the skill triggers from its description (tested headless with `claude -p`). Council: `/decisions:council <question>`, or say "council" or "ask the council".

**Update:** third-party marketplaces do not auto-update by default.

```bash
claude plugin marketplace update lifeops
claude plugin update commerce@lifeops
```

The plugin pins `version` in its manifest, so you receive changes only when the version string changes (see [contributing.md](contributing.md)). Auto-update can be turned on per marketplace in `/plugin` → Marketplaces.

**Uninstall:** `claude plugin uninstall commerce@lifeops`, then optionally `claude plugin marketplace remove lifeops` (removing the marketplace also uninstalls its plugins).

## Codex CLI (tested) and the ChatGPT desktop app (untested)

```bash
codex plugin marketplace add git@github.com:OWNER/lifeops.git   # SSH (tested with the private repo)
# or: codex plugin marketplace add OWNER/lifeops   (HTTPS; private repos need a credential helper, else "could not read Username")
# or: codex plugin marketplace add /path/to/lifeops
codex plugin add commerce@lifeops
codex plugin add decisions@lifeops        # Council skill (optional)
```

Inside Codex you can also browse with `/plugins` and install from the **LifeOps** tab. Start a new session after installing.

**Invoke:** describe the purchase and let it trigger implicitly (tested), or in the CLI type `$` (or run `/skills`) and pick `commerce:worthwhile` from the list; in the ChatGPT desktop app use the `@` picker. The exact typed form for a plugin skill was not verified; Codex lists it as `commerce:worthwhile`.

**Update:** `codex plugin marketplace upgrade lifeops`. Codex caches the plugin under `~/.codex/plugins/cache/lifeops/commerce/<version>/`; with an unchanged version number, refresh it with `codex plugin remove commerce@lifeops && codex plugin add commerce@lifeops` (tested).

**Uninstall:** `codex plugin remove commerce@lifeops`, then `codex plugin marketplace remove lifeops`.

The Codex IDE extension does not support plugins (per OpenAI docs); use the manual skill install below.

## claude.ai (web, desktop, mobile chat) and Claude Code on the web

Documented by Anthropic, **untested** here. Cloud sessions do **not** read your local Claude Code settings or a repo's `extraKnownMarketplaces`. Each person adds the plugin to their own claude.ai account; Claude Code on the web then uses it in new sessions.

**Plugin from GitHub (recommended; updates itself).** <https://claude.ai/customize/plugins> → **Add** → **Add marketplace** → `OWNER/lifeops` (or the full GitHub URL), then install **Commerce** and **Decisions**. Council cannot call other models from claude.ai (no shell), so it runs as a manual relay there: you paste its member text into each tool and paste the answers back. For a private repo, the dialog asks you to connect GitHub and give the Claude GitHub App access to the repo. To get new versions, choose **Check for updates**, or turn on **Sync automatically**. The docs do not list which plans can add a personal marketplace; on Team and Enterprise an Owner decides whether members may. Source: <https://claude.com/docs/plugins/overview>.

**Zip uploads (snapshots; only when the GitHub route is not available, for example a plan that cannot add plugins).** Build one with `python3 scripts/package.py`. Re-upload after each new version.

1. Plugin: <https://claude.ai/customize/plugins> → **Add** → **Upload plugin** → `commerce-plugin-<ver>.zip` or `decisions-plugin-<ver>.zip`.
2. Skill only: <https://claude.ai/customize/skills> → **+** → **Create skill** → **Upload a skill** → `worthwhile-skill-<ver>.zip` or `council-skill-<ver>.zip`. Skills cannot be installed from GitHub directly. They are available on all plans, including Free, and need code execution turned on (Team/Enterprise: an admin enables Skills). Source: <https://support.claude.com/en/articles/12512180-use-skills-in-claude>.

## ChatGPT (web, desktop, mobile) — untested

ChatGPT itself (not Codex) can use uploaded skills on eligible Business, Enterprise, Healthcare and Edu plans, if the workspace allows it. Sidebar → **Plugins** → **Skills** → **Add** → **Upload from your computer**, with a skill zip (see the zip route above). Source: <https://help.openai.com/en/articles/20001066-skills-in-chatgpt>.

## Other tools (GitHub Copilot, Gemini CLI, Cursor, OpenCode and others)

Worthwhile and Council are standard [Agent Skills](https://agentskills.io/), in the folders `plugins/commerce/skills/worthwhile` and `plugins/decisions/skills/council`. Install them the way your tool installs skills. Most tools read `~/.agents/skills`, so this usually works:

```bash
git clone https://github.com/OWNER/lifeops.git ~/src/lifeops
mkdir -p ~/.agents/skills
ln -s ~/src/lifeops/plugins/commerce/skills/worthwhile ~/.agents/skills/worthwhile
ln -s ~/src/lifeops/plugins/decisions/skills/council ~/.agents/skills/council
# update later with: git -C ~/src/lifeops pull
```

Install it once per tool. A tool that reads several skill folders, or Claude Code with the plugin installed, would otherwise see two skills with the same name.

## First run, profile and roster

There is no install-time configuration. On first use, the skill asks for market, city or metro, memberships and a profile label. It then saves them to `~/.lifeops/preferences.md` when it can write files and you agree; otherwise it gives you a block to paste into the app's memory or custom instructions. You can also copy [the example](../plugins/commerce/skills/worthwhile/assets/preferences.example.md) to that path yourself. Tool availability is checked fresh in every session and never saved.

**Council:** no install-time configuration either. On first use it asks which AI tools or subscriptions you have, detects the CLIs on your `PATH` and their login status, and with your consent saves a roster to `~/.lifeops/decisions/council/roster.json` (it asks whether to use another path). Each member is the headless command you use for that CLI. See the skill's `references/roster.md` for starting points. Decision records go to the reply, a PR description, or with consent `~/.lifeops/decisions/council/records/`.

## Optional: Firecrawl (web retrieval fallback)

Worthwhile works with native search and fetch alone. Firecrawl helps with JavaScript-heavy or bot-protected pages. It is a third-party service: the URLs and queries you send go to Firecrawl. Free plan: 1,000 credits/month, no card (pricing page, 2026-12-07); scrape costs 1 credit per page, search 2 credits per 10 results. Each person uses their own account and key.

Hosted server (no local process). Never put a key in the URL; use a header or OAuth:

```bash
# Claude Code, OAuth (browser sign-in on first use)
claude mcp add --transport http firecrawl https://mcp.firecrawl.dev/v2/mcp-oauth

# Claude Code, API key header. Note: the shell expands the variable, so the key is
# written into your Claude Code user config (~/.claude.json). Prefer OAuth above.
claude mcp add --transport http firecrawl https://mcp.firecrawl.dev/v2/mcp \
  --header "Authorization: Bearer $FIRECRAWL_API_KEY"

# Codex: hosted server; the key is read from the environment variable at runtime,
# not stored in ~/.codex/config.toml
codex mcp add firecrawl --url https://mcp.firecrawl.dev/v2/mcp --bearer-token-env-var FIRECRAWL_API_KEY
```

The endpoint URLs come from the Firecrawl docs and the flags from `claude mcp add --help` / `codex mcp add --help` (Claude Code 2.1.332, Codex 0.171.0). The commands were **not executed** during implementation (no key was used). The plugin deliberately ships no `.mcp.json`: an MCP server inside the plugin would start for everyone who installs it and would need a key. Local MCP servers are not reachable from cloud clients.

## Optional: RTINGS and Keepa data tools

Two optional MCP servers give Worthwhile structured data. Both are third-party projects, **untested here** (vetted from their READMEs on 2026-12-07). Worthwhile works without them.

- **RTINGS** (`rtings-mcp`, needs Python 3.12+ and `uv` installed for `uvx`, no key): lab test data for research. Paywalled values come back empty and are reported as not available.
- **Keepa** (`keepa-mcp`, unofficial, needs Node 18+ and a paid Keepa API key): Amazon price history, used at deal time. Amazon only. It sends the key in the URL query string to api.keepa.com.

```bash
# Claude Code
claude mcp add rtings -- uvx rtings-mcp@<version>
# -e stores the key in your Claude Code config file.
claude mcp add keepa -e KEEPA_API_KEY="$KEEPA_API_KEY" -- npx -y keepa-mcp@<version>

# Codex (--env writes the key into ~/.codex/config.toml)
codex mcp add rtings -- uvx rtings-mcp@<version>
codex mcp add keepa --env KEEPA_API_KEY="$KEEPA_API_KEY" -- npx -y keepa-mcp@<version>
```

The flags match `claude mcp add --help` and `codex mcp add --help`; the commands were **not executed**. The plugin ships no MCP config on purpose: a bundled server would start for everyone and Keepa needs a paid key. The skill only makes read-only calls.

Safety notes:

- These servers run third-party code on your machine with your user permissions. Replace `<version>` with the version you reviewed, pin it as shown, and re-review before upgrading.
- Set `KEEPA_API_KEY` in your shell first (not typed into the command), so the key stays out of shell history. The commands still store it in plain text in the harness config. Rotate it if it leaks.
- Deny write and sign-in tools in your harness permission settings. In Claude Code, add `mcp__rtings__rt_sign_in` and `mcp__rtings__rt_auth_status` to `permissions.deny` (rule form `mcp__<server>__<tool>`; check the current Claude Code permissions docs). Other harnesses: use their own deny list.
- Local MCP servers are not reachable from cloud clients (claude.ai, Claude Code on the web).
