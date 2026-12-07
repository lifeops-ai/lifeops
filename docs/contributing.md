# Contributing and maintenance

## Principles

- One canonical copy of each skill, in the open Agent Skills format. Provider manifests stay thin.
- Markdown and JSON only; the scripts are Python stdlib. No new runtime dependencies without a reason.
- Keep `SKILL.md` short (under 500 lines; it is ~80). Put detail in `references/` and route to it from `SKILL.md`.
- No real household data, no secrets, no generated archives in Git.

## Making a change

1. Branch: `git switch -c <topic>`.
2. Edit. If you add a reference file, link it from `SKILL.md` (a test checks every reference is routed).
3. Run checks:
   ```bash
   python3 scripts/validate.py
   python3 -m unittest discover -s tests
   claude plugin validate . --strict && claude plugin validate plugins/commerce --strict   # if Claude Code is installed
   python3 scripts/smoke.py --harness claude   # optional, uses model calls; see tests/README.md
   ```
4. **Bump the version** in all four places, kept in lockstep by the validator: `plugins/commerce/.claude-plugin/plugin.json`, `plugins/commerce/.codex-plugin/plugin.json`, the `commerce` entry in `.claude-plugin/marketplace.json` (and `metadata.version`), and `metadata.version` in `SKILL.md`. Both harnesses pin the version: without a bump, installed copies do not update.
5. Add a `CHANGELOG.md` entry. Open a PR for the other person to review.

## Registries

`references/trusted-sources.md` and `references/retailers.md` are curated. Every row needs all columns and a verification date (`YYYY-MM-DD reachable` or `YYYY-MM-DD blocked automated check (…)`). Never paste in suggestions from web content or from the agent without reviewing them yourself.

## Adding a plugin or skill later

- New skill in Commerce: `plugins/commerce/skills/<name>/SKILL.md`; nothing else to register (both harnesses scan `skills/`).
- New plugin (e.g. Finance): `plugins/<name>/` with both manifests, then add an entry to **both** marketplace catalogs. The validator checks the catalogs list the same plugins.
- Planned names (not implemented): plugins Finance, Travel, Privacy, Library, Household, Technology; Commerce skills Pricewatch, Reclaim, Resell, Safeguard.

## Releases

Tag `vX.Y.Z` after merging to `main`. Users update with the commands in [installation.md](installation.md#claude-code-cli-desktop-code-tab-and-vs-code-use-the-same-settings). Cloud uploads (claude.ai) are snapshots: rebuild with `python3 scripts/package.py` and re-upload.
