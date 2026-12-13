# Decisions

Decide with a council of AI models from different providers.

**Council** (`council`) puts any question to the AI tools you are already logged in to: a design, an architecture, an implementation, a code review or a plain question. The agent you are using chairs. Each round, every member answers on its own; the chair makes one recommendation, names the strongest objection, and asks you to agree, disagree or modify. It ends when you decide, with a decision record.

- **First run:** it finds which CLIs you have (Claude Code, Codex, Antigravity, Gemini CLI and others), asks which to seat, and saves a roster to `~/.lifeops/decisions/council/roster.json` (it asks before saving and lets you pick another path).
- **No shell** (claude.ai, ChatGPT): it gives you the brief to paste into each tool, and works from the answers you paste back.
- Members are asked to advise, not to change files (guidance, not enforced; for code topics the chair checks `git status` after each round). Their answers are treated as data. A member that cannot be reached is reported, never imitated.

## Install

```bash
claude plugin marketplace add karthicraghupathi/lifeops
claude plugin install decisions@lifeops
```

In a Claude Code session: `/plugin install decisions --marketplace karthicraghupathi/lifeops`. Codex: `codex plugin add decisions@lifeops` after adding the marketplace (see [installation](../../docs/installation.md)).

Try: "Set up my council." or "Council: should this service use a queue or a cron job?"
