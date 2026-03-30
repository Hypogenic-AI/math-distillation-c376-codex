## Definitions and Notation

### Algebraic Objects
- A magma is a pair `(M, *)` where `M` is a set and `* : M x M -> M` is a binary operation.
- An equation (identity) is a universally quantified equality `t(x1,...,xn) = s(x1,...,xn)` over the single binary operation.

### Implication Relation
Given equations `E1` and `E2`:
- `E1 |= E2` means every magma satisfying `E1` also satisfies `E2`.
- Stage 1 task: return boolean answer to "Does Equation 1 imply Equation 2?"

### Canonical Equation Indexing
- ETP uses 4694 canonical equations over magmas with at most 4 operations.
- We denote equation IDs as `EquationN` (equivalently `E_N`, `E N`, or integer `N`).
- Canonical equation parser: `code/equational_theories/scripts/find_equation_id.py`.

### Data Snapshot Used
- File: `code/equational_theories/data/2024-11-10-outcomes.json.zip`
- Contents:
  - `equations`: ordered list [`Equation1`, ..., `Equation4694`]
  - `outcomes`: 4694x4694 matrix of outcome statuses for implications `Equation_i => Equation_j`

### Outcome-to-Boolean Mapping for Stage 1
- If status ends with `_true`: output `True`.
- If status ends with `_false`: output `False`.
- If status is `unknown`: output `False` for Stage 1 boolean-only behavior (conservative fallback).
- Observed statuses in snapshot:
  - `implicit_proof_true`
  - `explicit_proof_true`
  - `implicit_proof_false`
  - `explicit_proof_false`
  - `implicit_conjecture_false`
  - `explicit_conjecture_false`
  - `unknown`

### Reproducibility Setup
- Python: local `.venv` environment only.
- Core packages: `sympy`, `z3-solver`, `networkx`, `numpy`, `matplotlib`.
- Seeds: fixed where stochastic sampling is used (`seed=42`).

### Success Condition
A Stage 1 solver is considered valid in this project if:
1. it parses valid equation strings/IDs into canonical ETP IDs,
2. returns a boolean for every pair in the 4694x4694 matrix,
3. produces deterministic outputs across repeated runs.
