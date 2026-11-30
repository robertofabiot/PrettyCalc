"""Catálogo de la Unidad II: Álgebra de matrices y determinantes (Numerales 61 al 100).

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

_UNIT = "Unidad II"
_EJ = "Ejercicio 5 min"


UNIT2_EXERCISES: Tuple[ExamExercise, ...] = (
    # ------------------------------------------------------------------
    # Operaciones con matrices y propiedades (61 al 68)
    # ------------------------------------------------------------------
    ExamExercise(61, _UNIT, "Propiedades A(u+v) (61–63)", "Propiedad distributiva A(u+v) = Au + Av", _EJ, 3,
                 "matrix_vector_distributive",
                 {"A": [[3, -2], [4, 1]], "u": [2, -1], "v": [1, 3]}),
    ExamExercise(62, _UNIT, "Propiedades A(u+v) (61–63)", "Propiedad distributiva con fracciones exactas", _EJ, 3,
                 "matrix_vector_distributive",
                 {"A": [[Fraction(1, 2), Fraction(1, 3)], [Fraction(-1, 3), Fraction(1, 2)]],
                  "u": [1, 0], "v": [0, 1]}),
    ExamExercise(63, _UNIT, "Propiedades A(u+v) (61–63)", "Propiedad distributiva A(u+v) = Au + Av", _EJ, 3,
                 "matrix_vector_distributive",
                 {"A": [[2, -1], [1, 3]], "u": [1, 2], "v": [3, -1]}),

    ExamExercise(
        64, _UNIT, "Operaciones (64–68)", "Operación combinada (A − (5/3)B) · C", _EJ, 1,
        "matrix_ops",
        {"op": "mul", "A": [[-17, 9], [15, -3], [5, -9]], "B": [[-3, -1, -5], [-2, 0, 1]]},
        subitems=(
            SubItem("p1", "1) (5/3)·B", {"k": Fraction(5, 3), "A": [[12, -6], [-9, 0], [0, 6]]},
                    "(5/3)·B = [[20, -10], [-15, 0], [0, 10]].", action="matrix_scalar"),
            SubItem("p2", "2) A − (5/3)B", {"op": "sub", "A": [[3, -1], [0, -3], [5, 1]], "B": [[20, -10], [-15, 0], [0, 10]]},
                    "A − (5/3)B = [[-17, 9], [15, -3], [5, -9]].", action="matrix_ops"),
            SubItem("p3", "3) Producto × C", {"op": "mul", "A": [[-17, 9], [15, -3], [5, -9]], "B": [[-3, -1, -5], [-2, 0, 1]]},
                    "Resultado final 3×3 = [[33, 17, 94], [-39, -15, -78], [3, -5, -34]].", action="matrix_ops"),
        ),
        guide=ProblemGuide(
            equations=("(A − 5/3·B) · C con A (3×2), B (3×2), C (2×3)",),
            incisos=(
                ProblemInciso("Paso 1", "(5/3)·B", "[[20, -10], [-15, 0], [0, 10]]"),
                ProblemInciso("Paso 2", "A − (5/3)·B", "[[-17, 9], [15, -3], [5, -9]]"),
                ProblemInciso("Resultado", "(A − 5/3·B) · C", "[[33, 17, 94], [-39, -15, -78], [3, -5, -34]]."),
            ),
        ),
    ),
    ExamExercise(
        65, _UNIT, "Operaciones (64–68)", "Operación combinada A · (B − (1/2)C)", _EJ, 1,
        "matrix_ops",
        {"op": "mul", "A": [[-1, 8, -3], [0, 10, -4]], "B": [[6, -8], [-1, -1], [2, 6]]},
        subitems=(
            SubItem("p1", "1) (1/2)·C", {"k": Fraction(1, 2), "A": [[-2, 4], [0, 2], [-4, -6]]},
                    "(1/2)·C = [[-1, 2], [0, 1], [-2, -3]].", action="matrix_scalar"),
            SubItem("p2", "2) B − (1/2)C", {"op": "sub", "A": [[5, -6], [-1, 0], [0, 3]], "B": [[-1, 2], [0, 1], [-2, -3]]},
                    "B − (1/2)C = [[6, -8], [-1, -1], [2, 6]].", action="matrix_ops"),
            SubItem("p3", "3) A × paréntesis", {"op": "mul", "A": [[-1, 8, -3], [0, 10, -4]], "B": [[6, -8], [-1, -1], [2, 6]]},
                    "Resultado final 2×2 = [[-20, -18], [-18, -34]].", action="matrix_ops"),
        ),
        guide=ProblemGuide(
            equations=("A · (B − 1/2·C) con A (2×3), B (3×2), C (3×2)",),
            incisos=(
                ProblemInciso("Paso 1", "(1/2)·C", "[[-1, 2], [0, 1], [-2, -3]]"),
                ProblemInciso("Paso 2", "B − (1/2)·C", "[[6, -8], [-1, -1], [2, 6]]"),
                ProblemInciso("Resultado", "A · (B − 1/2·C)", "[[-20, -18], [-18, -34]]."),
            ),
        ),
    ),
    ExamExercise(66, _UNIT, "Operaciones (64–68)", "Identidad (r(A+B))ᵀ = r(Aᵀ+Bᵀ), r = −2", _EJ, 1,
                 "matrix_transpose",
                 {"A": [[2, -1], [0, 3], [-4, 5]], "B": [[-1, 4], [2, -2], [1, 0]], "scalar": -2},
                 guide=ProblemGuide(
                     classification="La tarjeta de identidades de transpuesta verifica ambas relaciones automáticamente.",
                     incisos=(ProblemInciso("Identidad", "(r(A+B))ᵀ = r(Aᵀ+Bᵀ)", "Ambos lados dan [[-2, -4, 6], [-6, -2, -10]]."),),
                 )),
    ExamExercise(67, _UNIT, "Operaciones (64–68)", "Identidad (r(A+B))ᵀ = r(Aᵀ+Bᵀ), r = 3", _EJ, 1,
                 "matrix_transpose",
                 {"A": [[1, -2], [3, 4], [-1, 2]], "B": [[2, 1], [-3, 0], [5, -4]], "scalar": 3},
                 guide=ProblemGuide(
                     classification="La tarjeta de identidades de transpuesta verifica ambas relaciones automáticamente.",
                     incisos=(ProblemInciso("Identidad", "(r(A+B))ᵀ = r(Aᵀ+Bᵀ)", "Ambos lados dan [[9, 0, 12], [-3, 12, -6]]."),),
                 )),
    ExamExercise(
        68, _UNIT, "Operaciones (64–68)", "a) Aᵀ − AB  y  b) AB − Bᵀ", _EJ, 1,
        "matrix_ops",
        {"op": "sub", "A": [[-1, 1, 0], [0, 3, 2], [2, -2, -3]], "B": [[8, 2, 3], [-2, -8, -6], [-5, -7, -2]]},
        subitems=(
            SubItem("a", "a) Aᵀ − AB",
                    {"op": "sub", "A": [[-1, 1, 0], [0, 3, 2], [2, -2, -3]], "B": [[8, 2, 3], [-2, -8, -6], [-5, -7, -2]]},
                    "Aᵀ − AB = [[-9, -1, -3], [2, 11, 8], [7, 5, -1]]."),
            SubItem("b", "b) AB − Bᵀ",
                    {"op": "sub", "A": [[8, 2, 3], [-2, -8, -6], [-5, -7, -2]], "B": [[-2, 2, 3], [0, -2, 1], [-3, -1, 0]]},
                    "AB − Bᵀ = [[10, 0, 0], [-2, -6, -7], [-2, -6, -2]]."),
            SubItem("ab", "AB (producto)",
                    {"op": "mul", "A": [[-1, 0, 2], [1, 3, -2], [0, 2, -3]], "B": [[-2, 0, -3], [2, -2, -1], [3, 1, 0]]},
                    "A·B = [[8, 2, 3], [-2, -8, -6], [-5, -7, -2]]."),
        ),
        guide=ProblemGuide(
            equations=("A = [[-1,0,2],[1,3,-2],[0,2,-3]],  B = [[-2,0,-3],[2,-2,-1],[3,1,0]]",
                       "A·B = [[8,2,3], [-2,-8,-6], [-5,-7,-2]]"),
            incisos=(
                ProblemInciso("a", "Aᵀ − AB", "[[-9, -1, -3], [2, 11, 8], [7, 5, -1]]."),
                ProblemInciso("b", "AB − Bᵀ", "[[10, 0, 0], [-2, -6, -7], [-2, -6, -2]]."),
            ),
        ),
    ),

    # ------------------------------------------------------------------
    # Determinantes (69 al 76)
    # ------------------------------------------------------------------
    ExamExercise(69, _UNIT, "Determinantes (69–76)", "Determinante 3×3 (Sarrus)", _EJ, 4,
                 "determinant", {"method": "sarrus", "A": [[3, 4, 1], [1, 1, 2], [2, 2, 1]]}),
    ExamExercise(70, _UNIT, "Determinantes (69–76)", "Determinante 4×4 (B)", _EJ, 4,
                 "determinant", {"method": "triangulation", "A": [[1, 0, 0, 3], [0, -1, 0, 4], [2, 3, 0, 0], [1, 5, -2, 6]]}),
    ExamExercise(71, _UNIT, "Determinantes (69–76)", "Determinante 4×4 (A)", _EJ, 4,
                 "determinant", {"method": "triangulation", "A": [[1, 0, -1, 0], [2, 1, 0, -3], [0, -2, 1, 1], [1, 2, 0, -1]]}),
    ExamExercise(72, _UNIT, "Determinantes (69–76)", "Determinante 4×4 (B)", _EJ, 4,
                 "determinant", {"method": "triangulation", "A": [[1, 0, 1, 1], [0, 2, 0, 0], [0, 1, -2, 0], [-1, 0, -2, 1]]}),
    ExamExercise(73, _UNIT, "Determinantes (69–76)", "Determinante 4×4 (B)", _EJ, 4,
                 "determinant", {"method": "triangulation", "A": [[1, 3, 5, 2], [0, -1, 3, 4], [2, 1, 9, 6], [3, 2, 4, 8]]}),
    ExamExercise(74, _UNIT, "Determinantes (69–76)", "Determinante 4×4 por reducción por filas", _EJ, 4,
                 "determinant", {"method": "triangulation", "A": [[1, -3, 1, -2], [2, -5, -1, -2], [0, -4, 5, 1], [-3, 10, -6, 8]]}),
    ExamExercise(75, _UNIT, "Determinantes (69–76)", "Independencia lineal vía determinante", _EJ, 4,
                 "determinant", {"method": "sarrus", "A": [[5, -3, 2], [-7, 3, -7], [9, -5, 5]]},
                 guide=ProblemGuide(
                     classification="3 vectores en ℝ³ son L.I. sí y solo sí det([v₁ v₂ v₃]) ≠ 0.",
                     incisos=(ProblemInciso("Criterio", "Conclusión desde det(A)", "Si det ≠ 0, son linealmente independientes; si det = 0, son dependientes."),),
                 )),
    ExamExercise(76, _UNIT, "Determinantes (69–76)", "Propiedad multiplicativa det(AB) = det(A)·det(B)", _EJ, 4,
                 "determinant_properties",
                 {"A": [[2, 1, 0], [1, 3, 1], [0, 1, 2]], "B": [[1, 0, 2], [0, 1, 1], [1, 1, 0]], "k": 1}),

    # ------------------------------------------------------------------
    # Matriz inversa (77 al 89)
    # ------------------------------------------------------------------
    ExamExercise(77, _UNIT, "Matriz inversa (77–89)", "Inversa 3×3 y comprobación A·A⁻¹ = I", _EJ, 1,
                 "matrix_inverse", {"A": [[1, -2, -1], [-1, 5, 6], [5, -4, 5]]}),
    ExamExercise(78, _UNIT, "Matriz inversa (77–89)", "Determinar si matriz 3×3 es invertible (singular)", _EJ, 1,
                 "matrix_inverse", {"A": [[2, 3, 4], [2, 3, 4], [2, 3, 4]]},
                 guide=ProblemGuide(
                     classification="Las tres filas son idénticas → det(A) = 0.",
                     incisos=(ProblemInciso("Conclusión", "¿Es invertible?", "No es invertible (matriz singular, rango 1 < 3)."),),
                 )),
    ExamExercise(79, _UNIT, "Matriz inversa (77–89)", "Inversa 3×3 por Gauss-Jordan [A | I]", _EJ, 1,
                 "matrix_inverse", {"A": [[2, 1, 1], [1, 3, 2], [1, 0, 0]]}),
    ExamExercise(80, _UNIT, "Matriz inversa (77–89)", "Inversa 3×3 por adjunta y cofactores (fracciones)", _EJ, 4,
                 "adjugate", {"A": [[Fraction(1, 2), Fraction(1, 2), 0], [0, Fraction(1, 2), Fraction(1, 2)], [Fraction(1, 2), 0, 1]]}),
    ExamExercise(81, _UNIT, "Matriz inversa (77–89)", "Inversa 3×3 por adjunta y cofactores", _EJ, 4,
                 "adjugate", {"A": [[2, 1, 0], [1, 1, 1], [0, 2, 1]]}),
    ExamExercise(82, _UNIT, "Matriz inversa (77–89)", "Inversa 3×3 por adjunta y cofactores", _EJ, 4,
                 "adjugate", {"A": [[1, 2, 0], [0, 1, 1], [1, 0, 1]]}),
    ExamExercise(83, _UNIT, "Matriz inversa (77–89)", "Inversa 3×3 por adjunta y cofactores", _EJ, 4,
                 "adjugate", {"A": [[1, 1, 1], [3, 0, -4], [1, 2, 5]]}),
    ExamExercise(84, _UNIT, "Matriz inversa (77–89)", "Inversa 3×3 por adjunta y cofactores", _EJ, 4,
                 "adjugate", {"A": [[2, 1, -1], [1, 2, 3], [-1, 1, 2]]}),
    ExamExercise(85, _UNIT, "Matriz inversa (77–89)", "Inversa 3×3 por adjunta y cofactores", _EJ, 4,
                 "adjugate", {"A": [[1, 2, 3], [2, 3, 4], [3, 1, 2]]}),
    ExamExercise(86, _UNIT, "Matriz inversa (77–89)", "Inversa 5×5 por Gauss-Jordan (no adjunta)", _EJ, 1,
                 "matrix_inverse", {"A": [[1, 0, 1, 2, 1], [2, 1, 0, 1, 1], [1, 2, 1, 0, 1], [0, 1, 2, 1, 2], [1, 0, 1, 1, 1]]},
                 guide=ProblemGuide(
                     classification="Matriz 5×5 invertible: det(A) = 4 ≠ 0.",
                     incisos=(ProblemInciso("Incisos a–c", "det(A), A⁻¹ y A·A⁻¹ = I", "Invertible (det = 4). Se aplica Gauss-Jordan a [A | I₅] y se verifica A·A⁻¹ = I₅."),),
                 )),
    ExamExercise(87, _UNIT, "Matriz inversa (77–89)", "Inversa 5×5 por Gauss-Jordan (no adjunta)", _EJ, 1,
                 "matrix_inverse", {"A": [[1, 1, 2, 2, 1], [2, 0, 1, 0, 1], [1, 1, 0, 0, 1], [1, 1, 0, 1, 0], [2, 0, 1, 1, 1]]},
                 guide=ProblemGuide(
                     classification="Matriz 5×5 invertible: det(A) = 4 ≠ 0.",
                     incisos=(ProblemInciso("Incisos a–c", "det(A), A⁻¹ y A·A⁻¹ = I", "Invertible (det = 4). Gauss-Jordan produce A⁻¹ exacta y A·A⁻¹ = I₅."),),
                 )),
    ExamExercise(88, _UNIT, "Matriz inversa (77–89)", "Inversa 5×5 por Gauss-Jordan (no adjunta)", _EJ, 1,
                 "matrix_inverse", {"A": [[0, 1, 1, 1, 0], [1, 1, 0, 1, 0], [1, 1, 1, 1, 1], [1, 0, 1, 2, 1], [1, 0, 1, 0, 0]]},
                 guide=ProblemGuide(
                     classification="Matriz 5×5 invertible: det(A) = 4 ≠ 0.",
                     incisos=(ProblemInciso("Incisos a–c", "det(A), A⁻¹ y A·A⁻¹ = I", "Invertible (det = 4). Gauss-Jordan produce A⁻¹ exacta y A·A⁻¹ = I₅."),),
                 )),
    ExamExercise(89, _UNIT, "Matriz inversa (77–89)", "Inversa 5×5 por Gauss-Jordan (triangular inferior)", _EJ, 1,
                 "matrix_inverse", {"A": [[1, 0, 0, 0, 0], [2, 1, 0, 0, 0], [1, 1, 1, 0, 0], [0, 1, 2, 1, 0], [1, 0, 1, 1, 3]]},
                 guide=ProblemGuide(
                     classification="Matriz 5×5 triangular inferior: det(A) = 1·1·1·1·3 = 3 ≠ 0.",
                     incisos=(ProblemInciso("Incisos a–c", "det(A), A⁻¹ y A·A⁻¹ = I", "Invertible (det = 3). Gauss-Jordan produce A⁻¹ exacta con tercios y A·A⁻¹ = I₅."),),
                 )),

    # ------------------------------------------------------------------
    # Regla de Cramer (90 al 95)
    # ------------------------------------------------------------------
    ExamExercise(90, _UNIT, "Regla de Cramer (90–95)", "Sistema 2×2 por Regla de Cramer", _EJ, 0,
                 "cramer", {"augmented": [[3, -4, 15], [-2, 3, -12]], "solver": "cramer"}),
    ExamExercise(91, _UNIT, "Regla de Cramer (90–95)", "Sistema 2×2 por Regla de Cramer", _EJ, 0,
                 "cramer", {"augmented": [[5, -3, -19], [2, -7, -25]], "solver": "cramer"}),
    ExamExercise(92, _UNIT, "Regla de Cramer (90–95)", "Sistema 2×2 por Regla de Cramer (fracciones)", _EJ, 0,
                 "cramer", {"augmented": [[2, -4, 5], [4, 12, 15]], "solver": "cramer"}),
    ExamExercise(93, _UNIT, "Regla de Cramer (90–95)", "Sistema 3×3 por Regla de Cramer", _EJ, 0,
                 "cramer", {"augmented": [[2, 1, 1, 6], [3, -2, -3, 5], [8, 2, 5, 11]], "solver": "cramer"}),
    ExamExercise(94, _UNIT, "Regla de Cramer (90–95)", "Sistema 3×3 por Regla de Cramer", _EJ, 0,
                 "cramer", {"augmented": [[2, 2, 1, 7], [1, 2, 1, 0], [-1, 1, 3, 1]], "solver": "cramer"}),
    ExamExercise(95, _UNIT, "Regla de Cramer (90–95)", "Sistema 3×3 por Regla de Cramer", _EJ, 0,
                 "cramer", {"augmented": [[-5, 8, 10, -8], [1, -7, 0, -2], [10, 10, 6, 9]], "solver": "cramer"}),

    # ------------------------------------------------------------------
    # Factorización LU (96 al 100)
    # ------------------------------------------------------------------
    ExamExercise(96, _UNIT, "Factorización LU (96–100)", "A = LU, Ly = b y Ux = y (3×3)", _EJ, 5,
                 "lu", {"A": [[2, -6, 4], [-4, 8, 0], [0, -4, 6]], "b": [2, -4, 6]}),
    ExamExercise(97, _UNIT, "Factorización LU (96–100)", "A = LU, Ly = b y Ux = y (3×3)", _EJ, 5,
                 "lu", {"A": [[3, -7, -2], [-3, 5, 1], [6, -4, 0]], "b": [-7, 5, 2]}),
    ExamExercise(98, _UNIT, "Factorización LU (96–100)", "A = LU, Ly = b y Ux = y (3×3)", _EJ, 5,
                 "lu", {"A": [[1, -1, 2], [1, -3, 1], [3, 7, 5]], "b": [0, -5, 7]}),
    ExamExercise(99, _UNIT, "Factorización LU (96–100)", "A = LU, Ly = b y Ux = y (3×3)", _EJ, 5,
                 "lu", {"A": [[2, -4, 2], [-4, 5, 2], [6, -9, 1]], "b": [6, 0, 6]}),
    ExamExercise(100, _UNIT, "Factorización LU (96–100)", "A = LU, Ly = b y Ux = y (3×3)", _EJ, 5,
                 "lu", {"A": [[2, 1, 1], [4, 3, 3], [8, 7, 9]], "b": [4, 10, 24]}),
)
