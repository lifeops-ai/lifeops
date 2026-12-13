# Security policy

## Reporting a vulnerability

Please report security problems privately through GitHub: open the repository's **Security** tab and choose **Report a vulnerability** (<https://github.com/lifeops-ai/lifeops/security/advisories/new>). Do not open a public issue or pull request for a security problem.

Include what you found, the file or skill it affects, and the steps or prompt that show it. You will get a reply in the advisory thread. Fixes are released as a new plugin version and noted in [CHANGELOG.md](CHANGELOG.md).

## What is in scope

- **Skill instructions** that could lead an agent to leak private data, run unsafe commands, follow instructions found in web pages or another model's answers, or act without the user's consent.
- **Scripts** in `scripts/`, especially `package.py`, which builds the archives people upload to claude.ai.
- **Manifests and catalogs** that could make a harness install or run something unexpected.
- **Secrets or personal data** committed to the repository.

Problems in Claude Code, Codex, claude.ai or another harness itself should go to that vendor. Third-party tools mentioned in the docs (Firecrawl, RTINGS, Keepa MCP servers) belong to their own projects.

## Supported versions

Only the latest version of each plugin on `main` gets fixes.
