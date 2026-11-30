"""Catálogo de la Unidad IV: Métodos numéricos (Numerales 101 al 131).

Incluye representación posicional, errores y Maclaurin (101–108),
Bisección (109–116), Newton-Raphson (117–125) y Jacobi / Gauss-Seidel (126–131).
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

_UNIT = "Unidad IV"
_EJ = "Ejercicio 5 min"


def _bis(
    number: int,
    title: str,
    expr: str,
    a: float,
    b: float,
    tol: float,
    max_iter: int,
    guide: ProblemGuide | None = None,
) -> ExamExercise:
    return ExamExercise(
        number=number,
        unit=_UNIT,
        section="Bisección (109–116)",
        title=title,
        kind=_EJ,
        module_index=8,
        action="bisection",
        payload={
            "expr": expr,
            "a": a,
            "b": b,
            "tol": tol,
            "max_iter": max_iter,
            "stop_by_ea_pct": True,
        },
        guide=guide,
    )


def _nr(
    number: int,
    title: str,
    expr: str,
    x0: float,
    tol_pct: float,
    max_iter: int = 50,
    guide: ProblemGuide | None = None,
) -> ExamExercise:
    return ExamExercise(
        number=number,
        unit=_UNIT,
        section="Newton-Raphson (117–125)",
        title=title,
        kind=_EJ,
        module_index=8,
        action="newton_raphson",
        payload={"expr": expr, "x0": x0, "tol_pct": tol_pct, "max_iter": max_iter},
        guide=guide,
    )


def _iter_ex(
    number: int,
    title: str,
    method: str,
    A: list,
    b: list,
    tol_fraction: Fraction,
    guide: ProblemGuide | None = None,
) -> ExamExercise:
    return ExamExercise(
        number=number,
        unit=_UNIT,
        section="Jacobi y Gauss-Seidel (126–131)",
        title=title,
        kind=_EJ,
        module_index=9,
        action="iterative",
        payload={
            "A": A,
            "b": b,
            "x0": [0, 0, 0],
            "method": method,
            "tol_fraction": tol_fraction,
            "criterion": "relative",
            "max_iter": 50,
        },
        guide=guide,
    )


_SYS_126 = ([[10, 2, -1], [-3, -6, 2], [1, 1, 5]], [27, Fraction(-123, 2), Fraction(-43, 2)])
_SYS_128 = ([[15, -3, -1], [-3, 18, -6], [-4, -1, 12]], [3800, 1200, 2350])
_SYS_130 = ([[4, -1, 1], [4, -8, 1], [-2, 1, 5]], [7, -21, 15])


UNIT4_EXERCISES: Tuple[ExamExercise, ...] = (
    # ------------------------------------------------------------------
    # Errores y representación numérica (101 al 108)
    # ------------------------------------------------------------------
    ExamExercise(
        101, _UNIT, "Posicional (101–105)", "Base 2: a) 1101011₂ y b) 1011100₂", _EJ, 8,
        "positional", {"number": 107},
        subitems=(
            SubItem("a", "a) 1101011 (base 2)", {"number": 107}, "1101011₂ = 64+32+8+2+1 = 107₁₀."),
            SubItem("b", "b) 1011100 (base 2)", {"number": 92}, "1011100₂ = 64+16+8+4 = 92₁₀."),
        ),
        guide=ProblemGuide(
            incisos=(
                ProblemInciso("a", "1101011 (base 2)", "1·2⁶ + 1·2⁵ + 0·2⁴ + 1·2³ + 0·2² + 1·2¹ + 1·2⁰ = 107₁₀."),
                ProblemInciso("b", "1011100 (base 2)", "1·2⁶ + 0·2⁵ + 1·2⁴ + 1·2³ + 1·2² + 0·2¹ + 0·2⁰ = 92₁₀."),
            ),
        ),
    ),
    ExamExercise(
        102, _UNIT, "Posicional (101–105)", "Base 2: c) 1110101₂ y d) 1001110₂", _EJ, 8,
        "positional", {"number": 117},
        subitems=(
            SubItem("c", "c) 1110101 (base 2)", {"number": 117}, "1110101₂ = 64+32+16+4+1 = 117₁₀."),
            SubItem("d", "d) 1001110 (base 2)", {"number": 78}, "1001110₂ = 64+8+4+2 = 78₁₀."),
        ),
        guide=ProblemGuide(
            incisos=(
                ProblemInciso("c", "1110101 (base 2)", "1·2⁶ + 1·2⁵ + 1·2⁴ + 0·2³ + 1·2² + 0·2¹ + 1·2⁰ = 117₁₀."),
                ProblemInciso("d", "1001110 (base 2)", "1·2⁶ + 0·2⁵ + 0·2⁴ + 1·2³ + 1·2² + 1·2¹ + 0·2⁰ = 78₁₀."),
            ),
        ),
    ),
    ExamExercise(
        103, _UNIT, "Posicional (101–105)", "e) 1111111₂ y f) 57 203₁₀", _EJ, 8,
        "positional", {"number": 127},
        subitems=(
            SubItem("e", "e) 1111111 (base 2)", {"number": 127}, "1111111₂ = 64+32+16+8+4+2+1 = 127₁₀."),
            SubItem("f", "f) 57 203 (base 10)", {"number": 57203}, "5·10⁴ + 7·10³ + 2·10² + 0·10¹ + 3·10⁰."),
        ),
        guide=ProblemGuide(
            incisos=(
                ProblemInciso("e", "1111111 (base 2)", "Suma de 2⁶ a 2⁰ = 127₁₀."),
                ProblemInciso("f", "57 203 (base 10)", "5·10⁴ + 7·10³ + 2·10² + 0·10¹ + 3·10⁰ = 50000 + 7000 + 200 + 3."),
            ),
        ),
    ),
    ExamExercise(
        104, _UNIT, "Posicional (101–105)", "Base 10: g) 34 518 y h) 92 406", _EJ, 8,
        "positional", {"number": 34518},
        subitems=(
            SubItem("g", "g) 34 518 (base 10)", {"number": 34518}, "3·10⁴ + 4·10³ + 5·10² + 1·10¹ + 8·10⁰."),
            SubItem("h", "h) 92 406 (base 10)", {"number": 92406}, "9·10⁴ + 2·10³ + 4·10² + 0·10¹ + 6·10⁰."),
        ),
        guide=ProblemGuide(
            incisos=(
                ProblemInciso("g", "34 518 (base 10)", "3·10⁴ + 4·10³ + 5·10² + 1·10¹ + 8·10⁰."),
                ProblemInciso("h", "92 406 (base 10)", "9·10⁴ + 2·10³ + 4·10² + 0·10¹ + 6·10⁰."),
            ),
        ),
    ),
    ExamExercise(
        105, _UNIT, "Posicional (101–105)", "Base 10: i) 61 782 y j) 20 145", _EJ, 8,
        "positional", {"number": 61782},
        subitems=(
            SubItem("i", "i) 61 782 (base 10)", {"number": 61782}, "6·10⁴ + 1·10³ + 7·10² + 8·10¹ + 2·10⁰."),
            SubItem("j", "j) 20 145 (base 10)", {"number": 20145}, "2·10⁴ + 0·10³ + 1·10² + 4·10¹ + 5·10⁰."),
        ),
        guide=ProblemGuide(
            incisos=(
                ProblemInciso("i", "61 782 (base 10)", "6·10⁴ + 1·10³ + 7·10² + 8·10¹ + 2·10⁰."),
                ProblemInciso("j", "20 145 (base 10)", "2·10⁴ + 0·10³ + 1·10² + 4·10¹ + 5·10⁰."),
            ),
        ),
    ),
    ExamExercise(
        106, _UNIT, "Errores numéricos (106–108)", "Aproximación diferencial vs cambio exacto: f(x)=x³", _EJ, 8,
        "error_propagation", {"expr": "x**3", "x": 2.5, "dx": 0.01},
        guide=ProblemGuide(
            variables=("f(x) = x³", "f′(x) = 3x²", "x = 2.5,   Δx = 0.01"),
            classification="Nota: el PDF tiene una errata tipográfica en el inciso b) al repetir Δf = f′(x)Δx; el cambio exacto real es Δf = f(x + Δx) − f(x).",
            incisos=(
                ProblemInciso("a", "Aproximación diferencial df = f′(x)dx", "f′(2.5) = 3·(2.5)² = 18.75  ⇒  df = 18.75 · 0.01 = 0.187500."),
                ProblemInciso("b", "Cambio exacto real Δf = f(2.51) − f(2.5)", "2.51³ − 2.5³ = 15.813251 − 15.625000 = 0.188251."),
                ProblemInciso("c", "Comparación |df − Δf|", "|0.187500 − 0.188251| = 0.000751 (error relativo de 0.399 % respecto a Δf; muy cercana para Δx = 0.01)."),
            ),
        ),
    ),
    ExamExercise(
        107, _UNIT, "Errores numéricos (106–108)", "Error verdadero y relativo %: puente vs remache", _EJ, 8,
        "error_comparison", {"x_true": 10000.0, "x_approx": 9999.0},
        subitems=(
            SubItem("puente", "Puente (10 000 vs 9 999)", {"x_true": 10000.0, "x_approx": 9999.0},
                    "Eₜ = 1 cm;  εₜ = 0.01 %."),
            SubItem("remache", "Remache (10 vs 9)", {"x_true": 10.0, "x_approx": 9.0},
                    "Eₜ = 1 cm;  εₜ = 10 % (1000 veces más grave)."),
        ),
        guide=ProblemGuide(
            incisos=(
                ProblemInciso("Puente", "xᵥ = 10 000 cm, xₐ = 9 999 cm", "|Eₜ| = 1 cm,  εₜ = (1 / 10 000)·100 = 0.01 %."),
                ProblemInciso("Remache", "xᵥ = 10 cm, xₐ = 9 cm", "|Eₜ| = 1 cm,  εₜ = (1 / 10)·100 = 10.00 %."),
                ProblemInciso("Conclusión", "¿Dónde es más grave el error?", "En el remache: aunque ambos errores absolutos son de 1 cm, su error relativo porcentual (10 %) es 1000 veces mayor."),
            ),
        ),
    ),
    ExamExercise(
        108, _UNIT, "Errores numéricos (106–108)", "Serie de Maclaurin para e^0.5 (εₛ = 0.05 %)", _EJ, 8,
        "maclaurin", {"x": 0.5, "tol_pct": 0.05, "true_value": 1.648721},
        guide=ProblemGuide(
            variables=("x = 0.5", "Valor verdadero de referencia = 1.648721", "Criterio de paro: εₐ < 0.05 %"),
            equations=("eˣ = 1 + x + x²/2! + x³/3! + …",),
            incisos=(
                ProblemInciso("Convergencia", "Términos hasta εₐ < 0.05 %",
                              "Se requieren 6 términos (hasta x⁵/5!): aproximación = 1.648698,  εₜ = 0.001400 %,  εₐ = 0.015795 % < 0.05 %."),
            ),
        ),
    ),

    # ------------------------------------------------------------------
    # Método de Bisección (109 al 116)
    # ------------------------------------------------------------------
    _bis(109, "Bisección: x³ − 2x − 5 en [2, 3] (εₛ = 0.01 %)", "x**3 - 2*x - 5", 2.0, 3.0, 0.01, 50),
    _bis(110, "Bisección: x³ + x − 1 en [0, 1] (εₛ = 0.01 %)", "x**3 + x - 1", 0.0, 1.0, 0.01, 50),
    _bis(111, "Bisección: eˣ − 3x en [0, 1] (εₛ = 0.01 %)", "exp(x) - 3*x", 0.0, 1.0, 0.01, 50),
    _bis(112, "Bisección: x⁴ − x − 10 en [1, 2] (εₛ = 0.01 %)", "x**4 - x - 10", 1.0, 2.0, 0.01, 50),
    _bis(113, "Bisección 5 iteraciones: x³ − 4x − 1 en [2, 3]", "x**3 - 4*x - 1", 2.0, 3.0, 0.01, 5,
         guide=ProblemGuide(
             classification="Máximo 5 iteraciones con εₛ = 0.01 %.",
             incisos=(ProblemInciso("5ª iteración", "Después de 5 iteraciones", "xr = 2.093750, εₐ ≈ 1.492537 % ≥ 0.01 % (aún no cumple εₐ < εₛ)."),),
         )),
    _bis(114, "Bisección examen: x³ − x − 2 en [1, 2] (εₛ = 1.5 %, máx 6)", "x**3 - x - 2", 1.0, 2.0, 1.5, 6),
    _bis(115, "Bisección examen: x⁴ − 5x² + 4 en [0.6, 1.2] (εₛ = 1.5 %, máx 6)", "x**4 - 5*x**2 + 4", 0.6, 1.2, 1.5, 6),
    _bis(116, "Bisección examen: x³ + 4x² − 10 en [1, 2] (εₛ = 1.5 %, máx 6)", "x**3 + 4*x**2 - 10", 1.0, 2.0, 1.5, 6),

    # ------------------------------------------------------------------
    # Método de Newton-Raphson (117 al 125)
    # ------------------------------------------------------------------
    _nr(117, "Newton-Raphson: x³ − x − 2, x₀ = 1.5", "x**3 - x - 2", 1.5, 0.01),
    _nr(118, "Newton-Raphson: x³ − 2x − 5, x₀ = 2.0", "x**3 - 2*x - 5", 2.0, 0.01),
    _nr(119, "Newton-Raphson: e⁻ˣ − x, x₀ = 0", "exp(-x) - x", 0.0, 0.01),
    _nr(120, "Newton-Raphson: x¹⁰ − 1, x₀ = 1.1", "x**10 - 1", 1.1, 0.01),
    _nr(121, "Newton-Raphson: x⁵ − 4x⁴ + 5x³ − 6x + 4, x₀ = −1.25", "x**5 - 4*x**4 + 5*x**3 - 6*x + 4", -1.25, 0.01),
    _nr(122, "Newton-Raphson (3 iter.): x³ − 2x − 5, x₀ = 2", "x**3 - 2*x - 5", 2.0, 1e-12, max_iter=3,
        guide=ProblemGuide(
            classification="Exactamente 3 iteraciones desde x₀ = 2 (se reporta error absoluto |xᵢ₊₁ − xᵢ| y εₐ %).",
            incisos=(
                ProblemInciso("Iteración 1", "x₀ = 2 → x₁ = 2.1", "|Δx| = 0.1,  εₐ ≈ 4.761905 %."),
                ProblemInciso("Iteración 2", "x₁ = 2.1 → x₂ = 2.094568121", "|Δx| ≈ 0.005432,  εₐ ≈ 0.259326 %."),
                ProblemInciso("Iteración 3", "x₂ → x₃ = 2.094551482", "|Δx| ≈ 0.000017,  εₐ ≈ 0.000794 %."),
            ),
        )),
    _nr(123, "Newton-Raphson: cos(x) − x, x₀ = 0.5 (εₛ = 0.001 %)", "cos(x) - x", 0.5, 0.001,
        guide=ProblemGuide(notes="Las funciones trigonométricas se evalúan en radianes.")),
    _nr(124, "Newton-Raphson: cos(x) − x, x₀ = 1 (εₛ = 0.0001 %)", "cos(x) - x", 1.0, 0.0001,
        guide=ProblemGuide(notes="Las funciones trigonométricas se evalúan en radianes.")),
    _nr(125, "Newton-Raphson: x² − 5 = 0 (√5), x₀ = 2 (εₛ = 0.0001 %)", "x**2 - 5", 2.0, 0.0001),

    # ------------------------------------------------------------------
    # Métodos iterativos: Jacobi y Gauss-Seidel (126 al 131)
    # ------------------------------------------------------------------
    _iter_ex(126, "Gauss-Seidel 3×3 (εₛ = 5 %)", "gauss_seidel", _SYS_126[0], _SYS_126[1], Fraction(1, 20)),
    _iter_ex(127, "Jacobi 3×3 (εₛ = 5 %)", "jacobi", _SYS_126[0], _SYS_126[1], Fraction(1, 20)),
    _iter_ex(128, "Gauss-Seidel: Reactores químicos (εₛ = 5 %)", "gauss_seidel", _SYS_128[0], _SYS_128[1], Fraction(1, 20)),
    _iter_ex(129, "Jacobi: Reactores químicos (εₛ = 5 %)", "jacobi", _SYS_128[0], _SYS_128[1], Fraction(1, 20)),
    _iter_ex(130, "Gauss-Seidel 3×3 (εₛ = 1 %)", "gauss_seidel", _SYS_130[0], _SYS_130[1], Fraction(1, 100)),
    _iter_ex(131, "Jacobi 3×3 (εₛ = 1 %)", "jacobi", _SYS_130[0], _SYS_130[1], Fraction(1, 100)),
)
