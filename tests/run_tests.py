"""Test harness: python -m tests.run_tests [--full] [--list]

Wires all 14 baseline test modules: the 13 always-on modules plus
test_falsification under --full. ``--list``/``--help`` prints the
module list without running anything.
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

ROOT = str(Path(__file__).resolve().parents[1])
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

BASE_MODULES = [
    "test_units",
    "test_reliability",
    "test_fidelity",
    "test_d3_semantics",
    "test_survival_fit",
    "test_vmem_inference",
    "test_deposits_and_safety",
    "test_exp23_alloc",
    "test_exp24_potentiate",
    "test_exp26_equilibrium",
    "test_gene_layer",
    "test_review_fixes",
    "test_stats_exact",
]

FULL_MODULES = [
    "test_falsification",
]


def _run_module(name: str) -> None:
    module = importlib.import_module(f"tests.{name}")
    main = getattr(module, "main", None)
    if callable(main):
        main()
        return
    # Pytest-style module without a main() wrapper (test_exp23_alloc,
    # test_exp24_potentiate): call its fixture-free test_* functions in
    # definition order, mirroring the main() convention above.
    for attr, fn in vars(module).items():
        if (
            attr.startswith("test_")
            and callable(fn)
            and getattr(fn, "__module__", None) == module.__name__
        ):
            fn()


def main() -> int:
    if "--list" in sys.argv or "--help" in sys.argv or "-h" in sys.argv:
        print("always-on modules:")
        for name in BASE_MODULES:
            print(f"  tests.{name}")
        print("full-only modules (--full):")
        for name in FULL_MODULES:
            print(f"  tests.{name}")
        print(f"total: {len(BASE_MODULES) + len(FULL_MODULES)} modules")
        return 0
    full = "--full" in sys.argv
    for name in BASE_MODULES:
        _run_module(name)
    if full:
        print("\n--- falsification suite (experiments) ---\n")
        for name in FULL_MODULES:
            _run_module(name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
