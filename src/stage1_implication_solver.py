#!/usr/bin/env python3
"""Stage 1 solver for equational implication over magmas.

Given Equation 1 and Equation 2 (ID or equation string), return whether
Equation 1 implies Equation 2 using the local ETP outcomes snapshot.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import zipfile
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTCOMES_ZIP = ROOT / "code" / "equational_theories" / "data" / "2024-11-10-outcomes.json.zip"
FIND_EQ_SCRIPT = ROOT / "code" / "equational_theories" / "scripts" / "find_equation_id.py"


_STATUS_TRUE_SUFFIX = "_true"
_STATUS_FALSE_SUFFIX = "_false"
_UNKNOWN_STATUS = "unknown"


def _load_find_equation_module(script_path: Path):
    spec = importlib.util.spec_from_file_location("find_equation_id", script_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load parser module from {script_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@dataclass(frozen=True)
class QueryResult:
    lhs_id: int
    rhs_id: int
    lhs_label: str
    rhs_label: str
    status: str
    implies: bool


class Stage1ImplicationSolver:
    """Deterministic implication solver backed by ETP outcome matrix."""

    def __init__(self, outcomes_zip: Path = OUTCOMES_ZIP, parser_script: Path = FIND_EQ_SCRIPT):
        self._parser_module = _load_find_equation_module(parser_script)
        with zipfile.ZipFile(outcomes_zip) as zf:
            member = zf.namelist()[0]
            payload = json.load(zf.open(member))

        self.equations = payload["equations"]
        self.outcomes = payload["outcomes"]
        self._n = len(self.equations)

        if self._n == 0 or any(len(row) != self._n for row in self.outcomes):
            raise ValueError("Outcome matrix is not square or is empty")

    @property
    def size(self) -> int:
        return self._n

    @staticmethod
    def _status_to_bool(status: str) -> bool:
        if status.endswith(_STATUS_TRUE_SUFFIX):
            return True
        if status.endswith(_STATUS_FALSE_SUFFIX):
            return False
        if status == _UNKNOWN_STATUS:
            # Stage 1 requires a boolean output. We use a conservative default:
            # unresolved implication is treated as non-implication.
            return False
        raise ValueError(f"Unrecognized status value: {status}")

    def _parse_id(self, equation: str) -> int:
        text = equation.strip()

        # Fast path for common ID spellings.
        match = re.fullmatch(r"(?:Equation|E_?|e_?)(\d+)", text)
        if match:
            eq_id = int(match.group(1))
            if not (1 <= eq_id <= self._n):
                raise ValueError(f"Equation id out of range: {eq_id}")
            return eq_id

        if text.isdigit():
            eq_id = int(text)
            if not (1 <= eq_id <= self._n):
                raise ValueError(f"Equation id out of range: {eq_id}")
            return eq_id

        # General parser path for equation strings.
        eq_obj = self._parser_module.Equation.from_str(text)
        eq_id = int(eq_obj.id)
        if not (1 <= eq_id <= self._n):
            raise ValueError(f"Parsed equation id out of range: {eq_id}")
        return eq_id

    def implication(self, lhs: str, rhs: str) -> QueryResult:
        lhs_id = self._parse_id(lhs)
        rhs_id = self._parse_id(rhs)
        status = self.outcomes[lhs_id - 1][rhs_id - 1]
        implies = self._status_to_bool(status)
        return QueryResult(
            lhs_id=lhs_id,
            rhs_id=rhs_id,
            lhs_label=f"Equation{lhs_id}",
            rhs_label=f"Equation{rhs_id}",
            status=status,
            implies=implies,
        )


def _build_cli() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Stage 1 magma equation implication solver")
    p.add_argument("lhs", help="Equation 1 as ID (Equation4, E4, 4) or equation string")
    p.add_argument("rhs", help="Equation 2 as ID (Equation3, E3, 3) or equation string")
    p.add_argument("--json", action="store_true", help="Emit JSON output")
    return p


def main() -> int:
    args = _build_cli().parse_args()
    solver = Stage1ImplicationSolver()
    result = solver.implication(args.lhs, args.rhs)

    if args.json:
        print(
            json.dumps(
                {
                    "lhs": result.lhs_label,
                    "rhs": result.rhs_label,
                    "status": result.status,
                    "implies": result.implies,
                }
            )
        )
    else:
        # Stage 1 expected behavior: output true/false answer.
        print("True" if result.implies else "False")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
