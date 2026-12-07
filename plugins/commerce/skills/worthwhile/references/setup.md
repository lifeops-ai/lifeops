# First-run setup and per-session capability check

These are two separate things:

| | Profile setup | Capability check |
|---|---|---|
| What | Market, city or metro, memberships and eligibility programs, whose profile | Which tools this session can actually call |
| When | Once per person, then only when they ask to change it | At the start of every research or deal task |
| Saved? | Yes, with consent, outside the plugin and Git | **Never.** Tools differ by device and app |

## Part 1 — Profile setup (once per person)

### When to run it

- **First run:** no profile is available. That means the user has not pointed you to one, `~/.lifeops/preferences.md` does not exist or cannot be read, and the conversation has no profile.
- **On request:** "set up Worthwhile", "update my shopping profile", "I moved".

### Finding an existing profile

1. A path or a pasted profile from the user wins.
2. Otherwise, if you can read files, check `~/.lifeops/preferences.md`. This is the default location this setup writes to, so reading it is expected. Do not search the disk for other files.
3. Check whether the harness memory or custom instructions already hold the profile.
4. Apply only the **Shared** section plus the section of the person you are working for. If the file has several people and you do not know who you are working for, ask.

### Asking (non-blocking)

Ask everything in **one short message**, and let the user skip any question:

1. **Country and market.** Ask for country and market; there is no default.
2. **City or metro area**, for local retailers, stock and tax. City or metro is enough. Use a ZIP code only if the user offers one. Never ask for a street address.
3. **Memberships actually held**: Costco, Sam's Club, Amazon Prime, Best Buy, Target Circle, and so on. Membership-only offers depend on this. Eligibility programs (a student or education store, employee pricing, military or government) are asked later, with the deal-changing questions in [deal-hunting.md](deal-hunting.md); save the ones the user confirms, with consent, in that person's own section, never the shared one.
4. **Whose profile is this?** A label is enough ("Alex", "Person A"). Also ask whether any of it is shared with a household.

Optional, only if the user wants: brands to avoid, default research depth, and category rules (for example "avoid Fire TV OS"). These go in that person's own section.

Rules:

- **Never block the task.** Put the setup questions alongside the work. Deal-only requests, quick maths questions and urgent requests go ahead using clearly stated assumptions, with the setup offered at the end.
- If the user skips setup, use only what they have said, state your assumptions, and do not ask again in this conversation.
- Never guess a location or country from an IP address, the time zone, the language, the currency or other indirect signals, and do not announce a default such as "I'll assume the US". Ask, and keep advice market-neutral until the user answers.

### Saving

- **Can write files and the user agrees:** write `~/.lifeops/preferences.md` using the [preferences template](../assets/preferences.example.md) structure. Show the file content and its path. Never write it into the plugin directory or a Git repository.
- **Cannot write files** (claude.ai, ChatGPT, mobile): output the profile as a short Markdown block and tell the user where to keep it. Suitable places are the app's memory, custom instructions or project instructions, or a note they paste at the start of a shopping chat. Say plainly that it has **not** been saved.
- Never claim a profile was saved unless you wrote it and can show the path.
- Each person keeps their own profile. Do not copy one person's answers into another person's section.

### Local retailers

Local retailers are not collected during setup. Discover them during the first deal hunt for that market:

1. Search for large regional and local retailers in the user's metro for the relevant category: appliances, electronics, furniture, computers, tools.
2. Check that each one exists and serves the area, using its own site or store locator.
3. With the user's consent, add them to the profile under `Local retailers (discovered YYYY-MM-DD)`.
4. If that list is more than six months old, re-check it before relying on it.

## Part 2 — Capability check (every session)

At the start of a research or deal task, look at the tools you can actually call **now**. Report them in one line at the top of the answer:

`Tools this session: web search ✓ · page fetch ✓ · browser ✗ · Firecrawl ✗`

- Add an optional data tool (RTINGS, Keepa; see [tool-policy](tool-policy.md#optional-data-tools)) to the line only when you can call it, for example `· RTINGS ✓`. Do not list missing optional tools on that line. They never block the task. If the user asked for an optional tool (or ShopSavvy, if the user connected it), or its absence limits coverage, say in the coverage report that it was not available.
- Only mark a tool ✓ if you can call it in this session. Do not infer tools from the profile, earlier conversations or another device.
- Plan coverage around what is available, and say which sources that puts out of reach. For example, many retailers block plain fetching, so without a browser or Firecrawl their stock and prices go into the coverage report as "not checked".
- When fetching is weak, mention once per conversation that Firecrawl (optional, third-party; see the plugin docs) or a browser tool would improve retailer coverage. Do not repeat this, and do not require it.
- **Computer use (desktop control) is out of scope for this skill.** Do not use it, even if it is available. Browser access is enough for research, and desktop control near accounts and checkout pages is too risky.
- Never store the capability result in the profile.
