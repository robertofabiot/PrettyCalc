"""Esquema de datos del catálogo de la Guía del Examen Final (131 numerales).

Módulo puro en Python estándar (sin NumPy, SciPy ni PySide6).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, Optional, Tuple


@dataclass(frozen=True)
class SubItem:
    """Sub-inciso seleccionable mediante chips en el panel discreto."""

    key: str
    label: str
    payload: Dict[str, Any]
    note: str = ""
    action: Optional[str] = None


@dataclass(frozen=True)
class ProblemInciso:
    """Inciso individual con enunciado corto y respuesta exacta calculada."""

    label: str
    prompt: str
    answer: str


@dataclass(frozen=True)
class ProblemGuide:
    """Guía estructurada mostrada en el panel discreto de resultados."""

    variables: Tuple[str, ...] = ()
    equations: Tuple[str, ...] = ()
    classification: str = ""
    incisos: Tuple[ProblemInciso, ...] = ()
    notes: str = ""


@dataclass(frozen=True)
class ExamExercise:
    """Entrada completa de un numeral (1..131) de la guía oficial."""

    number: int
    unit: str
    section: str
    title: str
    kind: str  # "Ejercicio 5 min" | "Problema 10 min"
    module_index: int  # 0..9 en MainWindow.module_stack
    action: str
    payload: Dict[str, Any]
    subitems: Tuple[SubItem, ...] = ()
    guide: Optional[ProblemGuide] = None
    verification: Optional[Dict[str, Any]] = field(default=None)
