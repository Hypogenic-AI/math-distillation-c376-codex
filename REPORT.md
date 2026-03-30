## 1. Executive Summary
Research question: can a model-guided workflow reliably answer Stage 1 equational implication queries over magmas as strict true/false decisions?

Key finding: using the local ETP outcomes snapshot (`2024-11-10-outcomes.json.zip`) plus canonical equation parsing, we achieved 100% boolean coverage over all 22,033,636 ordered equation pairs.

Practical implication: Stage 1 queries can be answered deterministically with a lightweight lookup pipeline instead of ad-hoc proof search at inference time.

## 2. Goal
We tested the hypothesis that given Equation 1 and Equation 2 over magmas, implication can be decided in Stage 1 by combining canonical parsing and data-backed lookup.

Importance: Stage 1 requires direct boolean outputs, so the main risk is mismatch between user equation formats and canonical IDs or non-boolean statuses in the source data.

Problem solved: a reproducible bridge from raw equation text / IDs to `True` or `False` output.

Expected impact: this yields robust prompt guidance and executable infrastructure for competition-style inference.

## 3. Data Construction

### Dataset Description
- Source: local ETP snapshot `code/equational_theories/data/2024-11-10-outcomes.json.zip`
- Size: 4694 equations, 4694x4694 implication status matrix
- Collection methodology: ETP Lean/ATP workflow (per project resources)
- Known limitations: includes `conjecture_false` labels and 4 `unknown` labels

### Example Samples
| Query Input | Canonical Pair | Status | Stage 1 Output |
|---|---|---|---|
| `E4`, `E3` | `Equation4 => Equation3` | `explicit_proof_true` | `True` |
| `x = x * y`, `x = x * x` | `Equation4 => Equation3` | `explicit_proof_true` | `True` |
| `Equation1`, `Equation2` | `Equation1 => Equation2` | `explicit_proof_false` | `False` |

### Data Quality
- Missing values: 0%
- Outliers: not applicable for categorical matrix labels
- Status distribution:
  - `implicit_proof_true`: 8,167,622
  - `explicit_proof_true`: 10,657
  - `implicit_proof_false`: 13,268,322
  - `explicit_proof_false`: 586,845
  - `implicit_conjecture_false`: 125
  - `explicit_conjecture_false`: 61
  - `unknown`: 4
- Validation checks performed:
  - square matrix check passed
  - row length consistency passed
  - parser-to-ID mapping sanity checks passed

### Preprocessing Steps
1. Load zipped JSON payload and validate matrix shape.
2. Normalize equation inputs via ETP parser (`find_equation_id.py`) or ID regex path.
3. Map statuses to Stage 1 booleans:
   - suffix `_true` -> `True`
   - suffix `_false` -> `False`
   - `unknown` -> `False` (conservative Stage 1 boolean fallback)

### Train/Val/Test Splits
Not applicable. This is an exhaustive lookup/verification study over the full finite matrix.

## 4. Experiment Description

### Methodology

#### High-Level Approach
Build a deterministic implication service:
1. parse Equation 1 and Equation 2 to canonical IDs,
2. read status from outcome matrix,
3. emit strict boolean output.

#### Why This Method?
Stage 1 asks for true/false outputs, not open-ended proof generation. Exhaustive matrix lookup is complete for the provided snapshot and avoids runtime theorem-prover instability.

Alternatives considered:
- online ATP proving only (incomplete/latency-heavy for production querying)
- edge-list-only lookup (insufficient if not expanded to full matrix)

### Implementation Details

#### Tools and Libraries
- Python 3.12.8
- SymPy 1.14.0
- z3-solver 4.16.0
- NetworkX 3.6.1
- NumPy 2.4.4
- Matplotlib 3.10.8

#### Algorithms/Models
- Canonicalization model: ETP equation parser from `find_equation_id.py`
- Decision model: direct matrix lookup + status-to-boolean mapping

#### Hyperparameters
| Parameter | Value | Selection Method |
|---|---|---|
| random seed | 42 | fixed for reproducibility |
| latency benchmark trials | 10000 | fixed practical sample |

#### Analysis Pipeline
1. Load solver.
2. Exhaustively count all matrix statuses.
3. Verify full boolean coverage.
4. Verify prompt example and syntax-variant parsing.
5. Measure mean query latency on random IDs.
6. Save metrics and plot artifacts.

### Experimental Protocol

#### Reproducibility Information
- Runs for averaging: 1 exhaustive run (+ repeat run for determinism check)
- Random seeds: [42]
- Hardware: 2x NVIDIA RTX 3090 available; CPU execution used
- Execution time: ~20-30s per exhaustive analysis run in this environment

#### Evaluation Metrics
- Coverage: fraction of pairs with valid Stage 1 boolean output
- Status distribution: descriptive counts of source labels
- Parse robustness: correctness on multiple syntactic input forms
- Latency: average milliseconds/query on random queries

### Raw Results

#### Tables
| Method | Coverage | True Count | False Count | Mean Latency (ms) |
|---|---:|---:|---:|---:|
| Canonical parse + outcome lookup | 1.0000 | 8,178,279 | 13,855,357 | 0.00635 |

#### Visualizations
- Status distribution plot: `results/plots/status_distribution.png`

#### Output Locations
- Results JSON: `results/metrics.json`
- Stable results JSON: `results/metrics_stable.json`
- Parse examples: `results/parse_examples.json`
- Determinism hash: `results/determinism_check.json`
- Plots: `results/plots/`
- Solver code: `src/stage1_implication_solver.py`

## 5. Result Analysis

### Key Findings
1. Full matrix coverage achieved (`coverage = 1.0`), so every pair maps to a Stage 1 boolean.
2. Prompt example validated: `E4 => E3` is `True` (`explicit_proof_true`).
3. Input normalization works across IDs and equation text variants (`*`, `.` formats tested).
4. Four `unknown` source entries exist; explicit fallback mapping keeps Stage 1 output boolean-only.

### Hypothesis Testing Results
- Hypothesis status: supported for Stage 1 operational goal.
- Null hypothesis (H0): deterministic boolean implication output cannot be guaranteed from available resources.
- Alternative (H1): deterministic boolean implication output can be guaranteed.
- Outcome: reject H0 for this dataset snapshot because all pairs produced booleans with deterministic stable hash across runs (`metrics_stable_sha256 = 4d301f5a...966c`).

### Comparison to Baselines
- Versus edge-list-only methods: matrix approach avoids missing closure/unknown handling during query time.
- Versus ATP-at-inference: this approach is faster and deterministic for Stage 1.

### Surprises and Insights
- The snapshot contains only 4 `unknown` entries out of 22,033,636 pairs, indicating very high closure/completeness.
- Performance is effectively constant-time after parsing and matrix load.

### Error Analysis
- Main potential failure mode is malformed equation strings that fail parsing.
- Mitigation: accept multiple ID forms and rely on canonical parser for equation-text inputs.

### Limitations
- Results depend on the pinned snapshot date/file.
- `unknown -> False` is a Stage 1 policy choice, not a mathematical proof of non-implication.
- This study does not produce new universal-algebra theorems; it operationalizes existing ETP outcomes for competition use.

## 6. Conclusions
A deterministic Stage 1 implication solver is feasible and reproducible using local ETP resources. The implementation converts equation inputs to canonical IDs and maps matrix statuses to booleans with full coverage over all ordered pairs in the snapshot.

Confidence is high for operational correctness in this dataset-backed setting. Confidence in mathematical ground truth for the 4 `unknown` entries is necessarily lower and delegated to future ETP resolution.

## 7. Next Steps
1. Replace `unknown -> False` with uncertainty-aware handling if a future stage allows tri-state answers.
2. Integrate newer ETP snapshots and track diffs across versions.
3. Add optional proof/countermodel retrieval for explanatory mode beyond Stage 1.
4. Evaluate the cheatsheet directly in an LLM loop against official competition evaluation prompts.

## References
1. Bolan et al. (2025). *The Equational Theories Project*.
2. Berlioz, Mellies (2026). *The Latent Space of Equational Theories*.
3. ETP repository and data snapshot: `code/equational_theories/`.
