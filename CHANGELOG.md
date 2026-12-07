# Changelog

## Unreleased

- Docs: install steps for other Agent Skills clients (GitHub Copilot, Gemini CLI, OpenCode, Goose, Amp, Windsurf, Cursor) using each client's installer or a git clone into `~/.agents/skills` (`gh skill install` is an optional shortcut); ChatGPT skill upload for eligible plans; a single-file `worthwhile-instructions-<ver>.md` (built by `package.py`) for chat apps without skill support.
- Docs: replace the spouse-onboarding section with plain claude.ai steps. claude.ai can add the marketplace straight from GitHub and keep it updated; the skill-only route is still a zip upload. Nobody needs repo access to use the plugin.

## 0.2.0 — 2026-12-07

- **First-run setup** (`references/setup.md`):
  - When no profile exists, Worthwhile asks once for market, city or metro, memberships held, and whose profile it is.
  - It never blocks the task and never guesses a location.
  - With consent, it saves the answers to `~/.lifeops/preferences.md`. If it can't write files, it gives the user a block to paste into the app's memory instead.
  - Local retailers are discovered during the first deal hunt, dated, and re-checked after six months.
- **Per-session capability check:** each research or deal answer starts with a line listing the tools actually available. This is never saved, because tools differ by device. Computer use is explicitly out of scope.
- New `first-run-setup` behaviour scenario.
- `scripts/smoke.py --plugin-dir` tests an unreleased checkout in Claude Code.
- The unit tests (`tests/test_validate.py`) are folded into `scripts/validate.py`: it now checks that the skill still states its key rules and self-tests its own checks. One command, no test suite.

- Prepare for a public repo: add an MIT licence; make the example profile, tax example, test fixture and NFM row location-neutral (deviation: the bootstrap spec named a specific metro as the default example); quickstart uses `owner/repo` for both CLIs.
- Docs: record the private-GitHub install results. Codex needs the SSH URL, or `gh auth setup-git` for HTTPS.

## 0.1.0 — 2026-12-07

This is the first version. It is structurally validated and smoke-tested. It has not yet been used for a real purchase.

- **LifeOps marketplace:** catalogs for Claude Code (`.claude-plugin/marketplace.json`) and Codex (`.agents/plugins/marketplace.json`).
- **Commerce plugin:** includes a manifest for each harness.
- **Worthwhile skill:**
  - Four phases: research, alignment, deal hunting on an approved shortlist, and optional monitoring.
  - Deal hunting waits for approval. Deal-only requests skip straight to it.
  - Rules that keep cash due separate from effective cost.
  - A policy covering prompt injection and privacy.
  - Registries of trusted sources and retailers. Their URLs were checked on 2026-12-07.
  - Templates for comparisons and purchase records, plus a sanitized example of preferences.
- **Tooling:**
  - `scripts/validate.py` checks structure, secrets and privacy.
  - `scripts/package.py` builds the zip files for upload to claude.ai.
  - `scripts/smoke.py` runs behaviour scenarios against Claude Code or Codex.
  - 20 unit tests.
