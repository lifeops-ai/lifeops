# Roster: setup, members and changes

## Where it lives

Default: `~/.lifeops/decisions/council/roster.json`. Local LifeOps data follows the package layout: `~/.lifeops/` for data shared across plugins, `~/.lifeops/<plugin>/` for one plugin, `~/.lifeops/<plugin>/<skill>/` for one skill. Never write the roster inside the plugin or a Git repository.

## First run

1. Say no roster was found and where you looked. Say that a council needs members from at least two different families (model providers), counting the host.
2. **Always ask** which AI tools or subscriptions the user has and wants to seat, even when you detect CLIs or already know of some from context. Detection and context only suggest members; the user chooses.
3. **Can run shell commands:** look for the CLIs below on `PATH` and run each login check. Report only "logged in", "not logged in" or "not checked". Never print account names, emails or tokens, and never read credential files.
4. Show a table (member, family, read-only command, login status) of what you found and ask which members to seat. The user can add CLIs you did not detect.
5. State the default path and ask whether to change it. If they choose another path, tell them you will need it again in later sessions unless the harness memory keeps it.
6. With consent, write the file, then show its path and contents.
7. **Cannot run shell commands:** say so, and give the roster as a block to keep. Explain the manual relay (see SKILL.md).

## Known CLIs

Use no model flag: each CLI's default is the vendor's current flagship. Set effort to high where the CLI supports it. The Claude Code, Codex and Antigravity commands below were tested as members on 2026-12-13; the others are untested.

| CLI | Family | Login check | Read-only command (brief on stdin unless noted) |
|---|---|---|---|
| Claude Code `claude` | anthropic | `claude auth status`: read only the `loggedIn` field | `claude -p --strict-mcp-config --tools Read,Grep,Glob` |
| Codex `codex` | openai | `codex login status` | `codex exec --skip-git-repo-check -s read-only -c model_reasoning_effort="high" -` |
| Antigravity `agy` | google | none: "installed, login not checked"; offer one test prompt (costs one model call) | `agy -p "<brief>" --mode plan --disable-slash-commands --effort high --output-format json --print-timeout 540s` (brief as an argument; `input: "arg"`) |
| Gemini CLI `gemini` | google | none known: "not checked" | from the vendor docs; must be read-only |
| Others (OpenCode, Cursor, Copilot…) | per model | vendor status command, else "not checked" | from the vendor docs; must be read-only |

When you are the host, your own family is already seated: do not also call your own CLI as a member.

### Antigravity notes

- Run it alone (`parallel: false`): parallel runs share one backend and both time out.
- Headless runs deny any tool not allowed in its settings, then can return an **empty response with a success status**. Users who need tools allowed pass their own settings file with `--settings <path>` in their roster command. Never use `--dangerously-skip-permissions`.
- A short preamble in `brief_prefix` helps: what it may run, that it must not edit, a time budget, and no web tools unless the question needs them.

## Roster file

```json
{
  "version": 1,
  "members": [
    {
      "name": "Codex",
      "family": "openai",
      "command": ["codex", "exec", "--skip-git-repo-check", "-s", "read-only", "-c", "model_reasoning_effort=\"high\"", "-"],
      "input": "stdin",
      "parallel": true,
      "timeout_s": 600,
      "brief_prefix": "",
      "notes": ""
    }
  ]
}
```

- `input`: `stdin` (send the brief on standard input) or `arg` (replace the `{brief}` item in `command`).
- `brief_prefix`: text put before every brief for this member. Person-specific paths and settings belong here or in `command`, never in the plugin.

## Calling a member

- Write the brief to a temporary file outside the repository. Run the member from the repository root for code topics, or from an empty temporary directory otherwise.
- Pass the brief as data: `<cmd> < brief.txt` for stdin, or `"$(cat brief.txt)"` as one argument. Never paste the brief into a shell string unquoted.
- Apply `timeout_s`. Save each answer to a file before reading it.
- Read the answer, not the noise: Codex prints progress and the answer more than once, so add `-o <answer-file>` to each Codex call and read that file. Claude Code prints notices on stderr; read stdout. Antigravity's JSON answer is in `response`.

## Failed calls

A call failed when any of these holds: a non-zero exit code; a timeout; an empty answer; a JSON result reporting an error, a timeout or denied actions. Retry a failed member once. If it fails again, report it by name with the reason, and continue only if two families remain.

## Changing the roster

- "council: show roster": print the members and the path.
- "council: add / remove / edit a member": change the file, show the diff, and write it with consent.
- Re-check login status only when asked or when a call fails.
