#!/usr/bin/env python3
"""Build upload archives from the canonical sources into dist/ (gitignored).

  dist/worthwhile-skill-<ver>.zip   claude.ai Customize > Skills upload (skill folder at zip root)
  dist/commerce-plugin-<ver>.zip    claude.ai Customize > Plugins "Upload plugin"
  dist/worthwhile-instructions-<ver>.md   one file for chat apps without skill support
                                    (Claude/ChatGPT Projects, custom GPTs, Gemini Gems)

Archives are generated, never committed. Only the files listed by git (or the
plugin tree) go in; private files such as preferences.md are refused.
"""
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins/commerce"
SKILL = PLUGIN / "skills/worthwhile"
FORBIDDEN = re.compile(r"(^|/)(\.env|preferences\.md|cases/|\.lifeops/|\.DS_Store)")


def add_tree(zf, src, arc_root):
    count = 0
    for f in sorted(src.rglob("*")):
        if not f.is_file():
            continue
        rel = f.relative_to(src).as_posix()
        if FORBIDDEN.search(rel):
            sys.exit(f"refusing to package private file: {rel}")
        zf.write(f, f"{arc_root}/{rel}" if arc_root else rel)
        count += 1
    return count


def main():
    version = json.loads((PLUGIN / ".claude-plugin/plugin.json").read_text())["version"]
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    skill_zip = dist / f"worthwhile-skill-{version}.zip"
    plugin_zip = dist / f"commerce-plugin-{version}.zip"
    with zipfile.ZipFile(skill_zip, "w", zipfile.ZIP_DEFLATED) as zf:
        n1 = add_tree(zf, SKILL, "worthwhile")
    with zipfile.ZipFile(plugin_zip, "w", zipfile.ZIP_DEFLATED) as zf:
        n2 = add_tree(zf, PLUGIN, "")
    # Single Markdown file: SKILL.md body, then every reference and asset, each under its path.
    single = dist / f"worthwhile-instructions-{version}.md"
    body = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("\n---\n", 1)[1]
    parts = [f"# Worthwhile {version} (single-file edition)\n\nThe files that SKILL.md refers to are included "
             "below, each under a heading with its path. Read the matching section where the text says to "
             "read a file.\n", "# File: SKILL.md\n" + body]
    for f in sorted(p for p in SKILL.rglob("*.md") if p.name != "SKILL.md"):
        rel = f.relative_to(SKILL).as_posix()
        if FORBIDDEN.search(rel):
            sys.exit(f"refusing to package private file: {rel}")
        parts.append(f"# File: {rel}\n\n" + f.read_text(encoding="utf-8"))
    single.write_text("\n\n".join(parts), encoding="utf-8")
    for z in (skill_zip, plugin_zip):
        with zipfile.ZipFile(z) as zf:
            assert zf.testzip() is None
    print(f"{skill_zip.relative_to(ROOT)}: {n1} files")
    print(f"{plugin_zip.relative_to(ROOT)}: {n2} files")
    print(f"{single.relative_to(ROOT)}: {len(parts) - 1} files, {len(single.read_text())} chars")


if __name__ == "__main__":
    main()
