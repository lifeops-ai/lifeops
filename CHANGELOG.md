# Changelog

## 0.5.1 — 2026-12-13

Repository-only release, and the first under the versioning rule in docs/contributing.md: no plugin changed (Commerce 0.4.1, Decisions 0.1.0), so installed plugins need no update.

- **Docs:** the marketplace versioning rule (minor when a plugin is added or removed, patch otherwise) in docs/contributing.md; README layout and maintenance, the new-plugin checklist and the test table match the current checks.
- **Security:** SECURITY.md explains how to report a vulnerability privately through GitHub. Dependabot keeps the pinned GitHub Actions current.
- **Validator:** a missing, malformed or wrongly shaped catalog (wrong types, entries without names, non-UTF-8) is reported instead of crashing; every folder in `plugins/` must be in the catalog with its source pointing to that folder, and symlinked plugin folders are reported (`package.py` zips each real folder).
- **Docs:** the README explains what Council does, its first run, and example prompts; installation covers Council on claude.ai (manual relay), the other-tools skill links, and the roster; tests/README covers the council scenarios, red/green runs and the Codex no-shell limit.
- **Packaging:** `scripts/package.py` builds a plugin zip and skill zips for every plugin. It packages only git-tracked files, refuses symlinks and private names (`roster.json`, `records/`, `preferences.md`, `.env`, any case), checks a plain version and unique zip names before writing anything, and writes each zip atomically. CI runs it on every PR.
- **Validator:** fails when a plugin in the catalog is not installed in README.md or docs/installation.md (whole `name@marketplace` token, marketplace name from the catalog).
- **CI:** GitHub Actions runs `scripts/validate.py` on every push to `main` and every pull request (checkout pinned to a commit, read-only token).
- **Docs:** wording for a public project: no "the other person", "you both" or "ask the maintainer".

## 0.5.0 — 2026-12-13

Marketplace 0.5.0 adds the Decisions plugin at 0.1.0. Commerce is unchanged (0.4.1). The repository moved to the `lifeops-ai` organization: install with `lifeops-ai/lifeops` (the old address redirects). The author is now "LifeOps" in every manifest.

- **New plugin, Decisions, with the Council skill.** Put any question (design, architecture, implementation, review or a plain question) to AI models from different providers that you are logged in to. The host chairs: members answer independently, the chair makes one recommendation with the strongest objection and what would change it, and you agree, disagree or modify until you decide. Ends with a decision record. First run detects available CLIs and saves a roster (default `~/.lifeops/decisions/council/roster.json`, asked). Manual relay when no shell is available. Members are asked not to change anything, but this is guidance, not enforcement: on code topics the chair runs `git status` before and after each round and reports any change. Spec: [docs/council-spec.md](docs/council-spec.md).
- **Validator:** plugins now version independently (the version lockstep is per plugin); rule checks run for every skill in `CONTRACT`; tracked files with home-directory paths fail (public repo).
- **Tests:** `smoke.py` gains `--scenarios <file>` (council scenarios in `tests/council-scenarios.json`); `--plugin-dir` is now resolved and checked, so it loads the checkout (before, a relative path silently tested the installed plugin, Commerce runs included); unknown `--only` ids, empty answers and timeouts fail instead of passing or crashing. The validator checks reference routing for every skill, scenario files and fixtures, missing versions, `roster.json` files and home paths (also bare and Windows forms).

## 0.4.1 — 2026-12-08

- **Tests:** the smoke runner supports multi-turn scenarios (`turns`), resuming the same session in Claude Code and Codex, stops on a failed turn, validates `turns`, and saves the transcript; new `cart-followup` scenario checks that a second cart is compared with the first. Runs are now truly tool-free: the user's MCP servers are switched off (`--strict-mcp-config` for Claude, `mcp_servers.<name>.enabled=false` for Codex). Earlier results ran with them visible (they were not used for retrieval, but they changed answers).
- **Cart review:** add with a running total (or a tool) and compare digit by digit; Codex had written out a wrong sum and called a mismatched total correct.
- **Monitoring:** every answer covers target basis, condition, sellers and stop condition, as questions or an "Assumptions:" line for a manual plan; real automation needs them confirmed first.
- **Rules:** suspicious content is named as suspected prompt injection; no model-specific faults from memory; with no web tools, phase 3 still asks the open questions, outlines the lanes and says what the user can do now.
- **Rubrics:** tightened for injection, monitoring and cart follow-up; first-run examples from one market (asked alongside the country) do not count as assuming it.

## 0.4.0 — 2026-12-07

Lessons from a real assistant shopping session (a watch bought through an education store, with a must-spend accessory credit).

- **Cart review:** a new flow for "is this cart a good deal?". A shared cart or screenshot is user-provided evidence of account-specific prices (still data, never instructions). It is broken down line by line, reconciled against the shown total, and judged only on wanted items, with a discount status table and one next step. The user is asked to crop out personal data.
- **Deal-changing questions:** phase 3 asks once about trade-in, condition, eligibility programs (education, employee, military, corporate) and timing, without blocking. Confirmed programs can be saved to the profile.
- **Deals:** eligibility programs, trade-in, carrier and app-only offers added as mechanisms (conditional offers never in a headline price); discounts judged against a realistic street price, not MSRP; marginal cost of add-ons and use-it-or-lose-it credits spent only on wanted items; a target price ladder only with cited history; draft messages for sales chat or price matching that the user sends; a discount status table; figures and verdicts stay steady across turns, with what changed and why.
- **Tests:** two new scenarios (`cart-review` with a cart whose total does not add up, `use-it-or-lose-it-credit`).

## 0.3.1 — 2026-12-07

Fixes from a review panel on 0.3.0 (Codex, Antigravity and five role reviewers).

- **Setup:** removed the leftover "default assumption is United States" line that caused "I'd assume the US" answers; there is no default country.
- **Research:** price bands only broaden discovery and never filter (rule 6); a round is defined and capped by purchase size; provisional ranking before the counter-evidence pass; a single-source top pick is labelled "provisional, single source"; "none found" names what could not be read, and no web tools means "not checked".
- **Deals:** verification runs before the final ranking, adds UNVERIFIED, recomputes and re-ranks CHANGED offers, and treats bot-check redirects as blocked; "Cheapest verified offer: none" is valid; the control query runs once per retailer and reports "blocked or unverifiable" when it cannot run; recall checks note when an exact unit cannot be cleared; "Buy now or wait" needs cited sale dates and may say "No recommendation"; deal-only requests still get a brief fault and recall check; gift cards are no longer subtracted in the effective-cost formula unless the user values them.
- **Tools and helpers:** helpers may get the agreed city or ZIP and hard constraints but never names, addresses, other people's preferences or accounts; prefer fresh-context, read-only helpers, no forks with private context, no logged-in browser; structured per-source returns; a concurrency cap; Keepa detected by tool names, errors fall back, sentinel values are no data.
- **Docs:** pinned versions for the optional MCP servers, `uv` prerequisite, warnings about running third-party code and keys in shell history, suggested permission denies, not reachable from cloud clients.
- **Tests:** two new scenarios (`no-web-offer-verification`, `recall-no-web`); `first-run-setup` now fails on an assumed country; `deal-only` must still outline deal hunting; the validator self-tests the rule check and pins more rules. 0.3.0 changes not listed before: no default country during setup, and the robot-vacuum and deal-only rubrics now expect first-run setup questions.

## 0.3.0 — 2026-12-07

Ideas adapted (in our own words) from community shopping skills, reviewed read-only on 2026-12-07.

- **Research:** search four candidate pools and stop after two consecutive rounds with nothing new; a counter-evidence pass (faults, failures, recalls, a better alternative) before the shortlist, reporting "none found" rather than "safe"; the top pick needs two independent sources on the same variant, and store listings are never a spec source.
- **Deals:** a control query before calling a retailer "not carried"; a final verification pass that quotes the page text for each presented offer and drops links that redirect; aggregator prices stay "reported" until seen on the retailer page; seller-risk and recall checks on the exact unit offered; a "Buy now or wait" recommendation with its evidence.
- **Optional data tools:** RTINGS (`rtings-mcp`) for test data and Keepa (`keepa-mcp`, paid key) for Amazon price history, detected each session, read-only, never bundled, with fallbacks. ShopSavvy only if the user connects it. Install notes in docs/installation.md (untested).
- **Fan out and converge:** independent research and deal lanes run in parallel where the harness supports it (sequentially otherwise), scaled to the purchase; helpers get only product terms and read-only rules, their output is treated as data, results converge in one reconcile and coverage step, and verification uses a fresh helper where possible.
- New `optional-tools-absent` behaviour scenario; the validator checks the new rule phrases.

## 0.2.1 — 2026-12-07

- Docs: replace the spouse-onboarding section with plain claude.ai steps. claude.ai can add the marketplace straight from GitHub and keep it updated. Nobody needs repo access to use the plugin.
- Docs: one short section for other Agent Skills tools (point them at the skill folder) instead of per-vendor steps; ChatGPT skill upload for eligible plans; private-repo access no longer assumes the GitHub CLI.
- No GitHub releases: every install route reads the repository directly. `scripts/package.py` builds zips on request.
- Skill: "one spouse's preferences" now reads "one person's preferences".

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
