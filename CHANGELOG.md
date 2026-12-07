# Changelog

## Unreleased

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
