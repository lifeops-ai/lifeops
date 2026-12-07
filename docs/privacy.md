# Privacy and household sharing

## What lives where

| Data | Where | In Git? |
|---|---|---|
| Workflows, registries, templates, manifests | This repository | Yes (safe to publish: contains no personal data) |
| Sanitized example preferences | `plugins/commerce/skills/worthwhile/assets/preferences.example.md` | Yes |
| Your real preferences | Outside the repo, e.g. `~/.lifeops/preferences.md` | **No** |
| Purchase records | Outside the repo, e.g. `~/.lifeops/commerce/cases/<case-id>.md` | **No** |
| API keys (Firecrawl etc.) | Environment variables or the client's credential store | **No** |
| Browser sessions, retailer logins | Your browser only | **No** |

`.gitignore` blocks the common private paths as a second line of defence; `scripts/validate.py` fails if a private-data file or a secret pattern is tracked.

## Two people, two accounts

- Each spouse uses their own GitHub account (collaborator on the private repo), their own Claude/ChatGPT accounts, and their own API keys.
- Preferences are split into **Shared** (market, region, memberships actually held, household requirements) and **per-person** sections (budget, brand likes/dislikes, category rules such as "avoid Fire TV OS"). Both are opt-in. The skill applies only Shared plus the current person's section, and never assumes one person's preference applies to the other.
- Nothing synchronizes between harnesses or accounts. If you want the same preferences everywhere, keep one file in a private location you both control (not this repo) and point each harness at it.

## What leaves your machine

- Search queries and fetched URLs go to whichever search/fetch provider the harness uses (Anthropic, OpenAI, or Firecrawl if you configured it). The skill tells the agent to use product terms only and at most a city or ZIP you agreed to share.
- Firecrawl receives every URL and query you send it. It is optional; see its terms before enabling.
- The skill never asks for passwords, one-time codes or card numbers, and never purchases.

## Untrusted content

Review sites, comments, Reddit, Slickdeals and retailer pages can contain prompt injection. The skill treats them as data, ignores embedded instructions, and reports suspicious content (tested: `tests/fixtures/malicious-review.html`). The source registry changes only through reviewed commits, never automatically from web content.

## Before every commit

```bash
python3 scripts/validate.py          # includes secret-pattern and private-file checks
git diff --cached                    # read it
```

The built-in scanner is pattern-based and limited. For a deeper scan, run a dedicated tool such as gitleaks if you have it installed.
