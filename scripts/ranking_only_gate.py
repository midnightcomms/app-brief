#!/usr/bin/env python3
"""Allow a dated CVE review only when a cloud run changes rankings alone.

This is a publication scope check, not a substitute for catalog, schema, or
detection validation. The ordinary publication path remains strict.
"""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOTS = frozenset(f"data/rankings/{name}.json" for name in (
    "windows", "macos", "linux", "desktop", "asia", "workplace", "web"))
CHART_MARKDOWN = re.compile(r"^ranked-(?:apps|asia)/[a-z0-9-]+/[A-Za-z0-9._-]+\.md$")


def _git(root: Path, *args: str) -> bytes:
    result = subprocess.run(["git", *args], cwd=root, capture_output=True, check=False)
    if result.returncode:
        raise ValueError("ranking-only publication requires a working Git checkout")
    return result.stdout


def assert_ranking_only_changes(root: Path = ROOT) -> list[str]:
    """Reject any modified or untracked source outside ranked data and Markdown."""
    root = root.resolve()
    checkout = Path(_git(root, "rev-parse", "--show-toplevel").decode("utf-8").strip()).resolve()
    if checkout != root:
        raise ValueError("ranking-only publication requires the repository root")

    tracked = _git(root, "diff", "--name-only", "--no-renames", "-z", "HEAD", "--")
    untracked = _git(root, "ls-files", "--others", "--exclude-standard", "-z", "--")
    try:
        changes = sorted(set((tracked + untracked).decode("utf-8").strip("\0").split("\0")))
    except UnicodeDecodeError as exc:
        raise ValueError("ranking-only publication has a non-UTF-8 path") from exc
    if not changes or changes == [""]:
        raise ValueError("ranking-only publication needs a ranking change")

    for name in changes:
        if name not in SNAPSHOTS and not CHART_MARKDOWN.fullmatch(name):
            raise ValueError(f"ranking-only publication rejects changed path: {name!r}")
        path = root / name
        if any(part.is_symlink() for part in (path, *path.parents) if part != root):
            raise ValueError(f"ranking-only publication rejects a symlink: {name!r}")
        if path.exists() and not path.is_file():
            raise ValueError(f"ranking-only publication needs a regular file: {name!r}")
    return changes


if __name__ == "__main__":
    paths = assert_ranking_only_changes()
    print(f"Ranking-only file scope passed: {len(paths)} changed paths")
