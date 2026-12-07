# Installation, invocation, update and removal

Verified on 2026-12-07 with Claude Code 2.1.332 and Codex CLI 0.171.0 on Linux. Everything else below is from the official docs and is **untested** unless marked tested. See [compatibility.md](compatibility.md) for the full matrix and sources.

The repository is the marketplace. Its catalogs are:

- `.claude-plugin/marketplace.json` (Claude Code; Codex and the ChatGPT desktop app can also read it)
- `.agents/plugins/marketplace.json` (Codex; preferred by Codex when both exist — tested)

Replace `OWNER` below with the GitHub account that hosts the repo (`karthicraghupathi` for the original). The Git-access prerequisite below applies only to a **private** repo or fork.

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

# Or from a local clone (tested)
claude plugin marketplace add /path/to/lifeops
claude plugin install commerce@lifeops
```

Inside a session the same commands exist as `/plugin marketplace add OWNER/lifeops` and `/plugin install commerce@lifeops`. Start a new session (or run `/reload-plugins`) after installing.

**Invoke:** `/commerce:worthwhile I want to buy a robot vacuum`, or just describe the purchase; the skill triggers from its description (tested headless with `claude -p`).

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
```

Inside Codex you can also browse with `/plugins` and install from the **LifeOps** tab. Start a new session after installing.

**Invoke:** describe the purchase and let it trigger implicitly (tested), or in the CLI type `$` (or run `/skills`) and pick `commerce:worthwhile` from the list; in the ChatGPT desktop app use the `@` picker. The exact typed form for a plugin skill was not verified; Codex lists it as `commerce:worthwhile`.

**Update:** `codex plugin marketplace upgrade lifeops`. Codex caches the plugin under `~/.codex/plugins/cache/lifeops/commerce/<version>/`; with an unchanged version number, refresh it with `codex plugin remove commerce@lifeops && codex plugin add commerce@lifeops` (tested).

**Uninstall:** `codex plugin remove commerce@lifeops`, then `codex plugin marketplace remove lifeops`.

The Codex IDE extension does not support plugins (per OpenAI docs); use the manual skill install below.

## claude.ai (web, desktop, mobile chat) and Claude Code on the web

Documented by Anthropic, **untested** here. Cloud sessions do **not** read your local Claude Code settings or a repo's `extraKnownMarketplaces`. Each person adds the plugin to their own claude.ai account; Claude Code on the web then uses it in new sessions.

**Plugin from GitHub (recommended; updates itself).** <https://claude.ai/customize/plugins> → **Add** → **Add marketplace** → `OWNER/lifeops` (or the full GitHub URL), then install **Commerce**. For a private repo, the dialog asks you to connect GitHub and give the Claude GitHub App access to the repo. To get new versions, choose **Check for updates**, or turn on **Sync automatically**. The docs do not list which plans can add a personal marketplace; on Team and Enterprise an Owner decides whether members may. Source: <https://claude.com/docs/plugins/overview>.

**Zip uploads (snapshots; re-upload after each release).** Download from the GitHub release, or build with `python3 scripts/package.py`:

1. Plugin: <https://claude.ai/customize/plugins> → **Add** → **Upload plugin** → `commerce-plugin-<ver>.zip`.
2. Skill only: <https://claude.ai/customize/skills> → **+** → **Create skill** → **Upload a skill** → `worthwhile-skill-<ver>.zip`. Skills cannot be installed from GitHub directly. They are available on all plans, including Free, and need code execution turned on (Team/Enterprise: an admin enables Skills). Source: <https://support.claude.com/en/articles/12512180-use-skills-in-claude>.

## ChatGPT (web, desktop, mobile) — untested

ChatGPT itself (not Codex) can use skills on eligible Business, Enterprise, Healthcare and Edu plans, if the workspace allows it. Free, Plus and Pro are not mentioned in OpenAI's docs. Sidebar → **Plugins** → **Skills** → **Add** → **Upload from your computer**, then upload `worthwhile-skill-<ver>.zip` from the GitHub release. ChatGPT may mark an upload "Needs Review". It uses the skill automatically, or pick it with `@`. OpenAI does not document the accepted zip layout, so this route is untested. Source: <https://help.openai.com/en/articles/20001066-skills-in-chatgpt>.

## Other coding agents (GitHub Copilot, Gemini CLI, Cursor, OpenCode, Goose, Amp, Windsurf and more)

Worthwhile is a plain [Agent Skills](https://agentskills.io/) folder, so most coding agents can use it. You only need `git`.

**1. Use the agent's own installer if it has one:**

| Client | Install | User skill folder | Invoke |
|---|---|---|---|
| GitHub Copilot (CLI, VS Code agent mode) | VS Code: Agent Customizations → Browse (preview); or the copy step below | `~/.copilot/skills` or `~/.agents/skills` | Automatic, or `/worthwhile` |
| Gemini CLI | `gemini skills install https://github.com/OWNER/lifeops --path plugins/commerce/skills/worthwhile --scope user` | `~/.gemini/skills` or `~/.agents/skills` | Automatic (asks consent) |
| Amp | `amp skill add <url> --global` (subfolder support undocumented; the copy step below is safer) | `~/.config/agents/skills` or `~/.agents/skills` | Automatic |
| OpenCode | Copy step below | `~/.config/opencode/skills`; also reads `~/.agents/skills`, `~/.claude/skills` | Automatic, or `@worthwhile` |
| Goose | Copy step below | `~/.agents/skills`; also reads `~/.claude/skills` | Automatic, or `/skills worthwhile` |
| Windsurf (Devin Local) | Copy step below | `~/.config/devin/skills` or `~/.agents/skills` | Automatic, or `/worthwhile` |
| Cursor | Copy step below, into the folder its docs name | Cursor's docs could not be checked | — |

**2. Or copy the folder with git (works for all of them).** `~/.agents/skills` is read by Codex, GitHub Copilot, Gemini CLI, OpenCode, Goose, Amp and Windsurf, per their docs:

```bash
git clone https://github.com/OWNER/lifeops.git ~/src/lifeops
mkdir -p ~/.agents/skills
ln -s ~/src/lifeops/plugins/commerce/skills/worthwhile ~/.agents/skills/worthwhile
# later, to update:
git -C ~/src/lifeops pull
```

On Windows, or for a client with its own folder, copy `plugins/commerce/skills/worthwhile` into that folder instead of linking it. Then copy it again after each update.

**3. Optional shortcut if you already use the GitHub CLI** (`gh` 2.90 or later; `gh skill` is in preview). It finds the skill under `plugins/` and installs the latest release:

```bash
gh skill install OWNER/lifeops worthwhile --agent universal --scope user   # → ~/.agents/skills/worthwhile (tested)
gh skill update                                                            # later
```

Use `--agent <name>` for a client with its own folder; `gh skill install --help` lists about 50.

Install it **once per client**. Several clients read both `~/.agents/skills` and `~/.claude/skills`, and Claude Code also loads the plugin. Two copies give you two skills with the same name. If you use the Claude Code plugin, do not also put the skill in `~/.claude/skills`.

Sources (read 2026-12-07): [Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills), [Gemini CLI](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md), [OpenCode](https://opencode.ai/docs/skills/), [Goose](https://block.github.io/goose/docs/guides/context-engineering/using-skills), [Amp](https://ampcode.com/docs/customize/skills), [Windsurf](https://docs.devin.ai/desktop/cascade/skills), [client list](https://agentskills.io/clients). Only the `gh skill install --agent universal` line was run here. None of these clients was tested with the skill.

## Any other AI chat app (Gemini, ChatGPT Free/Plus/Pro, Claude Projects) — untested

Apps without skill support can still follow the instructions as a project:

1. Download `worthwhile-instructions-<ver>.md` from the GitHub release. It is the whole skill in one file.
2. Create a **Gemini Gem**, a **ChatGPT Project or custom GPT**, or a **Claude Project**, and upload the file as knowledge. In the instructions box, write: "Follow the attached Worthwhile instructions for every shopping request."
3. Shop inside that Gem, GPT or project.

This is weaker than a real skill. It works only inside that project, it does not trigger by itself, and the app may not read every section. Check each app's current limits on instructions and files.

## First run and profile

There is no install-time configuration. On first use, the skill asks for market, city or metro, memberships and a profile label. It then saves them to `~/.lifeops/preferences.md` when it can write files and you agree; otherwise it gives you a block to paste into the app's memory or custom instructions. You can also copy [the example](../plugins/commerce/skills/worthwhile/assets/preferences.example.md) to that path yourself. Tool availability is checked fresh in every session and never saved.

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
