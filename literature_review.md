# Literature Review: Mathematics Distillation Challenge

## Review Scope

### Research Question
Given two equations over magmas, can we determine whether Equation 1 implies Equation 2, with model-generated guidance and mathematical reasoning?

### Inclusion Criteria
- Directly studies implication/non-implication between magma identities.
- Provides formal proof workflows, decision procedures, or counterexample construction methods.
- Supplies computational tooling directly usable for implication checking.

### Exclusion Criteria
- Equational logic papers not tied to magma-style identity implication.
- Papers without usable methods (neither theorem/proof technique nor algorithmic approach).

### Time Frame
- Foundational background + 2015-2026 focus on current tooling and collaborative formal methods.

### Sources
- paper-finder script output
- arXiv/open PDFs
- ETP GitHub repository

## Search Log

| Date | Query | Source | Results | Notes |
|------|-------|--------|---------|-------|
| 2026-03-30 | equational logic magmas implication between identities | paper-finder | 37 papers | Ranked list obtained; relevance scores used |
| 2026-03-30 | targeted retrieval of top-ranked and method papers | arXiv/open web | 6 PDFs downloaded | Priority to relevance >=2 and directly applicable methods |

## Research Area Overview
The topic sits in universal algebra and equational logic (MSC 08Axx, 03C05, 68Txx for automated reasoning support). The central problem is semantic entailment between two identities over magmas:

- General implication: `E1 |= E2` (all magmas)
- Finite implication: `E1 |=_fin E2` (all finite magmas)

The modern state-of-the-art is a hybrid of theorem proving, finite model search, and formal verification in Lean.

## Key Definitions

Definition 1 (Magma): A set `M` with one binary operation `◇ : M x M -> M`.

Definition 2 (Equational law / identity): A universally quantified equation between two terms built from variables and `◇`.

Definition 3 (Implication between laws): `E1 |= E2` if every magma satisfying `E1` also satisfies `E2`.

Definition 4 (Finite implication): `E1 |=_fin E2` if every finite magma satisfying `E1` satisfies `E2`.

Definition 5 (Implication graph): Directed graph on laws with edge `E -> E'` iff implication holds.

Definition 6 (Equivalence class of laws): `E ~ E'` if both `E |= E'` and `E' |= E`.

Definition 7 (Counterexample model): A magma satisfying `E1` but not `E2`, certifying `E1 !|= E2`.

## Key Papers

### 1) The Equational Theories Project (Bolan et al., 2025)
- Source: arXiv:2512.07087
- Main results:
  - Completed essentially all implication/non-implication edges among 4694 order<=4 laws.
  - Formalized results in Lean, producing validated implication graph data.
  - Reports 22,033,636 resolved implication/non-implication outcomes with one notable finite-case holdout.
- Proof techniques:
  - ATP proving (Prover9, Vampire, etc.)
  - finite model search (Mace4, brute-force table search)
  - linear/affine model constructions (`x◇y = ax + by (+c)`)
  - translation-invariant and greedy extension constructions
  - canonizer-based syntactic normal-form arguments
- Relevance:
  - Directly addresses equation-to-equation implication over magmas.
  - Provides reusable workflow for combining machine guidance + human formal proof.

### 2) The Latent Space of Equational Theories (Berlioz, Mellies, 2026)
- Source: arXiv:2601.20759
- Main results:
  - Builds a model-theoretic latent embedding of equational theories from behavior over finite magmas.
  - Observes directional implication flows and clustering aligned with proof-theoretic implication structure.
- Techniques:
  - statistical embedding of theories
  - Stone-spectrum-inspired feature geometry
  - graph embedding and cluster analysis of implication structure
- Relevance:
  - Strong evidence for model-generated guidance in implication prediction/prioritization.

### 3) Baader & Kapur (2020)
- Source: IJCAR 2020
- Main results:
  - Ground identity word problem remains in P with commutative + extensional symbols.
  - Adding c-extensionality raises complexity to coNP.
- Techniques:
  - canonical rewrite systems
  - congruence closure and conservative extension constructions
- Relevance:
  - Complexity-sensitive algorithmic backbone for implication checking subproblems.

### 4) Alpay, Jipsen, Sugimoto (2022)
- Source: arXiv:2211.02804
- Main results:
  - Structural characterization of unary-determined distributive l-magmas.
  - Finite model enumeration and subdirect irreducible classification results.
- Relevance:
  - Useful model construction templates and algebraic constraints for counterexample generation.

### 5) Phillips & Vojtechovsky (2015)
- Source: open manuscript
- Main results:
  - Compact equational bases for loop-like structures in magma signatures with inverses/neutral variants.
- Relevance:
  - Demonstrates low-axiom characterization style helpful for selecting intermediate lemmas.

## Known Results (Prerequisite Theorems)

1. Birkhoff completeness theorem (standard UA): equational implication corresponds to derivability via substitutions/rewrite reasoning.
   - Used for: reducing semantic implication questions to proof search.

2. ETP large-scale implication classification (Bolan et al., 2025): order<=4 single-law implication graph is effectively resolved in Lean, with one finite-case open item highlighted.
   - Used for: immediate lookup baseline and training/evaluation target.

3. Baader-Kapur polynomial-time canonical-form results (2020): specific ground identity fragments are tractable; extended fragments can become coNP-hard.
   - Used for: selecting feasible automated-checking fragments.

## Proof Techniques in the Literature

- ATP saturation proving:
  - Used heavily in ETP for positive implications.
- Finite countermodel construction:
  - brute-force finite tables, Mace4/Vampire finite models.
- Linear/affine algebraic ansatz:
  - quickly yields parametric counterexamples.
- Greedy extension constructions:
  - builds infinite/finite structures satisfying one law while refuting another.
- Canonizer / normalization arguments:
  - prove implications or separations via term normal forms.
- ML/embedding-guided prioritization:
  - latent-space geometry suggests promising implication paths and candidate lemmas.

## Related Open Problems

- ETP-reported finite implication holdout:
  - whether law `E677` implies `E255` over finite magmas (`E677 |=_fin E255`) remained unresolved in the 2025 project snapshot.
- General challenge:
  - understanding when model-guided implication predictions can be converted into short human-readable formal proofs.

## Gaps and Opportunities

- Gap 1: Prediction-to-proof bridge.
  - High-accuracy model ranking exists, but converting predictions into robust proof objects is still bottlenecked.

- Gap 2: Finite-vs-general transfer criteria.
  - Need sharper criteria for when finite countermodels (or lack thereof) are informative for unrestricted magmas.

- Gap 3: Explainable guidance.
  - Latent-space methods identify flows/clusters but require interpretable lemma proposals for proof assistants.

## Recommendations for Proof Strategy

- Recommended approach:
  1) Use ETP implication graph data as prior.
  2) Use latent-space proximity/flow to prioritize candidate intermediate laws.
  3) Run ATP for quick proof attempts.
  4) If ATP fails, run finite-model and linear-ansatz counterexample search.
  5) Formalize successful outcomes in Lean.

- Key lemmas to establish:
  - Closure/transitivity steps between selected intermediate identities.
  - Rewriting-normalization lemmas converting target law forms.

- Potential obstacles:
  - Finite-only anomalies and ATP parameter sensitivity.
  - Cases requiring large/infinite constructions beyond brute force.

- Computational support:
  - `code/equational_theories/scripts/*`
  - Prover9/Mace4/Vampire/Z3
  - Graph analytics on implication DAG/SCC structure.
