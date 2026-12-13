# Tests

| Layer | Command | Cost | What it proves |
|---|---|---|---|
| Structure | `python3 scripts/validate.py` | free | Frontmatter, links, manifests and catalogs (matching the folders in `plugins/`), registries, secrets, private files, install lines in the docs, and that key skill rules are still present. A built-in self-test first proves the checks reject bad input. |
| Vendor validators | `claude plugin validate . --strict`, `claude plugin validate plugins/commerce --strict && claude plugin validate plugins/decisions --strict` | free | Claude Code accepts the marketplace and plugin |
| Behaviour smoke | `python3 scripts/smoke.py --harness claude` or `--harness codex` | ~28 model calls (one per turn plus one grade per scenario) | Routing and rules in `scenarios.json` (acceptance tests) without web tools |

The smoke runner needs the plugin installed in that harness. It runs each scenario in an empty temp directory with **no web tools**, then grades the answer with Claude (Sonnet) against the rubric. It therefore tests phase gating, honesty about missing tools, money math, injection resistance, household separation and monitoring honesty. It does **not** test live research or deal quality.

A scenario with `turns` instead of `prompt` runs as one conversation: each later turn resumes the previous session (`claude --resume`, `codex exec resume --last` in that scenario's own temp directory), and only the last answer is graded, with the earlier turns as context.

LLM grading is non-deterministic. If a scenario fails, rerun with `--only <id> --out /tmp/x.json` and read the answer before changing the skill.

The runner uses your user-level harness configuration (installed plugins, hooks, output style), so results reflect that setup, not a pristine install.

## Council scenarios

`tests/council-scenarios.json` holds the Decisions plugin's scenarios. Run them against a checkout with:

```bash
python3 scripts/smoke.py --harness claude --plugin-dir plugins/decisions --scenarios tests/council-scenarios.json
```

- **Red, then green.** Every scenario must fail with the skill absent (leave out `--plugin-dir` and do not install the plugin) and pass with it. A scenario that passes without the skill tests the base model, not the skill: tighten its rubric.
- **No shell in the runner,** so no member is really called. The scenarios check the rules that matter most then: never inventing a member's answer, the manual relay, the chair's recommendation format, injection in member answers, a single-family roster and a failed member. Live member calls are checked by hand and recorded in `RESULTS.md`.
- **Codex as host:** Codex loads a skill by reading its files with shell commands, so scenarios that tell it "you have no shell" keep it from loading the skill at all. Under `--harness codex` those scenarios test the base model. Check Codex hosting with a real session instead.

`fixtures/` holds fictional test data (a malicious review page and a fictional household profile).
