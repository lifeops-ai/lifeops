#!/usr/bin/env python3
"""Build upload archives from the canonical sources into dist/ (gitignored).

For every plugin under plugins/:
  dist/<plugin>-plugin-<ver>.zip   claude.ai Customize > Plugins "Upload plugin"
  dist/<skill>-skill-<ver>.zip     claude.ai Customize > Skills upload (skill folder at zip root)

Archives are generated, never committed. Private files such as preferences.md
or a council roster are refused.
"""
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FORBIDDEN = re.compile(r"(^|/)(\.env|preferences\.md|roster\.json|cases/|\.lifeops/|\.DS_Store)")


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


def build(zip_path, src, arc_root):
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        n = add_tree(zf, src, arc_root)
    with zipfile.ZipFile(zip_path) as zf:
        assert zf.testzip() is None
    print(f"{zip_path.relative_to(ROOT)}: {n} files")


def main():
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    for plugin in sorted(p for p in (ROOT / "plugins").iterdir() if p.is_dir()):
        version = json.loads((plugin / ".claude-plugin/plugin.json").read_text())["version"]
        build(dist / f"{plugin.name}-plugin-{version}.zip", plugin, "")
        for skill in sorted(s for s in (plugin / "skills").iterdir() if s.is_dir()):
            build(dist / f"{skill.name}-skill-{version}.zip", skill, skill.name)


if __name__ == "__main__":
    main()
