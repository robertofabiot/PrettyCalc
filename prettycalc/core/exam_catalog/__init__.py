"""Catálogo oficial de los 131 numerales de la Guía de Ejercicios del Examen Final.

Módulo puro en Python estándar (sin NumPy, SciPy ni PySide6).
"""

from __future__ import annotations

from typing import Dict, List, Tuple

from prettycalc.core.exam_catalog.schema import (
    ExamExercise,
    ProblemGuide,
    ProblemInciso,
    SubItem,
)
from prettycalc.core.exam_catalog.unit1 import UNIT1_EXERCISES
from prettycalc.core.exam_catalog.unit2 import UNIT2_EXERCISES
from prettycalc.core.exam_catalog.unit4 import UNIT4_EXERCISES

ALL_EXERCISES: Tuple[ExamExercise, ...] = (
    UNIT1_EXERCISES + UNIT2_EXERCISES + UNIT4_EXERCISES
)

EXERCISES_BY_NUMBER: Dict[int, ExamExercise] = {
    item.number: item for item in ALL_EXERCISES
}


def get_exercise(number: int) -> ExamExercise:
    """Devuelve el numeral ``number`` (1..131) o lanza KeyError si no existe."""
    return EXERCISES_BY_NUMBER[number]


def search_exercises(query: str) -> List[ExamExercise]:
    """Filtra numerales por número exacto/parcial, unidad, sección, título o tipo."""
    q = query.strip().lower()
    if not q:
        return list(ALL_EXERCISES)

    exact: List[ExamExercise] = []
    prefix_num: List[ExamExercise] = []
    text_match: List[ExamExercise] = []

    is_digits = q.isdigit()
    target_num = int(q) if is_digits else None

    for item in ALL_EXERCISES:
        if target_num is not None and item.number == target_num:
            exact.append(item)
            continue
        if is_digits and str(item.number).startswith(q):
            prefix_num.append(item)
            continue
        haystack = f"{item.number} {item.unit} {item.section} {item.title} {item.kind}".lower()
        if q in haystack:
            text_match.append(item)

    return exact + prefix_num + text_match


__all__ = [
    "ALL_EXERCISES",
    "EXERCISES_BY_NUMBER",
    "ExamExercise",
    "ProblemGuide",
    "ProblemInciso",
    "SubItem",
    "UNIT1_EXERCISES",
    "UNIT2_EXERCISES",
    "UNIT4_EXERCISES",
    "get_exercise",
    "search_exercises",
]
