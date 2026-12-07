# Commerce

Make every purchase count.

Commerce is the shopping plugin in the LifeOps marketplace. Version 0.1.0 ships one skill.

| Skill | What it does |
|---|---|
| **Worthwhile** (`worthwhile`) | Research thoroughly. Choose wisely. Buy better. Independent-evidence product research, a user-approved shortlist, then verified deal hunting that keeps guaranteed cash due separate from conditional savings. |

Worthwhile is read-only. It never places orders, and it asks for your explicit approval of specific models before it hunts for deals.

## Layout

```text
commerce/
├── .claude-plugin/plugin.json   Claude Code manifest
├── .codex-plugin/plugin.json    Codex manifest
└── skills/worthwhile/           canonical Agent Skill (the only copy)
    ├── SKILL.md                 routing, rules, phase gates
    ├── references/              loaded per phase
    └── assets/                  output and record templates, example preferences
```

Install, invoke and update instructions: [../../docs/installation.md](../../docs/installation.md). Privacy model: [../../docs/privacy.md](../../docs/privacy.md).
