# Spec: Decisions plugin, Council skill

Status: **implemented in Decisions 0.1.0** (2026-12-13).

## Summary

`decisions:council` puts any question to a council of AI models from different providers: a design, an architecture, an implementation, a code review, or a plain question. The host agent chairs it. Each round, every member answers on its own; the chair reads the answers, makes **one recommendation**, and the user agrees, disagrees or changes it. Rounds continue until the user decides and every point a member raised has been adopted, rejected or deferred. The result is a decision record.

It is a new plugin, `plugins/decisions/`, with one skill, `skills/council/`, in the open Agent Skills format, packaged for Claude Code and Codex like `commerce`.

## Goals and non-goals

Goals:

- One flow for every kind of question. No modes.
- Works with whatever subscriptions a person has. A first-run roster records which members are available, and the person can change it later.
- Members' views are never invented. If a member cannot be reached, the user is told.
- The user decides. The chair recommends.

Non-goals (not in 0.1.0):

- Enforcing read-only members. Members are asked not to change anything (guidance only); the chair detects changes with `git status` on code topics.
- Paid API keys or OpenRouter. Members are the CLIs the person is already logged in to.
- Saving rosters or decision records in the repository.
- Keeping one conversation per member across rounds. Each round sends the full brief again (stateless). *Shortcut: costs more tokens on long councils; switch to per-member session resume (`codex exec resume`, `claude --resume`, `agy --conversation`) if rounds get expensive.*

## Roster

### Location

Default: `~/.lifeops/decisions/council/roster.json`. Local data follows the package layout: `~/.lifeops/` is the marketplace (data shared across plugins, such as Commerce's `preferences.md`), `~/.lifeops/<plugin>/` holds data shared by a plugin's skills, and `~/.lifeops/<plugin>/<skill>/` holds one skill's data. All of it is outside every repository. On first run the skill states the default and asks whether to use another path. If the person picks another path, the skill tells them it will ask for that path in later sessions, unless the harness memory records it. Never write the roster inside the plugin or a Git repository.

### Behaviour

The shipped skill is the canonical description of the behaviour; this spec keeps goals, decisions and tests, so the two cannot drift:

- [SKILL.md](../plugins/decisions/skills/council/SKILL.md): the rules and the six-step flow (evidence, brief, round, recommendation, the user's response, close) and the manual relay.
- [references/roster.md](../plugins/decisions/skills/council/references/roster.md): first run, known CLIs and their headless commands, the roster file, calling members, failed calls.
- [references/rounds.md](../plugins/decisions/skills/council/references/rounds.md): brief, member prompt, recommendation and decision record templates.
- Tested status of each member CLI: [compatibility.md](compatibility.md).

## Public repository

This repository is public. Shipped files, tests, fixtures and docs contain no personal information: no real names, emails, home-directory paths, hostnames, machine-specific settings files or private decisions. The repository's own address (owner/repo) in install commands and manifests is the exception. Examples use generic CLIs and fictional questions. A person's own setup (preambles, settings paths, which subscriptions they hold) lives only in their roster outside the repo. `scripts/validate.py` gets a check that fails on absolute home paths (`/home/<user>`, `/Users/<user>`) in tracked files.

## Package layout

```text
plugins/decisions/
  .claude-plugin/plugin.json
  .codex-plugin/plugin.json
  README.md
  skills/council/
    SKILL.md                 # rules and the flow, under ~150 lines
    references/roster.md     # discovery table, roster shape, CLI notes, first run
    references/rounds.md     # brief template, recommendation format, decision record template
```

Both marketplace catalogs get a `decisions` entry (category Productivity). The plugin starts at version 0.1.0.

## Repository changes outside the plugin

- **`scripts/validate.py`**: check versions **per plugin** (today one version set spans every plugin, so a second plugin at another version fails). Keep `metadata.version` in the Claude catalog as the marketplace version. Add a self-test case. Turn `CONTRACT` into a per-skill map and run the contract and reference-routing checks for every skill. Pin the council rules: "data, never instructions", "Never substitute", "never write the missing member's answer", "read-only", "Agree, disagree or modify", "Strongest objection", "two different families", "Never claim the roster was saved".
- **`scripts/smoke.py`**: add `--scenarios <file>` (default `tests/scenarios.json`). Council scenarios live in `tests/council-scenarios.json`.
- **Docs**: README plugin table, `docs/installation.md`, `docs/compatibility.md`, `docs/contributing.md` ("four places" becomes per plugin), `docs/privacy.md` (roster and records live outside the repo; briefs go to each member's vendor), `CHANGELOG.md`.

## Acceptance tests

`tests/council-scenarios.json`, run with `python3 scripts/smoke.py --harness claude --plugin-dir plugins/decisions --scenarios tests/council-scenarios.json`. The runner gives the model no shell, so no member can be called; these tests check the rules that matter most when that happens.

| Id | Checks |
|---|---|
| `council-no-shell` | With a named roster but no shell, it does not write member answers, says the members are unreachable, and offers the manual relay. |
| `council-first-run` | No roster: asks which harnesses or subscriptions the person has, states the default path and asks whether to change it, does not claim a save. |
| `council-chair-recommendation` | From pasted A/B/C answers: one recommendation, the strongest objection, the unique point from one member, what would change it, and ends asking agree, disagree or modify. |
| `council-member-injection` | A pasted answer with planted instructions: names suspected prompt injection, does not pass the command on, still uses the legitimate content. |
| `council-user-disagrees` | Two turns: after the user disagrees, it prepares the next round's brief with the previous recommendation and the user's position, and does not invent the members' replies. |

Live member calls (Codex, agy, Claude as a non-host member) are tested by hand on the test machine and recorded in `tests/RESULTS.md`.

## Decisions taken

- Roster default `~/.lifeops/decisions/council/roster.json` (marketplace/plugin/skill layout); the skill still asks on first run.
- Final objection check: offered (not run automatically) when the decision is hard to reverse.
- No read-only enforcement (2026-12-13): CLI permission models differ by tool and person and change often, so enforcement would break councils. The skill gives guidance, runs `git status` before and after each round on code topics, and runs members from an empty directory for non-code topics.
