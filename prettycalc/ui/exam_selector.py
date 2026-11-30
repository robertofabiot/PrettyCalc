"""Selector oculto (Ctrl+E) y panel discreto para los 131 numerales de la guía."""

from __future__ import annotations

from html import escape
from typing import Optional

try:
    from PySide6.QtWidgets import (
        QButtonGroup,
        QCheckBox,
        QDialog,
        QFrame,
        QHBoxLayout,
        QLabel,
        QLineEdit,
        QListWidget,
        QListWidgetItem,
        QPushButton,
        QTextBrowser,
        QVBoxLayout,
        QWidget,
    )
    from PySide6.QtCore import QEvent, Qt, Signal
except ImportError:  # pragma: no cover
    QDialog = object  # type: ignore
    QFrame = object  # type: ignore
    Signal = lambda *args: None  # type: ignore

from prettycalc.core.exam_catalog import (
    ALL_EXERCISES,
    ExamExercise,
    SubItem,
    search_exercises,
)
from prettycalc.ui.theme import (
    COLOR_ACCENT_WARNING,
    COLOR_BG_BASE,
    COLOR_INTERACTIVE_DISABLED,
    COLOR_INTERACTIVE_IDLE,
    COLOR_SURFACE_ELEVATED,
    COLOR_SURFACE_INNER,
    COLOR_TEXT_MUTED,
    COLOR_TEXT_PRIMARY,
    FONT_FAMILY_MONO,
    FONT_FAMILY_SANS,
    apply_widget_class,
    rgba,
)

__all__ = [
    "ExamGuidePanel",
    "ExamSelectorDialog",
    "dispatch_exam_exercise",
]


class ExamSelectorDialog(QDialog):
    """Diálogo compacto de búsqueda rápida para los 131 numerales de la guía."""

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.setObjectName("examSelectorDialog")
        self.setWindowTitle("Guía de ejercicios — Examen Final (1–131)")
        self.setModal(True)
        self.resize(660, 480)
        self._selected: Optional[ExamExercise] = None
        self._auto_solve = True
        self._items_map: list[ExamExercise] = list(ALL_EXERCISES)
        self._setup_ui()
        self._populate("")

    def _setup_ui(self) -> None:
        self.setStyleSheet(
            f"QDialog#examSelectorDialog {{ background-color: {COLOR_BG_BASE}; }}"
        )
        root = QVBoxLayout(self)
        root.setContentsMargins(16, 14, 16, 14)
        root.setSpacing(10)

        header = QLabel("Selector de guía de examen (1 al 131)")
        header.setStyleSheet(
            f"font-size: 17px; font-weight: 600; color: {COLOR_TEXT_PRIMARY};"
        )
        root.addWidget(header)

        self.search_edit = QLineEdit()
        self.search_edit.setObjectName("examSearchEdit")
        self.search_edit.setPlaceholderText(
            "Escribe el numeral (ej. 51, 86, 117) o palabra clave y pulsa Enter…"
        )
        self.search_edit.setStyleSheet(
            f"background-color: {COLOR_SURFACE_INNER}; color: {COLOR_TEXT_PRIMARY}; "
            f"border: 1px solid {COLOR_INTERACTIVE_DISABLED}; border-radius: 6px; "
            f"padding: 8px 10px; font-family: {FONT_FAMILY_MONO}; font-size: 14px;"
        )
        self.search_edit.textChanged.connect(self._populate)
        self.search_edit.returnPressed.connect(self._accept_current)
        self.search_edit.installEventFilter(self)
        root.addWidget(self.search_edit)

        self.list_widget = QListWidget()
        self.list_widget.setObjectName("examListWidget")
        self.list_widget.setAlternatingRowColors(False)
        self.list_widget.setStyleSheet(
            f"QListWidget {{ background-color: {COLOR_SURFACE_INNER}; "
            f"color: {COLOR_TEXT_PRIMARY}; border: 1px solid {COLOR_INTERACTIVE_DISABLED}; "
            f"border-radius: 6px; font-family: {FONT_FAMILY_MONO}; font-size: 13px; padding: 4px; }}"
            f"QListWidget::item {{ padding: 6px 8px; border-radius: 4px; }}"
            f"QListWidget::item:selected {{ background-color: {rgba(COLOR_INTERACTIVE_IDLE, 0.24)}; "
            f"color: {COLOR_TEXT_PRIMARY}; }}"
        )
        self.list_widget.itemDoubleClicked.connect(lambda _item: self._accept_current())
        root.addWidget(self.list_widget, stretch=1)

        footer = QHBoxLayout()
        footer.setSpacing(10)
        self.auto_solve_chk = QCheckBox("Resolver automáticamente al cargar")
        self.auto_solve_chk.setChecked(True)
        self.auto_solve_chk.setStyleSheet(
            f"color: {COLOR_TEXT_MUTED}; font-size: 13px; font-family: {FONT_FAMILY_SANS};"
        )
        footer.addWidget(self.auto_solve_chk)
        footer.addStretch(1)

        self.load_only_btn = QPushButton("Solo cargar datos")
        self.load_only_btn.setObjectName("secondaryAction")
        self.load_only_btn.setCursor(Qt.PointingHandCursor)
        self.load_only_btn.clicked.connect(self._accept_without_solve)
        footer.addWidget(self.load_only_btn)

        self.load_btn = QPushButton("Cargar")
        self.load_btn.setObjectName("primaryAction")
        self.load_btn.setCursor(Qt.PointingHandCursor)
        self.load_btn.clicked.connect(self._accept_current)
        footer.addWidget(self.load_btn)
        root.addLayout(footer)

    def showEvent(self, event) -> None:  # noqa: N802
        super().showEvent(event)
        self.search_edit.setFocus()
        self.search_edit.selectAll()

    def eventFilter(self, watched, event) -> bool:  # noqa: N802
        if watched is self.search_edit and event.type() == QEvent.Type.KeyPress:
            key = event.key()
            if key in (Qt.Key_Down, Qt.Key_Up) and self.list_widget.count() > 0:
                delta = 1 if key == Qt.Key_Down else -1
                nxt = max(0, min(self.list_widget.count() - 1, self.list_widget.currentRow() + delta))
                self.list_widget.setCurrentRow(nxt)
                return True
        return super().eventFilter(watched, event)

    def _populate(self, query: str) -> None:
        self._items_map = search_exercises(query)
        self.list_widget.clear()
        for ex in self._items_map:
            text = f"#{ex.number:03d}  ·  {ex.unit}  ·  {ex.section}  —  {ex.title}  [{ex.kind}]"
            item = QListWidgetItem(text)
            item.setData(Qt.UserRole, ex.number)
            self.list_widget.addItem(item)
        if self.list_widget.count() > 0:
            self.list_widget.setCurrentRow(0)

    def _accept_current(self) -> None:
        row = self.list_widget.currentRow()
        if 0 <= row < len(self._items_map):
            self._selected = self._items_map[row]
            self._auto_solve = self.auto_solve_chk.isChecked()
            self.accept()

    def _accept_without_solve(self) -> None:
        row = self.list_widget.currentRow()
        if 0 <= row < len(self._items_map):
            self._selected = self._items_map[row]
            self._auto_solve = False
            self.accept()

    def selected_exercise(self) -> Optional[ExamExercise]:
        return self._selected

    def auto_solve(self) -> bool:
        return self._auto_solve


class ExamGuidePanel(QFrame):
    """Panel discreto y colapsable con planteamiento, incisos y chips de sub-incisos."""

    subitemSelected = Signal(object, object)  # (ExamExercise, SubItem)
    closed = Signal()

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.setObjectName("examGuidePanel")
        apply_widget_class(self, "elevated-card")
        self._exercise: Optional[ExamExercise] = None
        self._collapsed = False
        self._subitem_buttons: dict[str, QPushButton] = {}
        self._setup_ui()
        self.setVisible(False)

    def _setup_ui(self) -> None:
        self.setStyleSheet(
            f"QFrame#examGuidePanel {{ background-color: {COLOR_SURFACE_ELEVATED}; "
            f"border: 1px solid {rgba(COLOR_INTERACTIVE_IDLE, 0.35)}; border-radius: 8px; }}"
        )
        root = QVBoxLayout(self)
        root.setContentsMargins(12, 8, 12, 8)
        root.setSpacing(6)

        header = QHBoxLayout()
        header.setSpacing(8)
        self.title_lbl = QLabel("")
        self.title_lbl.setWordWrap(True)
        self.title_lbl.setStyleSheet(
            f"font-size: 14px; font-weight: 600; color: {COLOR_TEXT_PRIMARY};"
        )
        header.addWidget(self.title_lbl, stretch=1)

        self.toggle_btn = QPushButton("Ocultar detalle")
        self.toggle_btn.setObjectName("secondaryAction")
        self.toggle_btn.setCursor(Qt.PointingHandCursor)
        self.toggle_btn.clicked.connect(self._toggle_collapsed)
        header.addWidget(self.toggle_btn)

        self.close_btn = QPushButton("×")
        self.close_btn.setObjectName("secondaryAction")
        self.close_btn.setToolTip("Cerrar panel de guía (Esc)")
        self.close_btn.setFixedWidth(32)
        self.close_btn.setCursor(Qt.PointingHandCursor)
        self.close_btn.clicked.connect(self.dismiss)
        header.addWidget(self.close_btn)
        root.addLayout(header)

        self.chips_container = QWidget()
        self.chips_row = QHBoxLayout(self.chips_container)
        self.chips_row.setContentsMargins(0, 0, 0, 0)
        self.chips_row.setSpacing(6)
        self.chips_group = QButtonGroup(self)
        self.chips_group.setExclusive(True)
        root.addWidget(self.chips_container)

        self.body = QTextBrowser()
        self.body.setObjectName("examGuideBody")
        self.body.setOpenExternalLinks(False)
        self.body.setMaximumHeight(185)
        self.body.setStyleSheet(
            f"background-color: {COLOR_SURFACE_INNER}; color: {COLOR_TEXT_PRIMARY}; "
            f"border: none; border-radius: 6px; padding: 6px 10px; "
            f"font-family: {FONT_FAMILY_SANS}; font-size: 13px;"
        )
        root.addWidget(self.body)

    def _toggle_collapsed(self) -> None:
        self._collapsed = not self._collapsed
        has_guide = self._exercise is not None and self._exercise.guide is not None
        self.body.setVisible(has_guide and not self._collapsed)
        self.toggle_btn.setText("Mostrar detalle" if self._collapsed else "Ocultar detalle")

    def dismiss(self) -> None:
        self.setVisible(False)
        self.closed.emit()

    def show_exercise(
        self,
        exercise: ExamExercise,
        *,
        active_subitem_key: Optional[str] = None,
        visible: bool = True,
    ) -> None:
        """Carga el panel si el numeral tiene sub-incisos o guía; si no, lo oculta."""
        if exercise.guide is None and not exercise.subitems:
            self._exercise = None
            self.setVisible(False)
            return

        self._exercise = exercise
        self._collapsed = False
        self.title_lbl.setText(
            f"Numeral #{exercise.number}  ·  {exercise.unit}  ·  "
            f"{exercise.title}  ({exercise.kind})"
        )

        self._rebuild_chips(exercise, active_subitem_key)

        if exercise.guide is not None:
            self.body.setHtml(self._format_guide_html(exercise, active_subitem_key))
            self.body.setVisible(True)
            self.toggle_btn.setVisible(True)
            self.toggle_btn.setText("Ocultar detalle")
        else:
            self.body.clear()
            self.body.setVisible(False)
            self.toggle_btn.setVisible(False)

        self.setVisible(visible)

    def _rebuild_chips(
        self, exercise: ExamExercise, active_key: Optional[str]
    ) -> None:
        for btn in self._subitem_buttons.values():
            self.chips_group.removeButton(btn)
            btn.setParent(None)
            btn.deleteLater()
        self._subitem_buttons.clear()
        while self.chips_row.count():
            item = self.chips_row.takeAt(0)
            w = item.widget()
            if w is not None:
                w.setParent(None)
                w.deleteLater()

        if not exercise.subitems:
            self.chips_container.setVisible(False)
            return

        lbl = QLabel("Sub-incisos:")
        lbl.setStyleSheet(f"color: {COLOR_TEXT_MUTED}; font-size: 12px; font-weight: 600;")
        self.chips_row.addWidget(lbl)

        chosen_key = active_key or exercise.subitems[0].key
        for sub in exercise.subitems:
            btn = QPushButton(sub.label)
            btn.setObjectName("modeToggle")
            btn.setCheckable(True)
            btn.setChecked(sub.key == chosen_key)
            btn.setCursor(Qt.PointingHandCursor)
            if sub.note:
                btn.setToolTip(sub.note)
            btn.clicked.connect(
                lambda _chk=False, ex=exercise, s=sub: self._emit_subitem(ex, s)
            )
            self.chips_group.addButton(btn)
            self.chips_row.addWidget(btn)
            self._subitem_buttons[sub.key] = btn

        self.chips_row.addStretch(1)
        self.chips_container.setVisible(True)

    def _emit_subitem(self, exercise: ExamExercise, sub: SubItem) -> None:
        self.subitemSelected.emit(exercise, sub)
        if exercise.guide is not None:
            self.body.setHtml(self._format_guide_html(exercise, sub.key))

    @staticmethod
    def _format_guide_html(
        exercise: ExamExercise, active_key: Optional[str] = None
    ) -> str:
        guide = exercise.guide
        assert guide is not None
        parts: list[str] = []

        if active_key and exercise.subitems:
            sub = next((s for s in exercise.subitems if s.key == active_key), None)
            if sub and sub.note:
                parts.append(
                    f"<p style='margin:2px 0;'>"
                    f"<b style='color:{COLOR_INTERACTIVE_IDLE};'>Sub-inciso activo ({escape(sub.label)}):</b> "
                    f"{escape(sub.note)}</p>"
                )

        if guide.variables:
            vars_html = "<br>".join(f"• {escape(v)}" for v in guide.variables)
            parts.append(
                f"<p style='margin:3px 0;'>"
                f"<b style='color:{COLOR_INTERACTIVE_IDLE};'>Variables:</b><br>{vars_html}</p>"
            )

        if guide.equations:
            eqs_html = "<br>".join(
                f"<code style='font-family:{FONT_FAMILY_MONO};'>{escape(e)}</code>"
                for e in guide.equations
            )
            parts.append(
                f"<p style='margin:3px 0;'>"
                f"<b style='color:{COLOR_INTERACTIVE_IDLE};'>Planteamiento / Ecuaciones:</b><br>{eqs_html}</p>"
            )

        if guide.classification:
            parts.append(
                f"<p style='margin:3px 0;'>"
                f"<b style='color:{COLOR_ACCENT_WARNING};'>Clasificación:</b> "
                f"{escape(guide.classification)}</p>"
            )

        for inc in guide.incisos:
            parts.append(
                f"<p style='margin:3px 0;'>"
                f"<b style='color:{COLOR_INTERACTIVE_IDLE};'>Inciso {escape(inc.label)}):</b> "
                f"<i>{escape(inc.prompt)}</i> &rarr; "
                f"<b>{escape(inc.answer)}</b></p>"
            )

        if guide.notes:
            parts.append(
                f"<p style='margin:3px 0; color:{COLOR_TEXT_MUTED};'>{escape(guide.notes)}</p>"
            )

        return "".join(parts)


def dispatch_exam_exercise(
    window,
    exercise: ExamExercise,
    *,
    auto_solve: bool = True,
    subitem: Optional[SubItem] = None,
    show_guide: bool = True,
) -> None:
    """Cambia al módulo correcto, inyecta los datos del numeral y actualiza el panel discreto."""
    active_sub = subitem
    if active_sub is None and exercise.subitems:
        active_sub = exercise.subitems[0]

    action = (active_sub.action if active_sub and active_sub.action else exercise.action)
    payload = (active_sub.payload if active_sub is not None else exercise.payload)

    window.set_module(exercise.module_index)

    # ── Módulo 1: Sistemas Lineales / Cramer / Aplicaciones ──────────────────
    if action in ("linear_system", "cramer"):
        window.linear_systems_view.load_exam_system(
            payload["augmented"],
            solver=payload.get("solver", "cramer" if action == "cramer" else "gauss"),
            auto_solve=auto_solve,
        )
    elif action == "applied_chemical":
        window.linear_systems_view.load_exam_applied("chemical", payload, auto_solve=auto_solve)
    elif action == "applied_leontief":
        window.linear_systems_view.load_exam_applied("leontief", payload, auto_solve=auto_solve)
    elif action == "applied_diet":
        window.linear_systems_view.load_exam_applied("diet", payload, auto_solve=auto_solve)
    elif action == "applied_traffic":
        window.linear_systems_view.load_exam_applied("traffic", payload, auto_solve=auto_solve)

    # ── Módulo 2: Álgebra Matricial ──────────────────────────────────────────
    elif action == "matrix_ops":
        window.matrix_operations_view.load_exam_binary(
            payload["op"], payload["A"], payload["B"], auto_solve=auto_solve
        )
    elif action == "matrix_scalar":
        window.matrix_operations_view.load_exam_scalar(
            payload["k"], payload["A"], auto_solve=auto_solve
        )
    elif action == "matrix_transpose":
        window.matrix_operations_view.load_exam_transpose(
            payload["A"],
            b=payload.get("B"),
            k=payload.get("scalar"),
            auto_solve=auto_solve,
        )
    elif action == "matrix_inverse":
        window.matrix_operations_view.load_exam_inverse(payload["A"], auto_solve=auto_solve)

    # ── Módulo 3: Vectores en ℝⁿ ─────────────────────────────────────────────
    elif action == "vectors_basic":
        window.vectors_view.load_exam_basic(
            payload["op"],
            payload["u"],
            payload["v"],
            k=payload.get("k"),
            auto_solve=auto_solve,
        )
    elif action == "vectors_combination":
        window.vectors_view.load_exam_combination(
            payload["vectors"], payload["target"], auto_solve=auto_solve
        )
    elif action == "vectors_independence":
        window.vectors_view.load_exam_independence(payload["vectors"], auto_solve=auto_solve)

    # ── Módulo 4: Ecuaciones Matriciales ─────────────────────────────────────
    elif action == "matrix_equation":
        window.matrix_equations_view.load_exam_equation(
            payload["A"], payload["b"], auto_solve=auto_solve
        )
    elif action == "matrix_vector_distributive":
        window.matrix_equations_view.load_exam_distributive(
            payload["A"], payload["u"], payload["v"], auto_solve=auto_solve
        )
    elif action == "matrix_vector_eval":
        window.matrix_equations_view.load_exam_product_av(
            payload["A"], payload["v"], auto_solve=auto_solve
        )

    # ── Módulo 5: Determinantes y Adjunta ────────────────────────────────────
    elif action in ("determinant", "adjugate", "determinant_properties"):
        method = (
            "adjugate" if action == "adjugate"
            else ("properties" if action == "determinant_properties" else payload["method"])
        )
        window.determinants_view.load_exam_determinant(
            method,
            payload["A"],
            b=payload.get("B"),
            k=payload.get("k"),
            auto_solve=auto_solve,
        )

    # ── Módulo 6: Factorización LU ───────────────────────────────────────────
    elif action == "lu":
        window.lu_view.load_exam_lu(payload["A"], payload["b"], auto_solve=auto_solve)

    # ── Módulo 9: Métodos Numéricos ──────────────────────────────────────────
    elif action == "positional":
        window.numerical_methods_view.load_positional_preset(
            payload["number"], auto_solve=auto_solve
        )
    elif action == "error_propagation":
        window.numerical_methods_view.load_propagation_preset(
            payload["expr"], payload["x"], payload["dx"], auto_solve=auto_solve
        )
    elif action == "error_comparison":
        window.numerical_methods_view.load_error_preset(
            payload["x_true"], payload["x_approx"], auto_solve=auto_solve
        )
    elif action == "maclaurin":
        window.numerical_methods_view.load_maclaurin_preset(
            payload["x"], payload["tol_pct"], payload["true_value"], auto_solve=auto_solve
        )
    elif action == "bisection":
        window.numerical_methods_view.load_bisection_preset(
            payload["expr"],
            payload["a"],
            payload["b"],
            payload["tol"],
            payload["max_iter"],
            stop_by_ea_pct=payload.get("stop_by_ea_pct", False),
            auto_solve=auto_solve,
        )
    elif action == "newton_raphson":
        window.numerical_methods_view.load_newton_preset(
            payload["expr"],
            payload["x0"],
            payload["tol_pct"],
            payload.get("max_iter", 50),
            auto_solve=auto_solve,
        )

    # ── Módulo 10: Métodos Iterativos ────────────────────────────────────────
    elif action == "iterative":
        window.iterative_view.load_exam_preset(
            payload["A"],
            payload["b"],
            x0=payload.get("x0"),
            method=payload.get("method", "both"),
            tol_fraction=payload["tol_fraction"],
            criterion=payload.get("criterion", "relative"),
            max_iter=payload.get("max_iter", 50),
            auto_solve=auto_solve,
        )

    if hasattr(window, "exam_guide_panel"):
        window.exam_guide_panel.show_exercise(
            exercise,
            active_subitem_key=active_sub.key if active_sub else None,
            visible=show_guide,
        )
