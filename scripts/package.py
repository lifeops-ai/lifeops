#!/usr/bin/env python3
"""Build upload archives from the canonical sources into dist/ (gitignored).

For every plugin under plugins/:
  dist/<plugin>-plugin-<ver>.zip   claude.ai Customize > Plugins "Upload plugin"
  dist/<skill>-skill-<ver>.zip     claude.ai Customize > Skills upload (skill folder at zip root)

Only git-tracked files are packaged, so untracked or ignored files (a council
roster, decision records, caches) never reach an archive. Symlinks and private
file names are refused. Every archive is checked before any is written.
"""
import json
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FORBIDDEN = re.compile(r"(^|/)(\.env|preferences\.md|roster\.json|records/|cases/|\.lifeops/|\.DS_Store)", re.I)
VERSION = re.compile(r"^\d+\.\d+\.\d+(-[0-9A-Za-z.]+)?$")


def tracked(root):
    out = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "--", "plugins"],
                         check=True, capture_output=True).stdout
    return {root / p for p in out.decode().split("\0") if p}


def pick(src, files):
    """Files under src to archive, as (path, relative name). Raises ValueError on anything unsafe."""
    picked = []
    for f in sorted(f for f in files if src in f.parents):
        rel = f.relative_to(src).as_posix()
        if f.is_symlink() or any(p.is_symlink() for p in f.parents if src in p.parents or p == src):
            raise ValueError(f"refusing to package symlink: {rel}")
        if FORBIDDEN.search(rel):
            raise ValueError(f"refusing to package private file: {rel}")
        picked.append((f, rel))
    if not picked:
        raise ValueError(f"nothing tracked to package in {src}")
    return picked


def plan(root, files):
    """Every archive to build: {zip name: (arc_root, [(path, rel)])}. Raises ValueError before anything is written."""
    jobs = {}
    def add(name, arc_root, src):
        if name in jobs:
            raise ValueError(f"two archives would be named {name}")
        jobs[name] = (arc_root, pick(src, files))
    for plugin in sorted(p for p in (root / "plugins").iterdir() if p.is_dir() and not p.is_symlink()):
        manifest = json.loads((plugin / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        name, version = manifest.get("name"), manifest.get("version")
        if name != plugin.name or not isinstance(version, str) or not VERSION.match(version):
            raise ValueError(f"{plugin.name}: manifest needs name {plugin.name!r} and a version like 1.2.3")
        add(f"{name}-plugin-{version}.zip", "", plugin)
        skills = plugin / "skills"
        for skill in sorted(s for s in skills.iterdir() if (s / "SKILL.md").is_file()) if skills.is_dir() else []:
            add(f"{skill.name}-skill-{version}.zip", skill.name, skill)
    return jobs


def build(zip_path, arc_root, members):
    tmp = zip_path.with_suffix(".tmp")
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zf:
        for f, rel in members:
            zf.write(f, f"{arc_root}/{rel}" if arc_root else rel)
    with zipfile.ZipFile(tmp) as zf:
        if zf.testzip() is not None:
            sys.exit(f"{zip_path.name}: corrupt archive")
    tmp.replace(zip_path)
    print(f"dist/{zip_path.name}: {len(members)} files")


def self_test():
    with tempfile.TemporaryDirectory() as t:
        src = Path(t) / "plugins/p"
        (src / "skills/s").mkdir(parents=True)
        ok, secret = src / "skills/s/SKILL.md", Path(t) / "secret.md"
        for f in (ok, secret):
            f.write_text("x")
        assert pick(src, {ok}) == [(ok, "skills/s/SKILL.md")]
        for bad in ("roster.json", "Records/2026.md", ".ENV", "skills/s/preferences.md"):
            (src / bad).parent.mkdir(parents=True, exist_ok=True)
            (src / bad).write_text("x")
            try:
                pick(src, {ok, src / bad})
                raise AssertionError(bad)
            except ValueError:
                pass
        link = src / "notes.md"
        link.symlink_to(secret)
        try:
            pick(src, {ok, link})
            raise AssertionError("symlink")
        except ValueError:
            pass


def main():
    self_test()
    try:
        jobs = plan(ROOT, tracked(ROOT))
    except ValueError as e:
        sys.exit(str(e))
    dist = ROOT / "dist"
    if dist.is_symlink():
        sys.exit("dist/ must be a real directory")
    dist.mkdir(exist_ok=True)
    for name, (arc_root, members) in jobs.items():
        build(dist / name, arc_root, members)


if __name__ == "__main__":
    main()
