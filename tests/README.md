# Tests

| Layer | Command | Cost | What it proves |
|---|---|---|---|
| Structure | `python3 scripts/validate.py` | free | Frontmatter, links, manifests, registries, secrets, private files, and that key skill rules are still present. A built-in self-test first proves the checks reject bad input. |
| Vendor validators | `claude plugin validate . --strict`, `claude plugin validate plugins/commerce --strict && claude plugin validate plugins/decisions --strict` | free | Claude Code accepts the marketplace and plugin |
| Behaviour smoke | `python3 scripts/smoke.py --harness claude` or `--harness codex` | ~28 model calls (one per turn plus one grade per scenario) | Routing and rules in `scenarios.json` (acceptance tests) without web tools |

The smoke runner needs the plugin installed in that harness. It runs each scenario in an empty temp directory with **no web tools**, then grades the answer with Claude (Sonnet) against the rubric. It therefore tests phase gating, honesty about missing tools, money math, injection resistance, household separation and monitoring honesty. It does **not** test live research or deal quality.

A scenario with `turns` instead of `prompt` runs as one conversation: each later turn resumes the previous session (`claude --resume`, `codex exec resume --last` in that scenario's own temp directory), and only the last answer is graded, with the earlier turns as context.

LLM grading is non-deterministic. If a scenario fails, rerun with `--only <id> --out /tmp/x.json` and read the answer before changing the skill.

The runner uses your user-level harness configuration (installed plugins, hooks, output style), so results reflect that setup, not a pristine install.

`fixtures/` holds fictional test data (a malicious review page and a fictional household profile).
