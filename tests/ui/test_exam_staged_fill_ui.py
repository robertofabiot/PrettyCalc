"""Pruebas de UI para el atajo rápido N + número con rellenado gradual (W)."""

from __future__ import annotations

from PySide6.QtCore import Qt

from prettycalc.core.exam_catalog import ALL_EXERCISES, get_exercise
from prettycalc.core.types import Matrix, format_scalar
from prettycalc.ui.exam_selector import build_staged_exam_fill
from prettycalc.ui.main_window import MainWindow


def test_chord_stages_without_filling_and_shows_subtle_icon_under_2s(qtbot):
    """N + dígitos + Enter no rellena nada y solo muestra el ícono ≤ 2 s."""
    window = MainWindow()
    qtbot.addWidget(window)
    window.show()
    qtbot.waitExposed(window)

    # Cambiar primero a módulo 1 (Matrices) para comprobar que no salta de módulo al detectar N+1.
    window.set_module(1)
    assert window.module_stack.currentIndex() == 1
    window.setFocus()

    qtbot.keyClick(window, Qt.Key_N)
    qtbot.keyClick(window, Qt.Key_1)
    qtbot.keyClick(window, Qt.Key_Return)

    # No debe haber cambiado de módulo ni rellenado datos ni mostrado la guía.
    assert window.module_stack.currentIndex() == 1
    assert not window.exam_guide_panel.isVisible()
    assert window._staged_exam_fill is not None
    assert window._staged_exam_fill.exercise.number == 1

    indicator = window._exam_request_indicator
    assert indicator.isVisible()
    assert indicator._timer.interval() <= 2000

    # Debe ocultarse por sí solo dentro de ≤ 2 segundos.
    qtbot.waitUntil(lambda: not indicator.isVisible(), timeout=2200)


def test_w_fills_one_number_per_press_including_when_cell_has_focus(qtbot):
    """Cada pulsación de W rellena exactamente una celda/valor en orden."""
    window = MainWindow()
    qtbot.addWidget(window)
    window.show()
    qtbot.waitExposed(window)

    # Numeral 1: sistema lineal 3x3 aumentado [A | b] -> 3x4 = 12 celdas.
    ex1 = get_exercise(1)
    expected_mat = Matrix(ex1.payload["augmented"])
    expected_texts = [
        format_scalar(expected_mat.get(r, c), mode="fraction")
        for r in range(expected_mat.rows)
        for c in range(expected_mat.cols)
    ]

    window.set_module(3)
    window.setFocus()
    qtbot.keyClick(window, Qt.Key_N)
    qtbot.keyClick(window, Qt.Key_1)
    qtbot.keyClick(window, Qt.Key_Return)

    # Antes de pulsar W, sigue en módulo 3 y sin rellenar.
    assert window.module_stack.currentIndex() == 3

    # Primera W: prepara el módulo 0 con celdas vacías y rellena solo la celda (0, 0).
    qtbot.keyClick(window, Qt.Key_W)
    assert window.module_stack.currentIndex() == 0
    grid = window.linear_systems_view.matrix_grid
    assert (grid.num_rows, grid.num_vars) == (expected_mat.rows, expected_mat.cols - 1)
    flat_now = [cell.text() for row in grid.cells for cell in row]
    assert flat_now == [expected_texts[0]] + [""] * (len(expected_texts) - 1)

    # Simular que el usuario enfocó una celda de la matriz y sigue pulsando W.
    grid.cells[0][0].setFocus()
    qtbot.keyClick(grid.cells[0][0], Qt.Key_W)
    flat_now = [cell.text() for row in grid.cells for cell in row]
    assert flat_now == expected_texts[:2] + [""] * (len(expected_texts) - 2)

    # Completar las 4 celdas restantes una por una.
    for step_idx in range(2, len(expected_texts)):
        qtbot.keyClick(grid.cells[0][0], Qt.Key_W)
        flat_now = [cell.text() for row in grid.cells for cell in row]
        assert flat_now[: step_idx + 1] == expected_texts[: step_idx + 1]
        assert all(t == "" for t in flat_now[step_idx + 1 :])

    # Al terminar, no auto-resuelve y la cola queda vacía.
    assert window._staged_exam_fill is None
    assert len(window.linear_systems_view.stepper_carousel._steps) == 0


def test_w_fills_numerical_method_fields_one_by_one(qtbot):
    """En métodos numéricos cada W rellena un campo (f(x), a, b, tol)."""
    window = MainWindow()
    qtbot.addWidget(window)
    window.show()
    qtbot.waitExposed(window)

    # Buscar un ejercicio de bisección en el catálogo.
    bisection_ex = next(ex for ex in ALL_EXERCISES if ex.action == "bisection")
    window.stage_exam_exercise(bisection_ex.number)

    tab = window.numerical_methods_view._bisection_tab
    qtbot.keyClick(window, Qt.Key_W)
    assert window.module_stack.currentIndex() == 8
    assert tab._fx_edit.text() == bisection_ex.payload["expr"]
    assert tab._a_edit.text() == ""
    assert tab._b_edit.text() == ""
    assert tab._tol_edit.text() == ""

    qtbot.keyClick(window, Qt.Key_W)
    assert tab._a_edit.text() == f"{bisection_ex.payload['a']:g}"
    assert tab._b_edit.text() == ""

    qtbot.keyClick(window, Qt.Key_W)
    assert tab._b_edit.text() == f"{bisection_ex.payload['b']:g}"
    assert tab._tol_edit.text() == ""

    qtbot.keyClick(window, Qt.Key_W)
    assert tab._tol_edit.text() == f"{bisection_ex.payload['tol']:g}"
    if bisection_ex.payload["max_iter"] != 50:
        qtbot.keyClick(window, Qt.Key_W)
        assert tab._maxiter_spin.value() == bisection_ex.payload["max_iter"]

    assert window._staged_exam_fill is None


def test_all_131_exercises_stage_and_fill_cleanly(qtbot):
    """Todos los 131 numerales del catálogo completan su rellenado gradual sin errores."""
    window = MainWindow()
    qtbot.addWidget(window)

    for ex in ALL_EXERCISES:
        staged = build_staged_exam_fill(window, ex)
        assert staged.has_remaining(), f"Numeral #{ex.number} sin pasos de rellenado"
        while staged.has_remaining():
            assert staged.advance()
        for sub in ex.subitems:
            sub_staged = build_staged_exam_fill(window, ex, subitem=sub)
            assert sub_staged.has_remaining(), (
                f"Numeral #{ex.number} subitem {sub.key} sin pasos de rellenado"
            )
            while sub_staged.has_remaining():
                assert sub_staged.advance()
