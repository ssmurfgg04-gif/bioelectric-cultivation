"""Backward-compat shim. Canonical implementation: experiments._common (Phase 1)."""

from experiments._common import (  # noqa: F401
    FIGURES_DIR,
    PALETTE,
    RESULTS_DIR,
    ROOT,
    SEEDS_5,
    SEEDS_10,
    SEEDS_20,
    dump_json,
    fig_path,
    log,
    setup,
    write_result,
    _p,
)
