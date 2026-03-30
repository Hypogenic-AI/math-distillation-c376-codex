#!/usr/bin/env python3
"""Run computational verification for the Stage 1 implication solver."""

from __future__ import annotations

import hashlib
import json
import random
import time
from collections import Counter
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from stage1_implication_solver import Stage1ImplicationSolver


ROOT = Path(__file__).resolve().parents[1]
RESULTS_DIR = ROOT / "results"
PLOTS_DIR = RESULTS_DIR / "plots"
SEED = 42


def _hash_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    random.seed(SEED)
    np.random.seed(SEED)

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    PLOTS_DIR.mkdir(parents=True, exist_ok=True)

    solver = Stage1ImplicationSolver()
    n = solver.size
    total_pairs = n * n

    statuses = Counter()
    bool_counts = Counter()

    for row in solver.outcomes:
        statuses.update(row)
        for status in row:
            bool_counts[solver._status_to_bool(status)] += 1

    coverage = (bool_counts[True] + bool_counts[False]) / total_pairs

    # Known example from prompt.
    example = solver.implication("E4", "E3")

    # Parse robustness examples.
    parse_examples = [
        ("E4", "E3"),
        ("Equation4", "Equation3"),
        ("4", "3"),
        ("x = x * y", "x = x * x"),
        ("x=x.y", "x=x*x"),
    ]
    parse_results = []
    for lhs, rhs in parse_examples:
        r = solver.implication(lhs, rhs)
        parse_results.append(
            {
                "lhs_input": lhs,
                "rhs_input": rhs,
                "lhs": r.lhs_label,
                "rhs": r.rhs_label,
                "status": r.status,
                "implies": r.implies,
            }
        )

    # Latency benchmark over random queries.
    trials = 10000
    random_pairs = [
        (random.randint(1, n), random.randint(1, n))
        for _ in range(trials)
    ]
    t0 = time.perf_counter()
    for lhs_id, rhs_id in random_pairs:
        solver.implication(f"E{lhs_id}", f"E{rhs_id}")
    elapsed = time.perf_counter() - t0
    mean_latency_ms = (elapsed / trials) * 1000

    # Plot status distribution.
    ordered_statuses = sorted(statuses.items(), key=lambda kv: kv[0])
    labels = [k for k, _ in ordered_statuses]
    values = [v for _, v in ordered_statuses]

    plt.figure(figsize=(10, 5))
    plt.bar(labels, values)
    plt.title("Implication Outcome Status Distribution (ETP 2024-11-10 snapshot)")
    plt.ylabel("Count")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    status_plot = PLOTS_DIR / "status_distribution.png"
    plt.savefig(status_plot, dpi=150)
    plt.close()

    metrics = {
        "seed": SEED,
        "dataset": "code/equational_theories/data/2024-11-10-outcomes.json.zip",
        "num_equations": n,
        "total_pairs": total_pairs,
        "coverage": coverage,
        "status_counts": dict(statuses),
        "boolean_counts": {"true": bool_counts[True], "false": bool_counts[False]},
        "example_E4_implies_E3": {
            "status": example.status,
            "implies": example.implies,
        },
        "mean_latency_ms": mean_latency_ms,
    }
    stable_metrics = {
        k: v for k, v in metrics.items() if k != "mean_latency_ms"
    }

    metrics_path = RESULTS_DIR / "metrics.json"
    stable_metrics_path = RESULTS_DIR / "metrics_stable.json"
    parse_path = RESULTS_DIR / "parse_examples.json"

    metrics_path.write_text(json.dumps(metrics, indent=2))
    stable_metrics_path.write_text(json.dumps(stable_metrics, indent=2))
    parse_path.write_text(json.dumps(parse_results, indent=2))

    # Determinism check via hash of non-timing metrics only.
    deterministic_hash = _hash_file(stable_metrics_path)
    determinism = {
        "metrics_stable_sha256": deterministic_hash,
        "note": "Re-run this script and compare hash to verify deterministic logical outputs.",
    }
    (RESULTS_DIR / "determinism_check.json").write_text(json.dumps(determinism, indent=2))

    print(json.dumps(metrics, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
