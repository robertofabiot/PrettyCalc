"""Catálogo de la Unidad I: Ecuaciones lineales en Álgebra Lineal (Numerales 1 al 60).

Aritmética 100 % exacta con Python estándar y fractions.Fraction.
Cero dependencias de NumPy, SciPy o PySide6.
"""

from __future__ import annotations

from fractions import Fraction
from typing import Tuple

from prettycalc.core.exam_catalog.schema import (
    ExamExercise,
    ProblemGuide,
    ProblemInciso,
    SubItem,
)

_UNIT = "Unidad I"
_EJ = "Ejercicio 5 min"
_PR = "Problema 10 min"


def _sys(
    number: int,
    section: str,
    title: str,
    augmented: list,
    guide: ProblemGuide | None = None,
    subitems: Tuple[SubItem, ...] = (),
    kind: str = _EJ,
    verification: dict | None = None,
) -> ExamExercise:
    return ExamExercise(
        number=number,
        unit=_UNIT,
        section=section,
        title=title,
        kind=kind,
        module_index=0,
        action="linear_system",
        payload={"augmented": augmented, "solver": "gauss"},
        subitems=subitems,
        guide=guide,
        verification=verification,
    )


UNIT1_EXERCISES: Tuple[ExamExercise, ...] = (
    # ------------------------------------------------------------------
    # Sistemas de ecuaciones y operaciones elementales por filas (1 al 11)
    # ------------------------------------------------------------------
    _sys(1, "Sistemas (1–11)", "Sistema 3×3 por Gauss-Jordan (verificación Ax=b)",
         [[1, 2, 1, -6], [4, -2, -1, -4], [2, -1, 3, 19]]),
    _sys(2, "Sistemas (1–11)", "Sistema 3×3 por operaciones elementales",
         [[1, 2, -3, 16], [3, 1, -1, 1], [2, -3, -4, 3]]),
    _sys(3, "Sistemas (1–11)", "Consistencia y solución de sistema 3×3",
         [[2, 3, 1, 1], [5, 3, 4, 2], [1, 1, -1, 1]]),
    _sys(4, "Sistemas (1–11)", "Consistencia y solución de sistema 3×3",
         [[3, 1, -1, 1], [1, -1, 2, 3], [2, 1, 1, 2]]),
    _sys(5, "Sistemas (1–11)", "Consistencia y solución de sistema 3×3",
         [[2, 1, 1, 2], [1, -1, 2, 4], [3, 1, -1, 1]]),
    _sys(6, "Sistemas (1–11)", "Consistencia y solución de sistema 3×3",
         [[2, -1, 1, 3], [1, 1, 1, 6], [1, 2, -1, 2]]),
    _sys(7, "Sistemas (1–11)", "Sistema 3×3 por eliminación por filas",
         [[1, 2, -1, 3], [2, 4, -2, 5], [1, -1, 1, 2]]),
    _sys(8, "Sistemas (1–11)", "Sistema 2×2 en matriz aumentada",
         [[1, 5, 7], [-2, -7, -5]]),
    _sys(9, "Sistemas (1–11)", "Sistema 2×2 en matriz aumentada",
         [[3, 6, -3], [5, 7, 10]]),
    _sys(10, "Sistemas (1–11)", "Intersección de rectas (x1+2x2=-13, 3x1-2x2=1)",
         [[1, 2, -13], [3, -2, 1]]),
    _sys(11, "Sistemas (1–11)", "Intersección de rectas (x1+2x2=4, x1-x2=1)",
         [[1, 2, 4], [1, -1, 1]],
         guide=ProblemGuide(
             classification="Sistema 2×2 compatible determinado (rectas secantes).",
             incisos=(ProblemInciso("Punto de intersección", "x₁ + 2x₂ = 4 y x₁ − x₂ = 1", "(x₁, x₂) = (2, 1)."),),
         )),

    # ------------------------------------------------------------------
    # Forma escalonada reducida, variables libres y paramétrica (12 al 27)
    # ------------------------------------------------------------------
    _sys(
        12,
        "RREF y paramétrica (12–27)",
        "Clasificación de matrices REF vs RREF (incisos a–e)",
        [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 1]],
        subitems=(
            SubItem("a", "a) 3×4", {"augmented": [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 1]], "solver": "gauss"},
                    "Forma escalonada reducida (RREF): pivotes = 1 con ceros arriba y abajo."),
            SubItem("b", "b) 3×4", {"augmented": [[1, 0, 1, 0], [0, 1, 1, 0], [0, 0, 0, 1]], "solver": "gauss"},
                    "Forma escalonada reducida (RREF): pivotes en columnas 1, 2 y 4 son 1 y única entrada ≠ 0 en su columna."),
            SubItem("c", "c) 4×4", {"augmented": [[1, 0, 0, 0], [0, 1, 1, 0], [0, 0, 0, 0], [0, 0, 0, 1]], "solver": "gauss"},
                    "Ni REF ni RREF: la fila nula (fila 3) está por encima de una fila no nula (fila 4)."),
            SubItem("d", "d) 4×5", {"augmented": [[1, 1, 0, 1, 1], [0, 2, 0, 2, 2], [0, 0, 0, 3, 3], [0, 0, 0, 0, 4]], "solver": "gauss"},
                    "Solo forma escalonada (REF): pivotes 2, 3, 4 ≠ 1 y hay entradas no nulas sobre pivotes."),
            SubItem("e", "e) 4×5", {"augmented": [[0, 1, 1, 1, 1], [0, 0, 1, 1, 1], [0, 0, 0, 0, 1], [0, 0, 0, 0, 0]], "solver": "gauss"},
                    "Solo forma escalonada (REF): pivotes = 1 y fila nula abajo, pero hay 1s encima de pivotes en cols 3 y 5."),
        ),
        guide=ProblemGuide(
            classification="Identificación de Forma Escalonada (REF) vs Escalonada Reducida (RREF).",
            incisos=(
                ProblemInciso("a", "Matriz a)", "Sí es RREF (y por tanto REF). Pivotes en cols 1, 2, 3 valen 1 con ceros encima y debajo."),
                ProblemInciso("b", "Matriz b)", "Sí es RREF. Pivotes en cols 1, 2, 4 valen 1 y el resto de su columna es 0."),
                ProblemInciso("c", "Matriz c)", "No es REF ni RREF: la fila 3 de ceros aparece encima de la fila 4 no nula."),
                ProblemInciso("d", "Matriz d)", "Solo REF (no RREF): pivotes en cols 2, 4, 5 son 2, 3, 4 ≠ 1 y hay entradas ≠ 0 encima."),
                ProblemInciso("e", "Matriz e)", "Solo REF (no RREF): hay entradas 1 encima de los pivotes de las columnas 3 y 5."),
            ),
        ),
    ),
    _sys(
        13,
        "RREF y paramétrica (12–27)",
        "Clasificación de matrices REF vs RREF (incisos a–c)",
        [[1, 0, 1, 1], [0, 1, 1, 1], [0, 0, 0, 0]],
        subitems=(
            SubItem("a", "a) 3×4", {"augmented": [[1, 0, 1, 1], [0, 1, 1, 1], [0, 0, 0, 0]], "solver": "gauss"},
                    "Forma escalonada reducida (RREF): pivotes = 1, fila nula al final y ceros sobre pivotes."),
            SubItem("b", "b) 3×4", {"augmented": [[1, 0, 0, 0], [0, 2, 0, 0], [0, 0, 1, 1]], "solver": "gauss"},
                    "Solo forma escalonada (REF): el pivote de la fila 2 es 2 ≠ 1."),
            SubItem("c", "c) 4×4", {"augmented": [[0, 0, 0, 0], [1, 2, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], "solver": "gauss"},
                    "Ni REF ni RREF: hay una fila nula en la fila 1 encima de filas no nulas."),
        ),
        guide=ProblemGuide(
            classification="Identificación de REF vs RREF (el PDF contiene incisos a, b y c).",
            incisos=(
                ProblemInciso("a", "Matriz a)", "Sí es RREF: pivotes en cols 1 y 2 valen 1, ceros en su columna y fila nula abajo."),
                ProblemInciso("b", "Matriz b)", "Solo REF (no RREF): el pivote de la fila 2 vale 2 (debería ser 1 para RREF)."),
                ProblemInciso("c", "Matriz c)", "No es REF ni RREF: la fila 1 nula precede a las filas no nulas 2, 3 y 4."),
            ),
        ),
    ),
    _sys(14, "RREF y paramétrica (12–27)", "RREF y posiciones pivote (matriz 3×4)",
         [[1, 2, 4, 8], [2, 4, 6, 8], [3, 6, 9, 12]],
         guide=ProblemGuide(
             classification="Matriz 3×4 reducida a RREF.",
             incisos=(ProblemInciso("Pivotes", "Columnas pivote", "Columnas 1 y 3 (posiciones (1,1) y (2,3)); columna 2 y 4 no tienen pivote."),),
         )),
    _sys(15, "RREF y paramétrica (12–27)", "RREF y posiciones pivote (matriz 3×4)",
         [[1, 2, 4, 5], [2, 4, 5, 4], [4, 5, 4, 2]],
         guide=ProblemGuide(
             classification="Matriz 3×4 reducida a RREF.",
             incisos=(ProblemInciso("Pivotes", "Columnas pivote", "Columnas 1, 2 y 3 (posiciones (1,1), (2,2) y (3,3))."),),
         )),
    _sys(16, "RREF y paramétrica (12–27)", "Solución general desde matriz aumentada 2×4",
         [[1, -3, -5, 0], [0, 1, 1, 3]]),
    _sys(17, "RREF y paramétrica (12–27)", "RREF y solución paramétrica (sistema 4×5)",
         [[0, 0, 0, 1, 1, 2], [1, 2, 3, 4, 5, 10], [0, 1, 1, 1, 1, 3], [0, 0, 1, 2, 3, 4]]),
    _sys(18, "RREF y paramétrica (12–27)", "RREF y solución paramétrica (sistema 4×5)",
         [[1, 1, 1, 1, 1, 5], [1, 1, 1, 1, 1, 5], [0, 0, 1, 2, 1, 3], [0, 0, 0, 1, 1, 2]]),
    _sys(19, "RREF y paramétrica (12–27)", "RREF y solución paramétrica (sistema 4×5)",
         [[1, 1, 1, 1, 1, 5], [0, 1, 2, 1, 0, 4], [0, 0, 1, 2, 1, 3], [0, 0, 0, 1, 1, 2]]),
    _sys(20, "RREF y paramétrica (12–27)", "RREF y solución paramétrica (sistema 4×4)",
         [[1, 1, 1, 1, 6], [2, 2, 2, 2, 12], [1, -1, 1, -1, 0], [3, 1, 2, 1, 10]]),
    _sys(21, "RREF y paramétrica (12–27)", "RREF y solución paramétrica (sistema 4×5)",
         [[1, 2, 1, 0, 1, 3], [2, 4, 0, 1, 2, 6], [1, 2, 1, 1, 1, 4], [3, 6, 2, 1, 4, 9]]),
    _sys(22, "RREF y paramétrica (12–27)", "RREF y solución paramétrica (sistema 4×5)",
         [[1, 0, 2, 1, 3, 4], [0, 1, 1, 2, 1, 3], [2, 0, 4, 2, 6, 8], [1, 1, 3, 3, 4, 7]]),
    _sys(23, "RREF y paramétrica (12–27)", "RREF y consistencia (sistema 3×5)",
         [[1, 2, 3, 0, 1, 4], [2, 4, 6, 0, 2, 8], [1, 2, 3, 0, 1, 5]]),
    _sys(24, "RREF y paramétrica (12–27)", "RREF triangular 5×5 (solución única)",
         [[1, 2, 0, 1, 1, 4], [0, 1, 1, 0, 0, 2], [0, 0, 1, 1, -1, 3], [0, 0, 0, 1, 2, 5], [0, 0, 0, 0, 1, 1]]),
    _sys(25, "RREF y paramétrica (12–27)", "RREF y consistencia (sistema 5×5)",
         [[1, 2, 1, 0, 3, 6], [2, 4, 2, 0, 6, 12], [1, 0, -1, 1, 0, 0], [0, 1, 1, 1, 0, 3], [2, 2, 1, 1, 3, 5]]),
    _sys(26, "RREF y paramétrica (12–27)", "RREF y solución paramétrica (sistema 3×4)",
         [[1, 2, 1, -1, 5], [2, 4, 3, 1, 14], [1, 2, 2, 2, 9]]),
    _sys(27, "RREF y paramétrica (12–27)", "Consistencia y solución general (3×4)",
         [[1, -2, -1, 3, 0], [-2, 4, 5, -5, 3], [3, -6, -6, 8, 2]]),

    # ------------------------------------------------------------------
    # Forma matricial, producto A·v y combinaciones lineales (28 al 43)
    # ------------------------------------------------------------------
    ExamExercise(28, _UNIT, "Forma matricial (28–33)", "Sistema en forma matricial Ax = b (3×3)", _EJ, 3,
                 "matrix_equation", {"A": [[3, 2, -1], [-1, 0, 4], [0, 2, 3]], "b": [5, 2, -1]},
                 guide=ProblemGuide(
                     variables=("x = [x₁, x₂, x₃]ᵀ",),
                     equations=("A = [[3,2,-1], [-1,0,4], [0,2,3]], b = [5, 2, -1]ᵀ",),
                 )),
    ExamExercise(29, _UNIT, "Forma matricial (28–33)", "Sistema en forma matricial Ax = b (3×3)", _EJ, 3,
                 "matrix_equation", {"A": [[1, -1, 0], [2, 1, 1], [0, 1, -1]], "b": [1, 2, 0]},
                 guide=ProblemGuide(
                     variables=("x = [x₁, x₂, x₃]ᵀ",),
                     equations=("A = [[1,-1,0], [2,1,1], [0,1,-1]], b = [1, 2, 0]ᵀ",),
                 )),
    ExamExercise(30, _UNIT, "Forma matricial (28–33)", "Sistema en forma matricial Ax = b (3×3)", _EJ, 3,
                 "matrix_equation", {"A": [[1, 1, 0], [2, -1, 1], [0, 1, 2]], "b": [3, 4, 3]},
                 guide=ProblemGuide(
                     variables=("x = [x₁, x₂, x₃]ᵀ",),
                     equations=("A = [[1,1,0], [2,-1,1], [0,1,2]], b = [3, 4, 3]ᵀ",),
                 )),
    ExamExercise(31, _UNIT, "Producto A·v (31–33)", "Producto A·v y combinación lineal de columnas", _EJ, 3,
                 "matrix_vector_eval", {"A": [[1, 2, 0], [-1, 3, 2], [2, 0, -1]], "v": [2, -1, 3]},
                 guide=ProblemGuide(
                     classification="Producto matriz-vector A·v (cargado en propiedades con c = 1).",
                     incisos=(
                         ProblemInciso("a", "Resultado numérico A·v", "A·v = [0, 1, 1]ᵀ."),
                         ProblemInciso("b", "¿Es combinación lineal de columnas de A?", "Sí: todo producto A·v es combinación lineal de las columnas de A."),
                         ProblemInciso("c", "Combinación lineal explícita", "2·[1, -1, 2]ᵀ + (-1)·[2, 3, 0]ᵀ + 3·[0, 2, -1]ᵀ = [0, 1, 1]ᵀ."),
                     ),
                 )),
    ExamExercise(32, _UNIT, "Producto A·v (31–33)", "Producto A·v con fracciones exactas", _EJ, 3,
                 "matrix_vector_eval",
                 {"A": [[Fraction(1, 2), 0, Fraction(1, 3)], [0, Fraction(1, 2), Fraction(1, 3)], [Fraction(1, 3), Fraction(1, 3), 0]],
                  "v": [1, 1, 1]},
                 guide=ProblemGuide(
                     classification="Producto matriz-vector A·v (cargado con c = 1).",
                     incisos=(
                         ProblemInciso("a", "Resultado numérico A·v", "A·v = [5/6, 5/6, 2/3]ᵀ."),
                         ProblemInciso("b", "¿Es combinación lineal de columnas de A?", "Sí, con pesos dados por los componentes de v."),
                         ProblemInciso("c", "Combinación lineal explícita", "1·[1/2, 0, 1/3]ᵀ + 1·[0, 1/2, 1/3]ᵀ + 1·[1/3, 1/3, 0]ᵀ = [5/6, 5/6, 2/3]ᵀ."),
                     ),
                 )),
    ExamExercise(33, _UNIT, "Producto A·v (31–33)", "Producto A·v y combinación lineal de columnas", _EJ, 3,
                 "matrix_vector_eval", {"A": [[2, 1, -1], [1, 1, 0], [0, 1, 1]], "v": [1, 2, 1]},
                 guide=ProblemGuide(
                     classification="Producto matriz-vector A·v (cargado con c = 1).",
                     incisos=(
                         ProblemInciso("a", "Resultado numérico A·v", "A·v = [3, 3, 3]ᵀ."),
                         ProblemInciso("b", "¿Es combinación lineal de columnas de A?", "Sí, por definición de producto matriz-vector."),
                         ProblemInciso("c", "Combinación lineal explícita", "1·[2, 1, 0]ᵀ + 2·[1, 1, 1]ᵀ + 1·[-1, 0, 1]ᵀ = [3, 3, 3]ᵀ."),
                     ),
                 )),
    ExamExercise(
        34, _UNIT, "Vectores (34)", "Operaciones u + v y u − 2v (incisos a y b)", _EJ, 2,
        "vectors_basic", {"op": "add", "u": [-1, 2], "v": [-3, -1]},
        subitems=(
            SubItem("a1", "a) u + v", {"op": "add", "u": [-1, 2], "v": [-3, -1]}, "u + v = [-4, 1]ᵀ"),
            SubItem("a2", "a) u − 2v", {"op": "sub", "u": [-1, 2], "v": [-6, -2]}, "Carga u y 2v = [-6, -2]ᵀ para calcular u − 2v = [5, 4]ᵀ."),
            SubItem("b1", "b) u + v", {"op": "add", "u": [3, 2], "v": [2, -1]}, "u + v = [5, 1]ᵀ"),
            SubItem("b2", "b) u − 2v", {"op": "sub", "u": [3, 2], "v": [4, -2]}, "Carga u y 2v = [4, -2]ᵀ para calcular u − 2v = [-1, 4]ᵀ."),
        ),
        guide=ProblemGuide(
            incisos=(
                ProblemInciso("a", "u=[-1,2]ᵀ, v=[-3,-1]ᵀ", "u + v = [-4, 1]ᵀ;   u − 2v = [5, 4]ᵀ."),
                ProblemInciso("b", "u=[3,2]ᵀ, v=[2,-1]ᵀ", "u + v = [5, 1]ᵀ;   u − 2v = [-1, 4]ᵀ."),
            ),
        ),
    ),
    _sys(35, "Ecuación vectorial (35–38)", "Sistema equivalente a ecuación vectorial",
         [[3, 5, 2], [-2, 0, -3], [8, -9, 8]],
         guide=ProblemGuide(
             equations=("3x₁ + 5x₂ = 2", "-2x₁ = -3", "8x₁ - 9x₂ = 8"),
             classification="Sistema sobredeterminado 3×2.",
             incisos=(ProblemInciso("Solución", "De ec. 2: x₁=3/2; en ec. 1: x₂=-1/2; ec. 3: 8(3/2)-9(-1/2)=16.5 ≠ 8", "Inconsistente (no tiene solución)."),),
         )),
    _sys(36, "Ecuación vectorial (35–38)", "Ecuación vectorial homogénea en ℝ²",
         [[3, 7, -2, 0], [-2, 3, 1, 0]],
         guide=ProblemGuide(
             equations=("3x₁ + 7x₂ − 2x₃ = 0", "−2x₁ + 3x₂ + x₃ = 0"),
             classification="Sistema homogéneo 2×3 (k=3 > n=2): tiene infinitas soluciones no triviales.",
         )),
    _sys(37, "Ecuación vectorial (35–38)", "Ecuación vectorial equivalente a sistema homogéneo 3×3",
         [[0, 1, 5, 0], [4, 6, -1, 0], [-1, 3, -8, 0]],
         guide=ProblemGuide(
             equations=("x₁·[0, 4, -1]ᵀ + x₂·[1, 6, 3]ᵀ + x₃·[5, -1, -8]ᵀ = [0, 0, 0]ᵀ",),
         )),
    _sys(38, "Ecuación vectorial (35–38)", "Ecuación vectorial equivalente a sistema 3×3",
         [[3, -2, 4, 3], [-2, -7, 5, 1], [5, 4, -3, 2]],
         guide=ProblemGuide(
             equations=("x₁·[3, -2, 5]ᵀ + x₂·[-2, -7, 4]ᵀ + x₃·[4, 5, -3]ᵀ = [3, 1, 2]ᵀ",),
         )),
    ExamExercise(39, _UNIT, "Combinación lineal (39–43)", "¿Es b combinación lineal de las columnas de A?", _EJ, 2,
                 "vectors_combination", {"vectors": [[1, 0, -2], [-4, 3, 8], [2, 5, -4]], "target": [3, -7, -3]}),
    ExamExercise(40, _UNIT, "Combinación lineal (39–43)", "¿Es b combinación lineal de las columnas de A?", _EJ, 2,
                 "vectors_combination", {"vectors": [[1, -2, 0], [0, 1, 2], [5, -6, 8]], "target": [2, -1, 6]}),
    ExamExercise(41, _UNIT, "Combinación lineal (39–43)", "¿Es b combinación lineal de a₁, a₂, a₃?", _EJ, 2,
                 "vectors_combination", {"vectors": [[1, -2, 0], [0, 1, 2], [5, -6, 8]], "target": [2, -1, 6]}),
    ExamExercise(42, _UNIT, "Combinación lineal (39–43)", "¿Es b combinación lineal de a₁, a₂, a₃?", _EJ, 2,
                 "vectors_combination", {"vectors": [[1, 0, 1], [-2, 3, -2], [-6, 7, 5]], "target": [11, -5, 9]}),
    ExamExercise(43, _UNIT, "Combinación lineal (39–43)", "Parámetro h para que y ∈ Gen{v₁, v₂, v₃}", _EJ, 2,
                 "vectors_combination", {"vectors": [[1, -1, -2], [5, -4, -7], [-3, 1, 0]], "target": [-4, 3, 5]},
                 guide=ProblemGuide(
                     variables=("c₁, c₂, c₃ (escalares de combinación)", "h (parámetro en y₃)"),
                     equations=(
                         "Matriz aumentada [v₁ v₂ v₃ | y] = [[1, 5, -3 | -4], [-1, -4, 1 | 3], [-2, -7, 0 | h]]",
                         "F₂ ← F₂ + F₁: [0, 1, -2 | -1];   F₃ ← F₃ + 2F₁: [0, 3, -6 | h − 8]",
                         "F₃ ← F₃ − 3F₂: [0, 0, 0 | h − 5]",
                     ),
                     classification="El sistema es consistente sí y solo si h − 5 = 0.",
                     incisos=(ProblemInciso("Valor de h", "Condición de consistencia", "h = 5 (cargado con h = 5 para verificar infinitas combinaciones en la calculadora)."),),
                 )),

    # ------------------------------------------------------------------
    # Independencia lineal (44 al 49)
    # ------------------------------------------------------------------
    ExamExercise(
        44, _UNIT, "Independencia lineal (44–49)", "Independencia de pares {u,v}, {u,w}, {u,z}", _EJ, 2,
        "vectors_independence", {"vectors": [[3, 2, -4], [-6, 1, 7]]},
        subitems=(
            SubItem("a", "a) {u, v}", {"vectors": [[3, 2, -4], [-6, 1, 7]]}, "u y v no son múltiplos escalares → L.I."),
            SubItem("b", "b) {u, w}", {"vectors": [[3, 2, -4], [0, -5, 2]]}, "u y w no son múltiplos escalares → L.I."),
            SubItem("c", "c) {u, z}", {"vectors": [[3, 2, -4], [3, 7, -5]]}, "u y z no son múltiplos escalares → L.I."),
        ),
        guide=ProblemGuide(
            classification="Dos vectores son L.I. sí y solo sí ninguno es múltiplo escalar del otro.",
            incisos=(
                ProblemInciso("a", "{u, v}", "Linealmente independiente (dos pivotes; no son proporcionales)."),
                ProblemInciso("b", "{u, w}", "Linealmente independiente (u tiene componente 3 en x₁ y w tiene 0)."),
                ProblemInciso("c", "{u, z}", "Linealmente independiente (x₁ coincide en 3 pero x₂ = 2 ≠ 7)."),
            ),
        ),
    ),
    ExamExercise(
        45, _UNIT, "Independencia lineal (44–49)", "Independencia de pares {v,w}, {v,z}, {w,z}", _EJ, 2,
        "vectors_independence", {"vectors": [[-6, 1, 7], [0, -5, 2]]},
        subitems=(
            SubItem("d", "d) {v, w}", {"vectors": [[-6, 1, 7], [0, -5, 2]]}, "v y w no son múltiplos → L.I."),
            SubItem("e", "e) {v, z}", {"vectors": [[-6, 1, 7], [3, 7, -5]]}, "v y z no son múltiplos → L.I."),
            SubItem("f", "f) {w, z}", {"vectors": [[0, -5, 2], [3, 7, -5]]}, "w y z no son múltiplos → L.I."),
        ),
        guide=ProblemGuide(
            classification="Dos vectores son L.I. sí y solo sí ninguno es múltiplo escalar del otro.",
            incisos=(
                ProblemInciso("d", "{v, w}", "Linealmente independiente (v₁ = -6 ≠ 0 = w₁)."),
                ProblemInciso("e", "{v, z}", "Linealmente independiente (v = -2·z requeriría z₂ = -1/2, pero z₂ = 7)."),
                ProblemInciso("f", "{w, z}", "Linealmente independiente (w₁ = 0 ≠ 3 = z₁)."),
            ),
        ),
    ),
    ExamExercise(46, _UNIT, "Independencia lineal (44–49)", "Polinomios en base {1, x, x²}", _EJ, 2,
                 "vectors_independence", {"vectors": [[0, 1, -2], [0, -4, 1], [0, -7, 8]]},
                 guide=ProblemGuide(
                     variables=("Vectores de coordenadas en la base ordenada B = {1, x, x²}:",),
                     equations=(
                         "p₁(x) = x − 2x²  →  [0, 1, -2]ᵀ",
                         "p₂(x) = x² − 4x  →  [0, -4, 1]ᵀ",
                         "p₃(x) = −7x + 8x² →  [0, -7, 8]ᵀ",
                     ),
                     classification="Linealmente dependiente (3 vectores no nulos en el subespacio Gen{x, x²} de dimensión 2).",
                     incisos=(ProblemInciso("Relación", "Combinación no trivial", "25·p₁(x) − 6·p₂(x) + 7·p₃(x) = 0."),),
                 )),
    ExamExercise(47, _UNIT, "Independencia lineal (44–49)", "Independencia de 2 vectores en ℝ³", _EJ, 2,
                 "vectors_independence", {"vectors": [[1, 2, 0], [0, 3, 1]]}),
    ExamExercise(48, _UNIT, "Independencia lineal (44–49)", "Independencia de 3 vectores en ℝ³", _EJ, 2,
                 "vectors_independence", {"vectors": [[1, -1, 0], [1, 1, 2], [1, 0, 1]]}),
    _sys(49, "Independencia lineal (44–49)", "Intersección de dos planos en ℝ³",
         [[1, 4, -5, 0], [2, -1, 8, 9]],
         guide=ProblemGuide(
             equations=("x₁ + 4x₂ − 5x₃ = 0", "2x₁ − x₂ + 8x₃ = 9"),
             classification="Sistema compatible indeterminado: los dos planos se intersecan en una recta en ℝ³.",
             incisos=(ProblemInciso("Recta intersección", "Solución paramétrica (x₃ = t ∈ ℝ)", "x = [4, -1, 0]ᵀ + t·[-3, 2, 1]ᵀ."),),
         )),

    # ------------------------------------------------------------------
    # Problemas de aplicación (50 al 60, 10 min)
    # ------------------------------------------------------------------
    _sys(
        50, "Aplicaciones (50–60)", "Minería: producción de cobre y plata",
        [[30, 40, 240], [600, 380, 2824]],
        kind=_PR,
        guide=ProblemGuide(
            variables=("x₁ = días de operación de la mina 1", "x₂ = días de operación de la mina 2",
                       "v₁ = [30, 600]ᵀ,  v₂ = [40, 380]ᵀ (ton cobre, kg plata por día)"),
            equations=("Cobre: 30x₁ + 40x₂ = 240", "Plata: 600x₁ + 380x₂ = 2824"),
            classification="Sistema no homogéneo 2×2 compatible determinado. Columnas v₁ y v₂ son linealmente independientes.",
            incisos=(
                ProblemInciso("a", "Interpretación física de 5v₁", "5v₁ = [150, 3000]ᵀ: producción de la mina 1 tras operar 5 días (150 ton de cobre y 3 000 kg de plata)."),
                ProblemInciso("b", "Ecuación vectorial", "x₁·[30, 600]ᵀ + x₂·[40, 380]ᵀ = [240, 2824]ᵀ."),
                ProblemInciso("c", "Solución del sistema", "x₁ = 544/315 ≈ 1.726984 días (mina 1),  x₂ = 494/105 ≈ 4.704762 días (mina 2)."),
            ),
        ),
        verification={"type": "linear", "A": [[30, 40], [600, 380]], "b": [240, 2824],
                      "x": [Fraction(544, 315), Fraction(494, 105)]},
    ),
    ExamExercise(
        51, _UNIT, "Aplicaciones (50–60)", "Química: Al₂O₃ + C → Al + CO₂", _PR, 0,
        "applied_chemical", {"reactants": "Al2O3 + C", "products": "Al + CO2"},
        guide=ProblemGuide(
            variables=("x₁: Al₂O₃,  x₂: C,  x₃: Al,  x₄: CO₂",
                       "Vectores atómicos (Al, O, C): [2,3,0]ᵀ, [0,0,1]ᵀ, [1,0,0]ᵀ, [0,2,1]ᵀ"),
            equations=("Al: 2x₁ = x₃", "O: 3x₁ = 2x₄", "C: x₂ = x₄"),
            classification="Sistema homogéneo 3×4 con 1 variable libre; columnas linealmente dependientes.",
            incisos=(
                ProblemInciso("Balance", "Coeficientes enteros mínimos",
                              "x₁=2, x₂=3, x₃=4, x₄=3  →  2 Al₂O₃ + 3 C → 4 Al + 3 CO₂."),
            ),
        ),
        verification={"type": "chemical", "reactants": [{"Al": 2, "O": 3}, {"C": 1}],
                      "products": [{"Al": 1}, {"C": 1, "O": 2}], "coeffs": [2, 3, 4, 3]},
    ),
    ExamExercise(
        52, _UNIT, "Aplicaciones (50–60)", "Química: Alka-Seltzer (NaHCO₃ + ácido cítrico)", _PR, 0,
        "applied_chemical", {"reactants": "NaHCO3 + H3C6H5O7", "products": "Na3C6H5O7 + H2O + CO2"},
        guide=ProblemGuide(
            variables=("x₁: NaHCO₃,  x₂: H₃C₆H₅O₇,  x₃: Na₃C₆H₅O₇,  x₄: H₂O,  x₅: CO₂",),
            equations=("Na: x₁ = 3x₃", "H: x₁ + 8x₂ = 5x₃ + 2x₄", "C: x₁ + 6x₂ = 6x₃ + x₅", "O: 3x₁ + 7x₂ = 7x₃ + x₄ + 2x₅"),
            classification="Sistema homogéneo 4×5 con 1 variable libre; columnas linealmente dependientes.",
            incisos=(
                ProblemInciso("Balance", "Coeficientes enteros mínimos",
                              "x = (3, 1, 1, 3, 3)  →  3 NaHCO₃ + H₃C₆H₅O₇ → Na₃C₆H₅O₇ + 3 H₂O + 3 CO₂."),
            ),
        ),
        verification={"type": "chemical",
                      "reactants": [{"Na": 1, "H": 1, "C": 1, "O": 3}, {"H": 8, "C": 6, "O": 7}],
                      "products": [{"Na": 3, "C": 6, "H": 5, "O": 7}, {"H": 2, "O": 1}, {"C": 1, "O": 2}],
                      "coeffs": [3, 1, 1, 3, 3]},
    ),
    _sys(
        53, "Aplicaciones (50–60)", "Química iónica: CaCO₃ + H₃O⁺ → H₂O + Ca²⁺ + CO₂",
        [[3, 0, -2, 0, 0, 0], [1, 3, -1, 0, -2, 0], [0, 1, 0, -1, 0, 0], [0, 1, 0, 0, -1, 0], [1, 0, 0, -2, 0, 0]],
        kind=_PR,
        guide=ProblemGuide(
            variables=("x₁: H₃O⁺,  x₂: CaCO₃,  x₃: H₂O,  x₄: Ca²⁺,  x₅: CO₂",
                       "Orden de componentes: [H, O, Ca, C, Carga]ᵀ"),
            equations=(
                "x₁[3,1,0,0,1]ᵀ + x₂[0,3,1,1,0]ᵀ = x₃[2,1,0,0,0]ᵀ + x₄[0,0,1,0,2]ᵀ + x₅[0,2,0,1,0]ᵀ",
                "H: 3x₁ − 2x₃ = 0;  O: x₁ + 3x₂ − x₃ − 2x₅ = 0;  Ca: x₂ − x₄ = 0;  C: x₂ − x₅ = 0;  Carga: x₁ − 2x₄ = 0",
            ),
            classification="Sistema homogéneo 5×5 (rango 4, 1 variable libre); columnas linealmente dependientes.",
            incisos=(
                ProblemInciso("a", "Variables", "x₁ (H₃O⁺), x₂ (CaCO₃), x₃ (H₂O), x₄ (Ca²⁺), x₅ (CO₂)."),
                ProblemInciso("b", "Vectores de átomos y carga", "v₁=[3,1,0,0,1]ᵀ, v₂=[0,3,1,1,0]ᵀ, w₁=[2,1,0,0,0]ᵀ, w₂=[0,0,1,0,2]ᵀ, w₃=[0,2,0,1,0]ᵀ."),
                ProblemInciso("c", "Sistema homogéneo", "5 ecuaciones lineales homogéneas (incluye balance de carga eléctrica en la fila 5)."),
                ProblemInciso("d", "Coeficientes mínimos y verificación",
                              "x = (2, 1, 3, 1, 1)  →  2 H₃O⁺ + CaCO₃ → 3 H₂O + Ca²⁺ + CO₂. Átomos (H:6=6, O:5=5, Ca:1=1, C:1=1) y carga (+2 = +2)."),
            ),
        ),
        verification={"type": "chemical_with_charge",
                      "A": [[3, 0, -2, 0, 0], [1, 3, -1, 0, -2], [0, 1, 0, -1, 0], [0, 1, 0, 0, -1], [1, 0, 0, -2, 0]],
                      "b": [0, 0, 0, 0, 0], "x": [2, 1, 3, 1, 1],
                      "reactants": [{"H": 3, "O": 1, "charge": 1}, {"Ca": 1, "C": 1, "O": 3, "charge": 0}],
                      "products": [{"H": 2, "O": 1, "charge": 0}, {"Ca": 1, "charge": 2}, {"C": 1, "O": 2, "charge": 0}],
                      "coeffs": [2, 1, 3, 1, 1]},
    ),
    ExamExercise(
        54, _UNIT, "Aplicaciones (50–60)", "Química: B₂S₃ + H₂O → H₃BO₃ + H₂S", _PR, 0,
        "applied_chemical", {"reactants": "B2S3 + H2O", "products": "H3BO3 + H2S"},
        guide=ProblemGuide(
            variables=("x₁: B₂S₃,  x₂: H₂O,  x₃: H₃BO₃,  x₄: H₂S",),
            equations=("B: 2x₁ = x₃", "S: 3x₁ = x₄", "H: 2x₂ = 3x₃ + 2x₄", "O: x₂ = 3x₃"),
            classification="Sistema homogéneo 4×4 (rango 3, 1 variable libre); columnas linealmente dependientes.",
            incisos=(
                ProblemInciso("Balance", "Coeficientes enteros mínimos",
                              "x = (1, 6, 2, 3)  →  B₂S₃ + 6 H₂O → 2 H₃BO₃ + 3 H₂S."),
            ),
        ),
        verification={"type": "chemical", "reactants": [{"B": 2, "S": 3}, {"H": 2, "O": 1}],
                      "products": [{"H": 3, "B": 1, "O": 3}, {"H": 2, "S": 1}], "coeffs": [1, 6, 2, 3]},
    ),
    ExamExercise(
        55, _UNIT, "Aplicaciones (50–60)", "Química: Fotosíntesis (CO₂ + H₂O → C₆H₁₂O₆ + O₂)", _PR, 0,
        "applied_chemical", {"reactants": "CO2 + H2O", "products": "C6H12O6 + O2"},
        guide=ProblemGuide(
            variables=("x₁: CO₂,  x₂: H₂O,  x₃: C₆H₁₂O₆,  x₄: O₂",),
            equations=("C: x₁ = 6x₃", "H: 2x₂ = 12x₃", "O: 2x₁ + x₂ = 6x₃ + 2x₄"),
            classification="Sistema homogéneo 3×4 con 1 variable libre; columnas linealmente dependientes.",
            incisos=(
                ProblemInciso("Balance", "Coeficientes enteros mínimos",
                              "x = (6, 6, 1, 6)  →  6 CO₂ + 6 H₂O → C₆H₁₂O₆ + 6 O₂."),
            ),
        ),
        verification={"type": "chemical", "reactants": [{"C": 1, "O": 2}, {"H": 2, "O": 1}],
                      "products": [{"C": 6, "H": 12, "O": 6}, {"O": 2}], "coeffs": [6, 6, 1, 6]},
    ),
    ExamExercise(
        56, _UNIT, "Aplicaciones (50–60)", "Red de flujo (nodos A, B, C, D, E)", _PR, 0,
        "applied_traffic",
        {"network": [[1, -1, 0, 0, 0, 0, -50], [0, 1, -1, 1, -1, 0, 0], [0, 0, 0, 0, 1, -1, 60],
                     [0, 0, 0, 1, 0, -1, 50], [-1, 0, 1, 0, 0, 0, 40]]},
        guide=ProblemGuide(
            variables=("x₁ (A→E), x₂ (B→A), x₃ (E→B), x₄ (B→D), x₅ (C→B), x₆ (D→C)",),
            equations=(
                "Nodo A: 30 + x₂ = 80 + x₁  ⇒  x₁ − x₂ = −50",
                "Nodo B: x₃ + x₅ = x₂ + x₄  ⇒  x₂ − x₃ + x₄ − x₅ = 0",
                "Nodo C: 100 + x₆ = 40 + x₅  ⇒  x₅ − x₆ = 60",
                "Nodo D: 40 + x₄ = 90 + x₆  ⇒  x₄ − x₆ = 50",
                "Nodo E: 60 + x₁ = 20 + x₃  ⇒  −x₁ + x₃ = 40",
            ),
            classification="Sistema no homogéneo 5×6 compatible indeterminado (2 variables libres). Columnas dependientes (k=6 > m=5). Nota: entrada total = 30+60+100+40 = 230 = salida 80+20+40+90.",
            incisos=(
                ProblemInciso("a", "Patrón de flujo general",
                              "RREF (libres x₃, x₆): x₁ = x₃ − 40, x₂ = x₃ + 10, x₄ = 50 + x₆, x₅ = 60 + x₆. En función de x₁ ≥ 0, x₆ ≥ 0: x₂ = 50 + x₁, x₃ = 40 + x₁."),
                ProblemInciso("b", "Flujos mínimos (xᵢ ≥ 0 en todos)",
                              "Con x₁ ≥ 0 (o x₃ ≥ 40) y x₆ ≥ 0:  x₂ ≥ 50,  x₃ ≥ 40,  x₄ ≥ 50,  x₅ ≥ 60."),
            ),
        ),
        verification={"type": "linear",
                      "A": [[1, -1, 0, 0, 0, 0], [0, 1, -1, 1, -1, 0], [0, 0, 0, 0, 1, -1],
                            [0, 0, 0, 1, 0, -1], [-1, 0, 1, 0, 0, 0]],
                      "b": [-50, 0, 60, 50, 40], "x": [0, 50, 40, 50, 60, 0]},
    ),
    ExamExercise(
        57, _UNIT, "Aplicaciones (50–60)", "Dieta / Mezcla de cereales (Cheerios y Quaker)", _PR, 0,
        "applied_diet",
        {"table": [[110, 130, 295], [4, 3, 9], [20, 18, 48], [2, 5, 8]]},
        guide=ProblemGuide(
            variables=("x₁ = porciones de General Mills Cheerios", "x₂ = porciones de Quaker 100% Natural Cereal"),
            equations=("Calorías: 110x₁ + 130x₂ = 295", "Proteínas: 4x₁ + 3x₂ = 9",
                       "Carbohidratos: 20x₁ + 18x₂ = 48", "Grasa: 2x₁ + 5x₂ = 8"),
            classification="Sistema no homogéneo 4×2 compatible determinado. Columnas linealmente independientes.",
            incisos=(
                ProblemInciso("a", "Ecuación vectorial", "x₁·[110, 4, 20, 2]ᵀ + x₂·[130, 3, 18, 5]ᵀ = [295, 9, 48, 8]ᵀ."),
                ProblemInciso("b", "Ecuación matricial y factibilidad", "Sí es posible preparar la mezcla: x₁ = 3/2 = 1.5 porciones de Cheerios y x₂ = 1 porción de Quaker."),
            ),
        ),
        verification={"type": "linear", "A": [[110, 130], [4, 3], [20, 18], [2, 5]],
                      "b": [295, 9, 48, 8], "x": [Fraction(3, 2), Fraction(1, 1)]},
    ),
    ExamExercise(
        58, _UNIT, "Aplicaciones (50–60)", "Modelo cerrado de Leontief (3 sectores)", _PR, 0,
        "applied_leontief",
        {"consumption": [
            [Fraction(1, 10), Fraction(1, 10), Fraction(2, 10)],
            [Fraction(8, 10), Fraction(1, 10), Fraction(4, 10)],
            [Fraction(1, 10), Fraction(8, 10), Fraction(4, 10)],
        ]},
        guide=ProblemGuide(
            variables=("p₁ = precio de Combustibles y energía", "p₂ = precio de Manufactura", "p₃ = precio de Servicios"),
            equations=(
                "Matriz C (columnas suman 1): col1=[0.1, 0.8, 0.1]ᵀ, col2=[0.1, 0.1, 0.8]ᵀ, col3=[0.2, 0.4, 0.4]ᵀ",
                "(I − C)p = 0:  0.9p₁ − 0.1p₂ − 0.2p₃ = 0;  −0.8p₁ + 0.9p₂ − 0.4p₃ = 0;  −0.1p₁ − 0.8p₂ + 0.6p₃ = 0",
            ),
            classification="Sistema homogéneo 3×3 con 1 variable libre; columnas linealmente dependientes.",
            incisos=(
                ProblemInciso("a", "Tabla de intercambio", "Cada columna representa el reparto de producción del sector: C = [[0.1,0.1,0.2],[0.8,0.1,0.4],[0.1,0.8,0.4]]."),
                ProblemInciso("b", "Sistema y matriz aumentada", "[(I−C) | 0] con filas 9/10,-1/10,-1/5 | 0; -4/5,9/10,-2/5 | 0; -1/10,-4/5,3/5 | 0."),
                ProblemInciso("c", "Precios con p₃ = 100",
                              "p = p₃·[22/73, 52/73, 1]ᵀ. Si p₃ = 100:  p₁ = 2200/73 ≈ 30.136986,  p₂ = 5200/73 ≈ 71.232877,  p₃ = 100."),
            ),
        ),
        verification={"type": "linear",
                      "A": [[Fraction(9, 10), Fraction(-1, 10), Fraction(-2, 10)],
                            [Fraction(-8, 10), Fraction(9, 10), Fraction(-4, 10)],
                            [Fraction(-1, 10), Fraction(-8, 10), Fraction(6, 10)]],
                      "b": [0, 0, 0], "x": [Fraction(2200, 73), Fraction(5200, 73), Fraction(100, 1)]},
    ),
    _sys(
        59, "Aplicaciones (50–60)", "Fábrica: sillas, mesas y escritorios",
        [[2, 3, 5, 180], [10, 8, 16, 600], [3, 4, 6, 240]],
        kind=_PR,
        guide=ProblemGuide(
            variables=("x₁ = número de sillas", "x₂ = número de mesas", "x₃ = número de escritorios"),
            equations=("Madera (m²): 2x₁ + 3x₂ + 5x₃ = 180",
                       "Tornillos: 10x₁ + 8x₂ + 16x₃ = 600",
                       "Horas trabajo: 3x₁ + 4x₂ + 6x₃ = 240"),
            classification="Sistema no homogéneo 3×3 compatible determinado. Columnas linealmente independientes.",
            incisos=(
                ProblemInciso("Producción óptima", "Solución exacta", "x₁ = 20 sillas,  x₂ = 30 mesas,  x₃ = 10 escritorios."),
            ),
        ),
        verification={"type": "linear", "A": [[2, 3, 5], [10, 8, 16], [3, 4, 6]],
                      "b": [180, 600, 240], "x": [20, 30, 10]},
    ),
    _sys(
        60, "Aplicaciones (50–60)", "Inversiones en tres fondos ($12 000)",
        [[1, 1, 1, 12000], [Fraction(4, 100), Fraction(6, 100), Fraction(8, 100), 780], [2, 0, -1, 0]],
        kind=_PR,
        guide=ProblemGuide(
            variables=("x₁ = monto al 4 % anual", "x₂ = monto al 6 % anual", "x₃ = monto al 8 % anual"),
            equations=("Capital total: x₁ + x₂ + x₃ = 12000",
                       "Interés anual: 0.04x₁ + 0.06x₂ + 0.08x₃ = 780",
                       "Condición 8% = doble 4%: 2x₁ − x₃ = 0"),
            classification="Sistema no homogéneo 3×3 compatible determinado. Columnas linealmente independientes.",
            incisos=(
                ProblemInciso("Inversión por fondo", "Solución exacta", "x₁ = $3 000 (4 %),  x₂ = $3 000 (6 %),  x₃ = $6 000 (8 %)."),
            ),
        ),
        verification={"type": "linear",
                      "A": [[1, 1, 1], [Fraction(4, 100), Fraction(6, 100), Fraction(8, 100)], [2, 0, -1]],
                      "b": [12000, 780, 0], "x": [3000, 3000, 6000]},
    ),
)
