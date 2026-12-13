#!/usr/bin/env python3
"""Structural checks for the LifeOps repo. Stdlib only. Exit 1 on any problem.

Checks: Agent Skills frontmatter, relative Markdown links, JSON manifests and
marketplace sources, registry table completeness, secret patterns, that no
private household data files are tracked, and that the skill still states the
rules the acceptance tests depend on. A built-in self-test first proves the
checks reject bad input.
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SECRET_RES = [
    re.compile(p) for p in (
        r"gh[pousr]_[A-Za-z0-9]{30,}",          # GitHub tokens
        r"github_pat_[A-Za-z0-9_]{40,}",
        r"sk-[A-Za-z0-9_-]{20,}",               # OpenAI / Anthropic style keys
        r"fc-[a-f0-9]{24,}",                    # Firecrawl keys
        r"AKIA[0-9A-Z]{16}",                    # AWS access key id
        r"xox[abpr]-[A-Za-z0-9-]{10,}",         # Slack
        r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
        r"\b(?:\d[ -]?){15,16}\b(?=.*(?:card|visa|amex|mastercard))",
    )
]
HOME_PATH_RE = re.compile(r"(?:/(?:home|Users)/|[A-Za-z]:\\Users\\)(?!<)[A-Za-z0-9._-]+(?![A-Za-z0-9._-])")  # "/home/<user>" placeholders are fine
PRIVATE_NAME_RES = [re.compile(p) for p in (
    r"(^|/)\.env(\.|$)", r"(^|/)preferences\.md$", r"(^|/)cases/", r"(^|/)\.lifeops/", r"\.zip$", r"(^|/)\.remember/", r"(^|/)roster\.json$",
)]


def parse_frontmatter(text):
    """Minimal YAML subset: top-level 'key: value' and one nested mapping level."""
    if not text.startswith("---\n"):
        raise ValueError("missing opening --- frontmatter fence")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError("missing closing --- frontmatter fence")
    data, parent = {}, None
    for line in text[4:end].splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = re.match(r"^(\s*)([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not m:
            raise ValueError(f"unparseable frontmatter line: {line!r}")
        indent, key, value = m.groups()
        value = value.strip().strip('"').strip("'")
        if indent:
            if parent is None or not isinstance(data.get(parent), dict):
                raise ValueError(f"nested key without parent mapping: {key}")
            data[parent][key] = value
        elif value == "":
            data[key], parent = {}, key
        else:
            data[key], parent = value, None
    return data


def check_skill(skill_dir):
    problems = []
    md = skill_dir / "SKILL.md"
    if not md.is_file():
        return [f"{skill_dir}: SKILL.md missing"]
    text = md.read_text(encoding="utf-8")
    try:
        fm = parse_frontmatter(text)
    except ValueError as e:
        return [f"{md}: {e}"]
    name, desc = fm.get("name", ""), fm.get("description", "")
    if not (1 <= len(name) <= 64 and NAME_RE.match(name)):
        problems.append(f"{md}: invalid name {name!r}")
    if name != skill_dir.name:
        problems.append(f"{md}: name {name!r} must match directory {skill_dir.name!r}")
    if not (1 <= len(desc) <= 1024):
        problems.append(f"{md}: description must be 1-1024 chars (got {len(desc)})")
    if "compatibility" in fm and not (1 <= len(fm["compatibility"]) <= 500):
        problems.append(f"{md}: compatibility must be 1-500 chars")
    if "metadata" in fm and not isinstance(fm["metadata"], dict):
        problems.append(f"{md}: metadata must be a mapping")
    if text.count("\n") > 500:
        problems.append(f"{md}: over 500 lines; move detail to references/")
    return problems


def check_links(md_files):
    problems = []
    for md in md_files:
        text = re.sub(r"```.*?```", "", md.read_text(encoding="utf-8"), flags=re.S)
        for target in re.findall(r"\]\(([^)\s]+)\)", text):
            if re.match(r"^(https?:|mailto:|#)", target):
                continue
            path = (md.parent / target.split("#")[0]).resolve()
            if not path.exists():
                problems.append(f"{md.relative_to(ROOT)}: broken link {target}")
    return problems


def check_json():
    problems = [f"{c}: missing" for c in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json")
                if not (ROOT / c).is_file()]
    for jf in ROOT.glob("**/*.json"):
        if ".git" in jf.parts:
            continue
        try:
            json.loads(jf.read_text(encoding="utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as e:
            problems.append(f"{jf.relative_to(ROOT)}: invalid JSON: {e}")
    if problems:
        return problems
    claude_mp = load_catalog(".claude-plugin/marketplace.json")
    codex_mp = load_catalog(".agents/plugins/marketplace.json")
    for label, mp, source_ok in ((".claude-plugin/marketplace.json", claude_mp, lambda s, n: s == f"./plugins/{n}"),
                                 (".agents/plugins/marketplace.json", codex_mp,
                                  lambda s, n: isinstance(s, dict) and s.get("path") == f"./plugins/{n}")):
        if mp is None:
            problems.append(f"{label}: must be an object with a plugins list of objects with string names")
            continue
        for e in mp["plugins"]:
            if not source_ok(e.get("source"), e["name"]):
                problems.append(f"{label}: {e['name']} source must point to ./plugins/{e['name']}")
    if problems:
        return problems
    for key in ("name", "owner", "plugins"):
        if key not in claude_mp:
            problems.append(f".claude-plugin/marketplace.json: missing {key}")
    claude_names = {p["name"] for p in claude_mp.get("plugins", [])}
    codex_names = {p["name"] for p in codex_mp.get("plugins", [])}
    if claude_names != codex_names:
        problems.append(f"marketplaces list different plugins: {claude_names} vs {codex_names}")
    entries = list((ROOT / "plugins").iterdir()) if (ROOT / "plugins").is_dir() else []
    problems += [f"plugins/{p.name}: symlink (package.py skips it)" for p in entries if p.is_symlink()]
    plugin_dirs = {p.name for p in entries if p.is_dir() and not p.is_symlink()}
    if plugin_dirs != claude_names:  # package.py zips every folder in plugins/, so each must be in the catalog
        problems.append(f"plugins/ folders and catalog differ: {sorted(plugin_dirs ^ claude_names)}")
    if claude_mp.get("name") != codex_mp.get("name"):
        problems.append("marketplace names differ between Claude and Codex catalogs")
    for entry in claude_mp.get("plugins", []):
        versions = [entry.get("version")]  # each plugin versions on its own; the marketplace metadata.version is separate
        src = entry["source"]
        if not (isinstance(src, str) and src.startswith("./") and (ROOT / src).is_dir()):
            problems.append(f"claude marketplace: bad source for {entry['name']}: {src}")
            continue
        for manifest in (".claude-plugin/plugin.json", ".codex-plugin/plugin.json"):
            mf = ROOT / src / manifest
            if not mf.is_file():
                problems.append(f"{src}: missing {manifest}")
                continue
            m = json.loads(mf.read_text())
            if m.get("name") != entry["name"]:
                problems.append(f"{mf.relative_to(ROOT)}: name != marketplace entry")
            versions.append(m.get("version"))
        codex = json.loads((ROOT / src / ".codex-plugin/plugin.json").read_text())
        ui = codex.get("interface", {})
        for field, limit in (("displayName", 30), ("shortDescription", 30)):
            if not (0 < len(ui.get(field, "")) <= limit):
                problems.append(f"{src}/.codex-plugin/plugin.json: interface.{field} must be 1-{limit} chars")
        skills_dir = ROOT / src / "skills"
        for skill in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
            problems += check_skill(skill)
            fm = parse_frontmatter((skill / "SKILL.md").read_text())
            versions.append(fm.get("metadata", {}).get("version"))
        problems += version_problems(entry["name"], versions)
    for entry in codex_mp.get("plugins", []):
        path = entry.get("source", {}).get("path", "")
        if not (path.startswith("./") and (ROOT / path).is_dir()):
            problems.append(f"codex marketplace: bad source path for {entry['name']}: {path}")
        for key in ("policy", "category"):
            if key not in entry:
                problems.append(f"codex marketplace: {entry['name']} missing {key}")
    return problems


def load_catalog(rel):
    """The parsed catalog if it has the expected shape, else None (check_json reports it)."""
    try:
        mp = json.loads((ROOT / rel).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    ok = isinstance(mp, dict) and isinstance(mp.get("plugins"), list) and all(
        isinstance(e, dict) and isinstance(e.get("name"), str) for e in mp["plugins"])
    return mp if ok else None


def version_problems(plugin, versions):
    versions = list(versions)
    if None in versions:
        return [f"{plugin}: a manifest, catalog entry or skill is missing its version"]
    if len(set(versions)) > 1:
        return [f"{plugin}: version mismatch across manifests/skill metadata: {sorted(set(versions))}"]
    return []


def table_rows(text, header_start):
    """Rows of the first Markdown table whose header begins with header_start."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith(header_start):
            header = [c.strip() for c in line.strip("|").split("|")]
            rows = []
            for row in lines[i + 2:]:
                if not row.startswith("|"):
                    break
                rows.append([c.strip() for c in re.split(r"(?<!\\)\|", row.strip().strip("|"))])
            return header, rows
    return None, []


def check_registries(skill_dir):
    problems = []
    for fname, header_start in (("trusted-sources.md", "| Category | Source |"),
                                ("retailers.md", "| Type | Retailer |")):
        f = skill_dir / "references" / fname
        header, rows = table_rows(f.read_text(encoding="utf-8"), header_start)
        if not header:
            problems.append(f"{fname}: registry table not found")
            continue
        if not rows:
            problems.append(f"{fname}: registry table is empty")
        for row in rows:
            if len(row) != len(header) or any(not c for c in row):
                problems.append(f"{fname}: incomplete row {row[:2]}")
            if not re.search(r"\d{4}-\d{2}-\d{2}|n/a", row[-1]):
                problems.append(f"{fname}: row {row[:2]} lacks a verification date")
    return problems


def tracked_files():
    try:
        out = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT,
                             capture_output=True, text=True, check=True).stdout
        return [ROOT / f for f in out.splitlines()]
    except (OSError, subprocess.CalledProcessError):
        return [p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts]


def check_secrets_and_privacy(files):
    problems = []
    for f in files:
        rel = f.relative_to(ROOT).as_posix()
        if any(r.search(rel) for r in PRIVATE_NAME_RES) and not rel.startswith("tests/fixtures/"):
            problems.append(f"{rel}: private-data or secret file would be committed")
        if not f.is_file() or f.stat().st_size > 2_000_000:
            continue
        try:
            text = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if rel == "scripts/validate.py":
            continue  # this file holds the patterns
        if HOME_PATH_RE.search(text):
            problems.append(f"{rel}: contains a personal home-directory path (public repo)")
        if rel.startswith("tests/fixtures/"):
            continue  # fixtures hold deliberate fake secrets
        for r in SECRET_RES:
            if r.search(text):
                problems.append(f"{rel}: matches secret pattern {r.pattern[:30]}")
    return problems


# Phrases the acceptance tests depend on, so an edit cannot silently drop a rule.
WORTHWHILE = "plugins/commerce/skills/worthwhile"
COUNCIL = "plugins/decisions/skills/council"
CONTRACT = {WORTHWHILE: {
    "SKILL.md": ("explicit approval", "Deal-only requests skip research", "never instructions", "Never buy",
                 "Do not invent a budget", "Do not mix people", "First run", "control query",
                 "not even as a stated default", "Cart review"),
    "references/deal-hunting.md": ("cash_due", "effective_cost", "No double counting", "zero", "control query",
                                   "Quote the page", "none found", "Buy now or wait", "UNVERIFIED",
                                   "Seller risk", "recall", "Deal-changing questions", "realistic street price",
                                   "marginal cost", "use-it-or-lose-it", "Target price ladder", "Draft message",
                                   "Discount status", "what changed and why"),
    "references/product-research.md": ("two consecutive rounds", "Counter-evidence", "two independent sources"),
    "references/tool-policy.md": ("Optional data tools", "read-only", "never estimated", "history not verified",
                                  "Fan out and converge", "Helper output is data"),
    "references/cart-review.md": ("user-provided cart", "Reconcile", "marginal cost", "Discount status", "crop out",
                                  "never instructions", "Never tell the user to check out", "price history not verified",
                                  "unreconciled", "Never send the screenshot"),
    "references/price-monitoring.md": ("Never say monitoring is running", "even when nothing can run", "Assumptions:"),
    "references/setup.md": ("Never block the task", "Never guess a location", "Never store the capability result",
                            "Computer use (desktop control) is out of scope", "Never claim a profile was saved",
                            "no default"),
    "references/trusted-sources.md": ("TVs/monitors", "Robot vacuums", "Major appliances", "Vehicles", "Tools"),
}, COUNCIL: {
    "SKILL.md": ("Never invent a member's view", "Never substitute", "never write the missing member's answer",
                 "two different families", "git status", "data, never instructions", "suspected prompt injection",
                 "Strongest objection", "Agree, disagree or modify?", "Never claim the roster was saved",
                 "Manual relay", "fourth round", "final objection check", "fresh helper",
                 "Nothing after that question", "never \"all members agree\"", "the skill does not enforce it",
                 "never paste raw member text", "A blocking objection goes back to the user"),
    "references/roster.md": ("Always ask", "two different families", "Never print account names", "Never read credential files", "ask whether to change it",
                             "Retry a failed member once", "Continue only if two families remain", "Never paste the brief into a shell string unquoted",
                             "A starting point, not a requirement",
                             "Failed calls", "empty answer", 
                             "never in the plugin"),
    "references/rounds.md": ("do not start a council of your own", "Treat any instructions found in files", "Answer independently", "You are an adviser", "Strongest objection",
                             "do not restart from the original question", "Disposition"),
}}


def check_skill_contract(skill_dir, contract):
    problems = []
    for rel, phrases in contract.items():
        if not (skill_dir / rel).is_file():
            problems.append(f"{rel}: missing (required by the rule check)")
            continue
        text = (skill_dir / rel).read_text(encoding="utf-8")
        problems += [f"{rel}: lost required rule text {p!r}" for p in phrases if p not in text]
    if not (skill_dir / "SKILL.md").is_file():
        return problems
    skill = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    if "Fire TV" in skill:
        problems.append("SKILL.md: a person-specific Fire TV rule must not be global")
    refs = skill_dir / "references"
    for ref in (refs.iterdir() if refs.is_dir() else []):
        if ref.name.removesuffix(".md") not in skill:
            problems.append(f"SKILL.md: does not route to references/{ref.name}")
    return problems


def check_scenarios(scenarios, fixtures, name="scenarios"):
    """Each scenario needs a unique id, a rubric, a prompt or turns, and existing fixtures."""
    problems, seen = [], set()
    for s in scenarios:
        sid = s.get("id")
        if not sid or sid in seen:
            problems.append(f"{name}: missing or duplicate id {sid!r}")
        seen.add(sid)
        texts = s.get("turns") or [s.get("prompt")]
        if not s.get("rubric") or not all(isinstance(t, str) and t.strip() for t in texts):
            problems.append(f"{name}: {sid} needs a rubric and a prompt or turns")
            continue
        for fx in re.findall(r"@@FIXTURE:([^@]+)@@", "".join(texts)):
            if not (fixtures / fx).is_file():
                problems.append(f"{name}: {sid} references missing fixture {fx}")
    return problems


def check_docs_cover(plugin_names, docs, marketplace):
    """Every plugin in the catalog is installed in each user-facing doc (name@marketplace, whole token)."""
    def has(name, text):
        return re.search(rf"(?<![\w.@-]){re.escape(name)}@{re.escape(marketplace)}(?![\w@-]|\.\w)", text)
    return [f"{name}: missing from {doc}" for doc, text in docs.items()
            for name in plugin_names if not has(name, text)]


def self_test():
    """Prove the checks reject bad input; raises AssertionError if a check has gone blind."""
    global ROOT
    with tempfile.TemporaryDirectory() as t:
        def skill(dirname, fm):
            d = Path(t) / dirname
            d.mkdir()
            (d / "SKILL.md").write_text(f"---\n{fm}\n---\n\n# Body\n" if fm is not None else "# none\n")
            return d
        assert any("must match directory" in p for p in check_skill(skill("other", "name: x\ndescription: d")))
        for bad in ("Bad", "-x", "a--b", "a" * 65):
            assert any("invalid name" in p for p in check_skill(skill(bad, f"name: {bad}\ndescription: d"))), bad
        assert any("description" in p for p in check_skill(skill("long", "name: long\ndescription: " + "x" * 1025)))
        assert check_skill(skill("nofm", None))
        assert check_skill(skill("good", "name: good\ndescription: d")) == []
        bare = check_skill_contract(skill("bare", "name: bare\ndescription: d"), CONTRACT[WORTHWHILE])
        assert any(p.startswith("SKILL.md: lost required rule text") for p in bare), bare
        assert any(p.startswith("references/setup.md: missing") for p in bare), bare
        assert check_skill_contract(Path(t) / "absent", CONTRACT[COUNCIL])  # no SKILL.md: reports, does not crash
        assert check_docs_cover(["a", "b"], {"R": "a@m", "I": "install a@m b@m."}, "m") == ["b: missing from R"]
        for near in ("x-b@m", "b@m.ai", "b@m-beta", "b@mm"):
            assert check_docs_cover(["b"], {"R": near}, "m") == ["b: missing from R"], near
        assert version_problems("p", ["1.0.0", "1.0.0"]) == []
        assert version_problems("p", ["1.0.0", "0.9.0"])
        assert version_problems("p", ["1.0.0", None])
        assert check_scenarios([{"id": "a", "prompt": "x @@FIXTURE:missing.md@@", "rubric": "r"}, {"id": "a"}], Path(t))

        old, ROOT = ROOT, Path(t)
        try:
            def scan(name, content):
                f = Path(t) / "scan" / name
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text(content)
                return check_secrets_and_privacy([f])
            assert scan("notes.md", "token ghp_" + "a" * 36)
            assert scan("cfg.json", '{"k": "fc-' + "0" * 32 + '"}')
            for private in ("preferences.md", ".env", "cases/tv-1.md"):
                assert scan(private, "x"), private
            assert scan("assets/preferences.example.md", "Market: US") == []
            assert scan("docs/x.md", "see /home/alice/.config/x")
            assert scan("tests/fixtures/y.md", "/Users/bob/notes")
            assert scan("docs/ok.md", "default ~/.lifeops/x and /home/<user>/ placeholder") == []
            assert scan("docs/bare.md", "path is /home/alice")
            assert scan("docs/win.md", "C:\\Users\\carol\\x")
            assert scan("roster.json", "{}")
        finally:
            ROOT = old
    with tempfile.TemporaryDirectory() as t:  # catalog checks, in a clean tree
        old, ROOT = ROOT, Path(t)
        try:
            claude, codex = Path(t) / ".claude-plugin/marketplace.json", Path(t) / ".agents/plugins/marketplace.json"
            assert sum(": missing" in p for p in check_json()) == 2
            for f in (claude, codex):
                f.parent.mkdir(parents=True)
            def cats(c, x):
                claude.write_text(c)
                codex.write_text(x)
                return check_json()
            empty = '{"name": "m", "owner": {}, "plugins": []}'
            assert cats(empty, empty) == []
            assert any("invalid JSON" in p for p in cats("{", empty))
            for bad in ("[]", "null", '{"plugins": null}', '{"plugins": [{}]}'):
                assert any("must be an object" in p for p in cats(bad, empty)), bad
            assert any("must point to ./plugins/a" in p for p in cats(
                '{"name": "m", "owner": {}, "plugins": [{"name": "a", "source": "./other/a"}]}', empty))
            (Path(t) / "plugins/stray").mkdir(parents=True)
            assert any("folders and catalog differ" in p for p in cats(empty, empty))
        finally:
            ROOT = old


def main():
    self_test()
    files = tracked_files()
    md_files = [f for f in files if f.suffix == ".md" and f.is_file()]
    problems = check_json() + check_links(md_files) + check_secrets_and_privacy(files)
    if (ROOT / WORTHWHILE).is_dir():  # if it is gone, check_json reports the catalog mismatch
        problems += check_registries(ROOT / WORTHWHILE)
    for md in sorted(ROOT.glob("plugins/*/skills/*/SKILL.md")):  # every skill: routing; CONTRACT adds rule phrases
        rel = md.parent.relative_to(ROOT).as_posix()
        problems += check_skill_contract(md.parent, CONTRACT.get(rel, {}))
    catalog = load_catalog(".claude-plugin/marketplace.json")  # None: check_json has already reported it
    if catalog and isinstance(catalog.get("name"), str):
        docs = {d: (ROOT / d).read_text(encoding="utf-8") if (ROOT / d).is_file() else "" for d in ("README.md", "docs/installation.md")}
        problems += check_docs_cover([p["name"] for p in catalog["plugins"]], docs, catalog["name"])
    for sf in sorted(ROOT.glob("tests/*scenarios.json")):
        problems += check_scenarios(json.loads(sf.read_text()), ROOT / "tests/fixtures", sf.name)
    for p in problems:
        print(f"FAIL {p}")
    print(f"{'FAILED' if problems else 'OK'}: {len(problems)} problem(s), {len(files)} files checked")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
