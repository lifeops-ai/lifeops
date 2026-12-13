# Compatibility

Last verified: **2026-12-07** (Commerce), **2026-12-13** (Decisions). "Tested" means exercised on this machine (Linux, Claude Code 2.1.332, Codex CLI 0.171.0). "Documented" means the vendor docs describe it but it was not run here. Re-check after vendor updates; these products change often.

## Matrix

| Client | Install path | Status | Notes |
|---|---|---|---|
| Claude Code CLI | Plugin marketplace (local path) | **Tested** | `claude plugin validate` passes (marketplace and plugin, `--strict`); install, discovery (`commerce:worthwhile`) and the behaviour scenarios run headless. |
| Claude Code CLI | Plugin marketplace (private GitHub) | **Tested** | `claude plugin marketplace add OWNER/lifeops` over SSH; install and discovery pass. |
| Codex CLI | Git marketplace (private GitHub) | **Tested** (SSH URL) | `git@github.com:OWNER/lifeops.git` works. `OWNER/lifeops` (HTTPS) fails without a git credential helper. |
| Claude Code desktop (Code tab), VS Code | Same settings as CLI | Documented | Plugin browser under **+** in the prompt box. |
| Claude Code on the web (claude.ai/code) | Add plugin to claude.ai account (marketplace from GitHub, or zip) | Documented, untested | Cloud sessions ignore local settings. |
| claude.ai chat (web, desktop, mobile) | Add marketplace from GitHub, or upload plugin zip or skill zip | Documented, untested | `scripts/package.py` builds the zips on request. Needs code execution + Skills enabled. |
| Codex CLI | `codex plugin marketplace add` + `codex plugin add` | **Tested** | Install, discovery (`commerce:worthwhile`) and the behaviour scenarios run headless with `codex exec`. |
| Codex / ChatGPT desktop app | Local or Git marketplace | Documented, untested | Desktop reads `.agents/plugins/marketplace.json` and `.claude-plugin/marketplace.json`. |
| Codex IDE extension | Manual skill install | Documented | IDE extension does not support plugins; standalone skills work. |
| ChatGPT web / desktop / mobile | Upload skill zip (Business, Enterprise, Healthcare, Edu) | Documented, untested | Free/Plus/Pro not mentioned. |
| Other Agent Skills clients (Copilot, Gemini CLI, Cursor, OpenCode, …) | Copy or symlink `skills/worthwhile` into the tool's skill folder | Documented | See installation.md. |
| RTINGS / Keepa MCP (optional) | Local stdio MCP, version-pinned (see installation.md) | Documented, untested | Third-party; Keepa needs a paid API key. Read-only use only. Not reachable from cloud clients. |
| Firecrawl MCP (optional) | Hosted HTTP MCP or npx | Documented, untested | No key used during implementation. Local MCP is not reachable from cloud clients. |

## Council members (Decisions plugin)

Tested 2026-12-13 on Linux by calling each member command from `references/roster.md`, with the flags shown there, on a short non-code brief.

| Member CLI | Read-only command | Status | Notes |
|---|---|---|---|
| Claude Code | `claude -p --strict-mcp-config --setting-sources user --tools ""` (non-code); `--tools Read,Grep,Glob` for code topics | **Tested** (both tool sets) | Answer on stdout; notices on stderr. |
| Codex CLI | `codex exec --skip-git-repo-check -s read-only -c web_search="disabled"`, MCP servers off, `-o <file>` | **Tested** (without the Decisions plugin installed in Codex) | Use `-o <file>` to capture only the final answer. With the plugin installed in Codex, the brief's "do not start a council" line is the only guard against a nested council: untested. |
| Antigravity (`agy`) | `agy -p … --disable-slash-commands --output-format json --settings <file>` | **Tested with a settings file** (`--settings`) and a headless preamble; without them unverified | No login-status command. Run one at a time. An empty `response` with `SUCCESS` means a tool was denied: treat as failed. `--mode plan` is ignored with `--disable-slash-commands`; read-only comes from the settings file. |
| Gemini CLI, OpenCode, Cursor, Copilot | per vendor docs | Documented, untested | Not installed on the test machine. |
| Host without a shell (claude.ai, ChatGPT) | manual relay | Behaviour-tested | The `council-no-shell` scenario checks that no member answer is invented. |

Cross-device and cross-account sync is **not** provided by anything here: each person installs in each harness and each cloud account they use. Preferences and purchase records do not sync between harnesses.

## Private GitHub marketplace

Neither CLI stores a GitHub token. Both run `git` with the machine's credentials (`gh auth setup-git` or an SSH key). Claude Code docs: `GITHUB_TOKEN` in the environment alone does not authenticate background updates. Codex docs do not say how private repos authenticate. Live test on this machine (2026-12-07, private repo `karthicraghupathi/lifeops`): Claude Code `OWNER/repo` succeeded (it uses SSH when `ssh -T git@github.com` works). Codex `OWNER/repo` cloned over HTTPS and failed with `could not read Username` (no credential helper configured); the SSH URL succeeded. Details: [tests/RESULTS.md](../tests/RESULTS.md).

## Packaging decisions (and why)

| Decision | Reason |
|---|---|
| One canonical skill at `plugins/commerce/skills/worthwhile/` | Both Claude Code and Codex discover `skills/<name>/SKILL.md` under the plugin root. No duplication. |
| Codex uses `.codex-plugin/plugin.json` (compatibility layout) | Matches the bootstrap layout; OpenAI documents it as supported. OpenAI now *recommends* a portable root `plugin.json` ("Agent Plugins" schema); adopting it is a possible later migration (see Known issues). |
| Codex `interface` without `composerIcon`/`logo` | The submission reference lists them as required for directory submission; local install works without them (tested). Not submitting publicly. |
| MIT licence | Root `LICENSE`, plus `license` in both plugin manifests and the skill frontmatter, so others may reuse it. |
| No `.mcp.json` in the plugin | Optional integrations stay optional and keyless installs stay clean. |
| Frontmatter `metadata.version` | Agent Skills allows string metadata; kept in lockstep with manifests by `scripts/validate.py`. |

## Sources (fetched 2026-12-07)

- Agent Skills specification: <https://agentskills.io/specification>; best practices: <https://agentskills.io/skill-creation/best-practices>; validator: <https://github.com/agentskills/agentskills/tree/main/skills-ref>
- OpenAI plugins: <https://developers.openai.com/plugins/build/plugins>; manifest reference: <https://developers.openai.com/plugins/deploy/submission>; skills: <https://developers.openai.com/plugins/build/skills> (Codex skills page now at <https://learn.chatgpt.com/docs/build-skills>); plugins overview: <https://learn.chatgpt.com/docs/plugins>; help: <https://help.openai.com/en/articles/20001256-plugins-in-chatgpt>
- Claude Code plugins: <https://code.claude.com/docs/en/plugins> (now /plugins/overview), marketplaces: <https://code.claude.com/docs/en/plugin-marketplaces> (now /plugins/create-marketplace), manifest reference: <https://code.claude.com/docs/en/plugins/manifest-reference>, marketplace reference: <https://code.claude.com/docs/en/plugins/marketplace-reference>, private hosting: <https://code.claude.com/docs/en/plugins/host-marketplace>, skills: <https://code.claude.com/docs/en/skills>; claude.ai plugins: <https://claude.com/docs/plugins/overview>; claude.ai skills upload: <https://support.claude.com/en/articles/12512198-how-to-create-custom-skills>
- Firecrawl MCP: <https://github.com/firecrawl/firecrawl-mcp-server>, <https://docs.firecrawl.dev/mcp-server>, pricing <https://www.firecrawl.dev/pricing>

## Known issues

- Behaviour smoke tests are LLM-graded and non-deterministic; a scenario can flip between runs. Treat one failure as a prompt to read the transcript, not as proof of a regression.
- Live research and deal hunting quality (real web retrieval) was **not** tested by the automated suite; it runs without web tools on purpose.
- `skills-ref validate` (the Agent Skills reference validator, labelled demo-only) was not run; see [tests/RESULTS.md](../tests/RESULTS.md).
