# Computational Tools

## Tool 1: Equational Theories Project repository
- URL: https://github.com/teorth/equational_theories
- Purpose: Lean-formalized implication/non-implication graph over 4694 order<=4 magma equations.
- Location: code/equational_theories/
- Key scripts:
  - scripts/extract_implications.lean
  - scripts/process_implications.py
  - scripts/explore_magma.py
  - scripts/generate_z3_counterexample.py
  - scripts/generate_equation_explorer_graph.py
- Notes:
  - Includes Equation Explorer, Finite Magma Explorer, and graph data generators.
  - Contains proof artifacts and automation workflow used in ETP.

## Tool 2: Local Python packages in project venv
- SymPy (`sympy`): symbolic manipulation for algebraic sanity checks.
- Z3 (`z3-solver`): SMT-based counterexample search.
- NetworkX (`networkx`): implication graph analysis.
- pypdf (`pypdf`): chunking and reading PDF sources.
