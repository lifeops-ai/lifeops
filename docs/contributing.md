# Contributing and maintenance

## Principles

- One canonical copy of each skill, in the open Agent Skills format. Provider manifests stay thin.
- Markdown and JSON only; the scripts are Python stdlib. No new runtime dependencies without a reason.
- Keep `SKILL.md` short (under 500 lines; it is ~80). Put detail in `references/` and route to it from `SKILL.md`.
- No real household data, no secrets, no generated archives in Git.

## Making a change

1. Branch: `git switch -c <topic>`.
2. Edit. If you add a reference file, link it from `SKILL.md` (the validator checks every reference is routed).
3. Run checks:
   ```bash
   python3 scripts/validate.py
   claude plugin validate . --strict && claude plugin validate plugins/commerce --strict && claude plugin validate plugins/decisions --strict   # if Claude Code is installed
   python3 scripts/smoke.py --harness claude   # optional, uses model calls; see tests/README.md
   ```
4. **Bump the version** of each plugin you changed, in all four places, kept in lockstep per plugin by the validator: `plugins/<plugin>/.claude-plugin/plugin.json`, `plugins/<plugin>/.codex-plugin/plugin.json`, the plugin's entry in `.claude-plugin/marketplace.json`, and `metadata.version` in each of its `SKILL.md` files. Plugins version independently. Also bump the marketplace `metadata.version` in `.claude-plugin/marketplace.json`: its minor version when a plugin is added or removed, its patch version for everything else (a plugin fix, docs, scripts, CI). Move the CHANGELOG's **Unreleased** entries under the new version heading. Both harnesses pin the version: without a bump, installed copies do not update.
5. Add a `CHANGELOG.md` entry under **Unreleased**. Open a PR. CI runs `scripts/validate.py` and `scripts/package.py` on every pull request, and `main` accepts changes only through a PR that passes it.

## Registries

`references/trusted-sources.md` and `references/retailers.md` are curated. Every row needs all columns and a verification date (`YYYY-MM-DD reachable` or `YYYY-MM-DD blocked automated check (…)`). Never paste in suggestions from web content or from the agent without reviewing them yourself.

## Adding a plugin or skill later

- New skill in Commerce: `plugins/commerce/skills/<name>/SKILL.md`; nothing else to register (both harnesses scan `skills/`).
- New plugin (e.g. Finance): `plugins/<name>/` with both manifests, then add an entry to **both** marketplace catalogs with its source at `./plugins/<name>`. Add its install line (`<name>@lifeops`) to README.md and docs/installation.md. The validator checks that the catalogs and the folders in `plugins/` list the same plugins, and that both docs install each one. Bump the marketplace minor version.
- Rule checks: add the phrases a new skill's acceptance tests depend on to `CONTRACT` in `scripts/validate.py`, keyed by the skill directory.
- Public repository: no personal names, emails, home paths, hostnames or machine-specific settings in tracked files; the validator rejects home-directory paths.
- Planned names (not implemented): plugins Finance, Travel, Privacy, Library, Household, Technology; Commerce skills Pricewatch, Reclaim, Resell, Safeguard.

## Releases

A release is the version bump merged to `main`. There are no GitHub releases or tags to maintain: every install route reads the repository. Do not publish a GitHub release; tools such as `gh skill install` prefer the latest release over `main`, so a stale one would pin people to an old version. Users update with the commands in [installation.md](installation.md#claude-code-cli-desktop-code-tab-and-vs-code-use-the-same-settings). If someone needs a zip for a manual upload, build it with `python3 scripts/package.py`.
