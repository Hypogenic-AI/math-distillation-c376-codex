## Motivation & Novelty Assessment

### Why This Research Matters
Equational implication over magmas is a precise testbed for whether model guidance can produce reliable mathematical decisions, not just plausible prose. A robust Stage 1 workflow directly benefits benchmark participants by giving a reproducible true/false decision process grounded in formal project data. This also contributes to AI-for-math evaluation by separating data-backed implication decisions from unsupported reasoning.

### Gap in Existing Work
The literature and ETP resources provide large implication/non-implication datasets and proof artifacts, but Stage 1 requires operational prompt guidance and execution behavior that deterministically returns boolean answers per query instance. The missing piece is a compact, reproducible bridge from equation strings/IDs to strict true/false outputs aligned with ETP outcomes.

### Our Novel Contribution
We implement and validate a Stage 1 inference harness that maps user-provided equations to canonical ETP equation IDs and then to boolean implication labels using the local ETP outcome matrix. We additionally provide a practical plain-text cheatsheet for model behavior and verify full-coverage deterministic decisions on the 4694x4694 implication grid.

### Experiment Justification
- Experiment 1: Build parser+lookup solver. Needed to operationalize Stage 1 requirement (true/false answer for a pair of equations).
- Experiment 2: Run dataset-wide consistency checks. Needed to ensure every pair maps to a deterministic boolean without missing cases.
- Experiment 3: Run representative case studies and format-robustness tests. Needed to verify practical usage on equation IDs, equation strings, and alternate operator tokens (`*`, `.`).

## Research Question
Given two equations over magmas, can we determine whether Equation 1 implies Equation 2 and return a reliable Stage 1 true/false answer?

## Background and Motivation
The Equational Theories Project (ETP) provides a near-complete implication graph over 4694 canonical equations (order <= 4), with outcomes including proven and conjectured edges. Stage 1 of the competition asks for boolean implication decisions. A reproducible inference path from raw equation text to implication truth value is therefore the core requirement.

## Hypothesis Decomposition
- H1: Canonical equation parsing can map arbitrary user equation formatting to ETP IDs.
- H2: ETP outcome matrix can be converted to a deterministic boolean decision rule for Stage 1.
- H3: The resulting solver can cover all equation pairs with no runtime unknowns.
- H4: A concise cheatsheet can guide model behavior to output only true/false decisions.

## Proposed Methodology

### Approach
Use ETP's local data snapshot (`2024-11-10-outcomes.json.zip`) as authoritative labels for implication status and ETP's canonical parser (`find_equation_id.py`) for equation normalization and ID assignment. Map all status labels ending in `_true` to `True`; all labels ending in `_false` to `False`.

### Experimental Steps
1. Load and validate outcome matrix dimensions and equation index order.
2. Build solver API for inputs as equation strings or `EquationN`/`E_N` IDs.
3. Implement Stage 1 decision mapping from status string to boolean.
4. Verify known example (`E4 => E3`) and additional sampled edges.
5. Compute full-matrix coverage statistics and status distribution.
6. Export results artifacts (JSON summary + plots) and cheatsheet.

### Baselines
- Baseline 1: Direct edge lookup from `edge_list.csv` (limited to listed edges only).
- Baseline 2: Ad-hoc theorem prover attempts (non-deterministic and incomplete for Stage 1).
- Chosen method superiority: complete local matrix lookup gives deterministic O(1) query decisions after parsing.

### Evaluation Metrics
- Coverage: fraction of 4694x4694 pairs with returned boolean.
- Determinism: repeated runs produce identical outputs.
- Parsing robustness: successful canonicalization for multiple syntactic variants.
- Throughput: mean query latency in milliseconds.

### Statistical Analysis Plan
- Descriptive statistics for status counts and proportions.
- Determinism check by rerunning analysis and diffing JSON outputs.
- No inferential significance testing is required because this is an exhaustive finite evaluation over the available matrix.

## Expected Outcomes
- Support hypothesis: 100% pair coverage with deterministic true/false output and robust equation parsing.
- Refute hypothesis: missing statuses, parse failures on canonical forms, or nondeterministic outcomes across repeated runs.

## Timeline and Milestones
1. Resource review and setup (completed).
2. Planning + definitions documentation.
3. Solver implementation in `src/`.
4. Computational verification and metrics generation.
5. Final report and validation checklist.

## Potential Challenges
- Potential mismatch between user equation syntax and canonical parser expectations.
  Mitigation: support operators `*`, `.`, `◇`, and ID aliases.
- Presence of conjectural outcomes.
  Mitigation: explicit mapping to Stage 1 booleans and transparent reporting of status categories.
- Drift between data snapshots.
  Mitigation: pin to local snapshot file and record path/version/date in outputs.

## Success Criteria
- `stage1_implication_solver.py` returns boolean for all valid Equation IDs.
- Full matrix analysis shows 100% boolean coverage.
- Repeated analysis runs yield identical summary metrics.
- `cheatsheet.txt`, `REPORT.md`, and `README.md` document reproducible usage.
