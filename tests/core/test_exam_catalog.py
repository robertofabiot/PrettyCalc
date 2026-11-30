"""Pruebas del catálogo oficial de 131 numerales y verificación matemática exacta."""

from __future__ import annotations

import ast
from fractions import Fraction
from pathlib import Path

import pytest

from prettycalc.core.exam_catalog import (
    ALL_EXERCISES,
    EXERCISES_BY_NUMBER,
    UNIT1_EXERCISES,
    UNIT2_EXERCISES,
    UNIT4_EXERCISES,
    get_exercise,
    search_exercises,
)
from prettycalc.core.numerical_methods import (
    bisection,
    maclaurin_exp,
    propagate_error,
)

_CATALOG_DIR = (
    Path(__file__).resolve().parents[2]
    / "prettycalc"
    / "core"
    / "exam_catalog"
)

_FORBIDDEN_IMPORTS = {"numpy", "scipy", "PySide6", "matplotlib"}


def test_exactly_131_continuous_exercises():
    assert len(ALL_EXERCISES) == 131
    assert len(EXERCISES_BY_NUMBER) == 131
    numbers = [item.number for item in ALL_EXERCISES]
    assert numbers == list(range(1, 132))
    assert len(UNIT1_EXERCISES) == 60
    assert len(UNIT2_EXERCISES) == 40
    assert len(UNIT4_EXERCISES) == 31


def test_all_exercises_have_valid_metadata():
    for item in ALL_EXERCISES:
        if 1 <= item.number <= 60:
            assert item.unit == "Unidad I"
        elif 61 <= item.number <= 100:
            assert item.unit == "Unidad II"
        else:
            assert item.unit == "Unidad IV"

        if 50 <= item.number <= 60:
            assert item.kind == "Problema 10 min"
            assert item.guide is not None
            assert item.verification is not None
        else:
            assert item.kind == "Ejercicio 5 min"

        assert 0 <= item.module_index <= 9
        assert item.title.strip()
        assert item.section.strip()
        assert item.action.strip()
        assert isinstance(item.payload, dict) and len(item.payload) > 0


def test_catalog_has_no_numpy_scipy_or_qt_imports():
    for py_file in _CATALOG_DIR.glob("*.py"):
        tree = ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    top = alias.name.split(".")[0]
                    assert top not in _FORBIDDEN_IMPORTS, (py_file.name, top)
            elif isinstance(node, ast.ImportFrom) and node.module:
                top = node.module.split(".")[0]
                assert top not in _FORBIDDEN_IMPORTS, (py_file.name, top)


@pytest.mark.parametrize("number", list(range(50, 61)))
def test_problems_50_to_60_verify_exactly(number: int):
    ex = get_exercise(number)
    ver = ex.verification
    assert ver is not None

    vtype = ver["type"]
    if "A" in ver and "b" in ver and "x" in ver:
        A = ver["A"]
        b = ver["b"]
        x = ver["x"]
        for row, rhs in zip(A, b):
            lhs = sum(Fraction(a_ij) * Fraction(x_j) for a_ij, x_j in zip(row, x))
            assert lhs == Fraction(rhs), f"#{number}: {lhs} != {rhs}"

    if vtype in ("chemical", "chemical_with_charge"):
        reactants = ver["reactants"]
        products = ver["products"]
        coeffs = ver["coeffs"]
        assert all(c > 0 and isinstance(c, int) for c in coeffs)
        r_coeffs = coeffs[: len(reactants)]
        p_coeffs = coeffs[len(reactants) :]

        keys = set()
        for spec in reactants + products:
            keys.update(spec.keys())
        for key in keys:
            lhs = sum(c * spec.get(key, 0) for c, spec in zip(r_coeffs, reactants))
            rhs = sum(c * spec.get(key, 0) for c, spec in zip(p_coeffs, products))
            assert lhs == rhs, f"#{number} desbalance en '{key}': {lhs} != {rhs}"


def test_search_exercises_prioritizes_exact_number():
    results = search_exercises("51")
    assert results[0].number == 51
    assert get_exercise(117).module_index == 8


def test_unit4_maclaurin_error_propagation_and_bisection_pct():
    mac = maclaurin_exp(0.5, tol_pct=0.05, true_value=1.648721)
    assert mac.converged
    assert mac.terms_used == 6
    assert mac.history[-1].ea_pct is not None and mac.history[-1].ea_pct < 0.05

    prop = propagate_error(2.5, 0.01, expr_str="x**3")
    assert prop.dy_approx == pytest.approx(0.1875, abs=1e-12)
    assert prop.dy_real == pytest.approx(0.188251, abs=1e-12)
    assert prop.abs_diff == pytest.approx(0.000751, abs=1e-12)

    bis = bisection("x**3 - x - 2", 1.0, 2.0, 1.5, 6, stop_by_ea_pct=True)
    assert bis.converged
    assert len(bis.history) <= 6
    assert bis.history[-1].ea_pct is not None and bis.history[-1].ea_pct < 1.5
    assert bis.history[0].sign_fa_fxr in ("+", "−", "0")
