# Mathematics Distillation Challenge (Stage 1)

This workspace implements a reproducible Stage 1 solver for equational implication over magmas.
Given Equation 1 and Equation 2, the solver returns a strict boolean (`True`/`False`) using canonical equation parsing plus ETP outcome-matrix lookup.

## Key Results
- Full coverage over all 22,033,636 ordered equation pairs in the local ETP snapshot.
- Prompt example validated: `E4 => E3` (`x = x*y` implies `x = x*x`) returns `True`.
- Deterministic logical outputs across repeated runs (`metrics_stable` hash match).

## Reproduce
```bash
source .venv/bin/activate
python src/stage1_implication_solver.py "E4" "E3"
python src/stage1_implication_solver.py "x = x * y" "x = x * x"
python src/run_stage1_analysis.py
```

## File Structure
- `planning.md`: full research plan and motivation/novelty assessment
- `definitions.md`: formal definitions and Stage 1 mapping policy
- `cheatsheet.txt`: plain-text prompt guidance for Stage 1 behavior
- `src/stage1_implication_solver.py`: core solver
- `src/run_stage1_analysis.py`: computational verification pipeline
- `results/`: metrics, determinism hashes, parse examples, and plots
- `REPORT.md`: full research report with methods and results

See `REPORT.md` for complete methodology and analysis.
