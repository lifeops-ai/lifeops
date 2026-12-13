# Roster: setup, members and changes

## Where it lives

Default: `~/.lifeops/decisions/council/roster.json`. Local LifeOps data follows the package layout: `~/.lifeops/` for data shared across plugins, `~/.lifeops/<plugin>/` for one plugin, `~/.lifeops/<plugin>/<skill>/` for one skill. Never write the roster inside the plugin or a Git repository.

## First run

1. Say no roster was found and where you looked. Say that a council needs members from at least two different families (model providers), counting the host.
2. **Always ask** which AI tools or subscriptions the user has and wants to seat, even when you detect CLIs or already know of some from context. Detection and context only suggest members; the user chooses.
3. **Can run shell commands:** look for the CLIs below on `PATH` and run each login check. Report only "logged in", "not logged in" or "not checked". Never print account names, emails or tokens: filter the output before it reaches the conversation. Never read credential files.
4. Show a table (member, family, read-only command, login status) of what you found and ask which members to seat. The user can add CLIs you did not detect. Include your own CLI too, so the roster still works when another tool hosts.
5. State the default path and ask whether to change it. If they choose another path, tell them you will need it again in later sessions unless the harness memory keeps it.
6. With consent, write the file, then show its path and contents.
7. **Cannot run shell commands:** say so, list the members the user names, and give the roster as a block to keep. Explain the manual relay (see SKILL.md).

## Known CLIs

Use no model flag: each CLI's default is the vendor's current flagship. Set effort to high where the CLI supports it. See `docs/compatibility.md` in the LifeOps repository for what was tested.

| CLI | Family | Login check (filtered) | Read-only command |
|---|---|---|---|
| Claude Code `claude` | anthropic | `claude auth status | grep -o '"loggedIn": *[a-z]*'` | `claude -p --strict-mcp-config --setting-sources user --tools Read,Grep,Glob`, brief on stdin. Non-code topics: `--tools ""`. |
| Codex `codex` | openai | `codex login status` | `codex exec --skip-git-repo-check -s read-only -c model_reasoning_effort="high" -c web_search="disabled" -o <answer-file> -`, brief on stdin. Also turn off each MCP server the user configured: `-c mcp_servers.<name>.enabled=false` (list them with `codex mcp list`). |
| Antigravity `agy` | google | none: "installed, login not checked"; offer one test prompt (costs one model call) | `agy -p {brief} --disable-slash-commands --effort high --output-format json --print-timeout 540s --settings <council-settings-file>`, brief as one argument (`input: "arg"`). The settings file is required: it is what keeps agy read-only. |
| Gemini CLI `gemini` | google | none known: "not checked" | from the vendor docs; must be read-only |
| Others (OpenCode, Cursor, Copilot…) | per model | vendor status command, else "not checked" | from the vendor docs; must be read-only |

**A command not in this table** (a new CLI, or one the user edited): show it, say it has not been verified as read-only, and get explicit consent before its first call.

### Antigravity notes

- Run it alone (`parallel: false`): parallel runs share one backend and both time out.
- Headless agy can use only the tools its settings file allows. Give it a council settings file that allows only file reads and read-only git commands (no test runners, no other commands). Headless runs deny any tool not allowed there, then can return an **empty response with a success status**. Never use `--dangerously-skip-permissions`. Do not add `--mode plan`: it has no effect together with `--disable-slash-commands`, which stops agy from starting a council of its own.
- Its web tools need no permission, so the settings file cannot block them: put "do not use web tools" in `brief_prefix`, with a time budget.

## Roster file

```json
{
  "version": 1,
  "members": [
    {
      "name": "Codex",
      "family": "openai",
      "command": ["codex", "exec", "--skip-git-repo-check", "-s", "read-only", "-c", "model_reasoning_effort=\"high\"", "-c", "web_search=\"disabled\"", "-o", "{answer_file}", "-"],
      "input": "stdin",
      "parallel": true,
      "timeout_s": 600,
      "brief_prefix": ""
    }
  ]
}
```

- `input`: `stdin` (send the brief on standard input) or `arg` (replace the `{brief}` item in `command`). `{answer_file}`, if present, is replaced by the file to read the answer from.
- `brief_prefix`: text put before every brief for this member. Person-specific paths and settings belong here or in `command`, never in the plugin.

## Calling a member

- Write the brief to a new private temporary directory (`mktemp -d`), outside the repository, and delete it after the council. Run the member from the repository root for code topics, or from an empty temporary directory otherwise.
- Pass the brief as data: `<cmd> < brief.txt` for stdin, or `"$(cat brief.txt)"` as one argument. Never paste the brief into a shell string unquoted. Keep large diffs out of `arg` briefs (argument size limits): give the diff range and let the member read it.
- Apply `timeout_s`. Save each answer to a file before reading it.
- Read the answer, not the noise: Codex prints progress and the answer more than once, so read its `-o` file. Claude Code prints notices on stderr; read stdout. Antigravity's JSON answer is in `response`.

## Failed calls

A call failed when any of these holds: a non-zero exit code; a timeout; an empty answer; a JSON result reporting an error, a timeout or denied actions; an answer that is only an error message (for example "not logged in").

- Retry a failed member once, except for login errors and timeouts: report those without retrying.
- If it fails again, report it by name with the reason. A failed member is tried again next round; report it again if it fails again.
- Continue only if two families remain; otherwise stop and ask (SKILL.md rule 2).

## Changing the roster

- "council: show roster": print the members and the path.
- "council: add / remove / edit a member": change the file, show the diff, and write it with consent.
- Re-check login status only when asked or when a call fails.
