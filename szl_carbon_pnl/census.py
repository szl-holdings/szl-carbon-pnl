"""Dependency-manifest census over a tree of repo clones.

Counts what is actually on disk - no repo is invented, no manifest guessed.
"""
from __future__ import annotations

import os

MANIFESTS = {
    "requirements.txt": "python",
    "pyproject.toml": "python",
    "setup.py": "python",
    "package.json": "node",
    "Cargo.toml": "rust",
    "Dockerfile": "container",
    "go.mod": "go",
}


def census_tree(root: str) -> dict:
    """Walk root; for each top-level dir (a repo clone), count manifests found.

    Only the top level of each repo is checked (depth 1) plus a shallow
    .github check is skipped - honest about what a manifest census sees.
    """
    repos = []
    for name in sorted(os.listdir(root)):
        path = os.path.join(root, name)
        if not os.path.isdir(path):
            continue
        found = {}
        for manifest, kind in MANIFESTS.items():
            if os.path.isfile(os.path.join(path, manifest)):
                found[manifest] = kind
        repos.append({"repo": name, "manifests": found})
    with_manifests = sum(1 for r in repos if r["manifests"])
    kinds = {}
    for r in repos:
        for kind in set(r["manifests"].values()):
            kinds[kind] = kinds.get(kind, 0) + 1
    return {
        "root": root,
        "repos_scanned": len(repos),
        "repos_with_manifests": with_manifests,
        "kind_totals": kinds,
        "repos": repos,
    }
