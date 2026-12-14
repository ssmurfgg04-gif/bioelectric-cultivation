"""Shared experiment utilities: deterministic output dirs, JSON dump, plot style.

This is the canonical home for shared experiment boilerplate (Phase 1 of
docs/REVIEW-organization.md). ``experiments.viz`` re-exports this module for
backward compatibility.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RESULTS_DIR = str(ROOT / "results")
FIGURES_DIR = str(ROOT / "results" / "figures")

# one consistent, low-saturation scientific palette
PALETTE = {
    "primary": "#1a5276",
    "accent": "#c0392b",
    "good": "#1e8449",
    "warn": "#b7950b",
    "muted": "#7f8c8d",
    "line2": "#2874a6",
    "line3": "#9b59b6",
}

# Common deterministic seed banks (experiments may define their own).
SEEDS_5 = (1, 2, 3, 4, 5)
SEEDS_10 = tuple(range(1, 11))
SEEDS_20 = tuple(range(1, 21))


def setup() -> tuple[str, str]:
    os.makedirs(FIGURES_DIR, exist_ok=True)
    plt.rcParams.update({
        "figure.dpi": 130,
        "savefig.dpi": 150,
        "font.size": 9,
        "axes.titlesize": 10,
        "axes.labelsize": 9,
        "legend.fontsize": 8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.alpha": 0.25,
        "grid.linewidth": 0.5,
    })
    return RESULTS_DIR, FIGURES_DIR


def _git_commit_short() -> str | None:
    try:
        r = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=ROOT, capture_output=True, text=True, timeout=5)
        if r.returncode == 0:
            s = r.stdout.strip()
            return s or None
    except Exception:
        pass
    return None


def log(msg: str) -> None:
    """Flush-safe progress print (shared _p convention)."""
    print(msg, flush=True)


# Backward-compat alias used by many experiment scripts.
_p = log


def dump_json(name: str, obj: dict) -> str:
    os.makedirs(RESULTS_DIR, exist_ok=True)
    path = os.path.join(RESULTS_DIR, name)
    with open(path, "w") as f:
        json.dump(obj, f, indent=2, default=float)
    return path


def write_result(name: str, obj: dict, *, seeds=None, exp: str | None = None,
                 default=float) -> str:
    """Write a result JSON with a provenance envelope.

    Existing keys in *obj* win (callers may set their own fields). The
    envelope adds ``exp``/``script``/``seeds``/``argv``/``git_commit`` only
    when missing.
    """
    os.makedirs(RESULTS_DIR, exist_ok=True)
    path = os.path.join(RESULTS_DIR, name)
    script = Path(sys.argv[0]).name if sys.argv else None
    envelope = {
        "exp": exp or Path(name).stem,
        "script": script,
        "seeds": list(seeds) if seeds is not None else None,
        "argv": sys.argv[:],
        "git_commit": _git_commit_short(),
    }
    out = {**envelope, **obj}
    with open(path, "w") as f:
        json.dump(out, f, indent=2, default=default)
    return path


def fig_path(name: str) -> str:
    os.makedirs(FIGURES_DIR, exist_ok=True)
    return os.path.join(FIGURES_DIR, name)
