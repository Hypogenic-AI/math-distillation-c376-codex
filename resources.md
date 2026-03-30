# Resources Catalog

## Summary
This catalog lists papers, prior results, and computational resources gathered for the Mathematics Distillation Challenge.

## Papers
Total papers downloaded: 6

| Title | Authors | Year | File | Key Results |
|-------|---------|------|------|-------------|
| The Equational Theories Project: Advancing Collaborative Mathematical Research at Scale | Bolan et al. | 2025 | papers/2512.07087_equational_theories_project.pdf | Near-complete implication/non-implication graph over 4694 magma laws |
| The Latent Space of Equational Theories | Berlioz, Mellies | 2026 | papers/2601.20759_latent_space_equational_theories.pdf | Latent embedding reveals implication flows and clustering |
| Deciding the Word Problem for Ground Identities with Commutative and Extensional Symbols | Baader, Kapur | 2020 | papers/2020_baader_kapur_ground_identities.pdf | Polynomial algorithms for key fragments; coNP rise under c-extensionality |
| Varieties of unary-determined distributive l-magmas and bunched implication algebras | Alpay, Jipsen, Sugimoto | 2022 | papers/2211.02804_unary_determined_dl_magmas.pdf | Structural/finite-model results for magma variants |
| A scoop from groups: Equational foundations for loops | Phillips, Vojtechovsky | 2015 | papers/2015_phillips_vojt_scoop_from_groups.pdf | Concise equational bases in loop-related magma settings |
| ETP project paper snapshot | ETP collaboration | 2025 | papers/2025_teorth_etp_project_page_paper.pdf | Living project manuscript and workflow references |

See `papers/README.md` for detailed descriptions.

## Prior Results Catalog

| Result | Source | Statement Summary | Used For |
|--------|--------|-------------------|----------|
| Birkhoff completeness for equations | Universal algebra standard refs (cited in ETP) | Semantic implication iff derivable by equational deduction | Core logical reduction |
| ETP implication graph completion (order<=4 laws) | Bolan et al., 2025 | Massive implication/non-implication dataset with Lean validation | Ground-truth lookup and benchmarking |
| Canonical rewriting for commutative+extensional ground identities | Baader-Kapur, 2020 | Decision in polynomial time for targeted fragments | Fast automated checks |
| Complexity jump with c-extensionality | Baader-Kapur, 2020 | Corresponding decision problem can be coNP | Complexity-aware method selection |
| Finite-model construction heuristics (linear/affine/greedy) | Bolan et al., 2025 | Effective refutation mechanisms for many non-implications | Counterexample generation |

## Computational Tools

| Tool | Purpose | Location | Notes |
|------|---------|----------|-------|
| ETP Lean repository | Formal implication/non-implication proofs | code/equational_theories/ | Main project resource |
| explore_magma.py | Evaluate equations on candidate magmas | code/equational_theories/scripts/explore_magma.py | Good for candidate filtering |
| generate_z3_counterexample.py | SMT counterexample attempts | code/equational_theories/scripts/generate_z3_counterexample.py | Fast falsification pass |
| process_implications.py | Closure and unknown-edge processing | code/equational_theories/scripts/process_implications.py | Graph-level analysis |
| SymPy | Symbolic algebra checks | project venv | Installed |
| Z3 solver | SMT search | project venv | Installed |
| NetworkX | Implication graph analysis | project venv | Installed |

## Resource Gathering Notes

### Search Strategy
- Used paper-finder first (`--mode fast` due service latency in diligent mode).
- Prioritized relevance>=2 from returned list and directly hypothesis-aligned papers.
- Added open-access foundational/method papers for algorithmic implication checking.

### Selection Criteria
- Direct relevance to magma equation implication.
- Concrete theorem/procedure value for proof construction.
- Availability of open PDF and computational artifacts.

### Challenges Encountered
- Semantic Scholar API rate limits (HTTP 429) blocked some metadata enrichment.
- Some listed papers lacked stable public PDF endpoints; replaced with high-relevance open alternatives.

## Recommendations for Proof Construction

1. Proof strategy: Use ETP graph as prior + latent-space ranking to pick intermediate identities, then prove via ATP/Lean or refute via finite models.
2. Key prerequisites: Birkhoff-style equational reasoning, canonical rewrite techniques, ETP model-construction templates.
3. Computational tools: ETP scripts, Z3 for quick falsification, ATP stack (Prover9/Mace4/Vampire) when available.
4. Potential difficulties: finite/general mismatch, hard finite holdout cases, ATP parameter tuning sensitivity.
