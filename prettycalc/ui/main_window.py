"""Ventana principal de PrettyCalc en PySide6."""

from __future__ import annotations
import os
import sys
from typing import Optional

try:
    from PySide6.QtWidgets import (
        QMainWindow,
        QWidget,
        QVBoxLayout,
        QHBoxLayout,
        QLabel,
        QApplication,
        QStackedWidget,
        QPushButton,
        QTabWidget,
        QLineEdit,
        QPlainTextEdit,
        QTextEdit,
        QSpinBox,
        QDoubleSpinBox,
        QComboBox,
    )
    from PySide6.QtGui import QAction, QKeySequence, QColor, QPalette, QShortcut
    from PySide6.QtCore import QEvent, QTimer, Qt
except ImportError:
    QMainWindow = object  # type: ignore

from prettycalc.ui.modules.linear_systems_view import LinearSystemsView
from prettycalc.ui.modules.matrix_operations_view import MatrixOperationsView
from prettycalc.ui.modules.vectors_view import VectorsView
from prettycalc.ui.modules.matrix_equations_view import MatrixEquationsView
from prettycalc.ui.modules.determinants_view import DeterminantsView
from prettycalc.ui.modules.lu_factorization_view import LUFactorizationView
from prettycalc.ui.modules.linear_transformations_view import LinearTransformationsView
from prettycalc.ui.modules.vector_spaces_view import VectorSpacesView
from prettycalc.ui.modules.numerical_methods_view import NumericalMethodsView
from prettycalc.ui.modules.iterative_methods_view import IterativeMethodsView
from prettycalc.core.exam_catalog import EXERCISES_BY_NUMBER, get_exercise
from prettycalc.ui import motion
from prettycalc.ui.exam_selector import (
    ExamGuidePanel,
    ExamRequestIndicator,
    ExamSelectorDialog,
    StagedExamFill,
    build_staged_exam_fill,
    dispatch_exam_exercise,
)
from prettycalc.ui.navigation_bar import COMPACT_WIDTH, ModularNavigationBar, brand_icon
from prettycalc.ui.platform_setup import (
    apply_title_bar_theme,
    configure_high_dpi,
    configure_platform_environment,
    prepare_application,
)
from prettycalc.ui.preferences_dialog import (
    PreferencesDialog,
    ShortcutsDialog,
    restart_application,
)
from prettycalc.ui.theme import (
    ACTIVE_THEME,
    load_appearance,
    get_global_stylesheet,
    get_app_palette,
    COLOR_BG_BASE,
    COLOR_SURFACE_ELEVATED,
    COLOR_TEXT_PRIMARY,
    COLOR_INTERACTIVE_IDLE,
    COLOR_TEXT_MUTED,
)

_MODULE_SUBTITLES = (
    "Sistemas de ecuaciones lineales  ·  eliminación por filas",
    "Álgebra matricial  ·  A ± B, k·A, A·B y Aᵀ",
    "Vectores en ℝⁿ  ·  operaciones y combinación lineal",
    "Ecuaciones matriciales  ·  A x = b y propiedades de A · x",
    "Determinantes  ·  Sarrus, triangulación, cofactores y adjunta",
    "Factorización LU  ·  A = LU, Ly = b y Ux = y",
    "Transformaciones Lineales  ·  T(v) = A·v, nu T, im T y rango",
    "Espacios Vectoriales  ·  Conjuntos Generadores, Bases y Dimensión",
    "Métodos Numéricos  ·  Bisección, Graficador, Posicional y Errores",
    "Métodos Iterativos  ·  Jacobi, Gauss-Seidel y convergencia",
)

#: Paneles y avisos que aparecen y desaparecen dentro de los módulos: la pista
#: de Cramer, «Mostrar pasos», la tarjeta de B, la caja de Laplace, el esquema
#: de Sarrus, la adjunta, la leyenda de permutación y los arreglos rápidos.
_REVEALED_PANELS = (
    "method_hint",
    "combo_stepper",
    "indep_stepper",
    "transpose_b_card",
    "laplace_box",
    "sarrus_diagram",
    "adjugate_section",
    "swap_legend",
    "tmi_key_card",
    "properties_checklist",
    "identity_compare_row",
    "zero_note",
    "c_zero_note",
    "compare_summary",
    "fix_dims_btn",
    "fix_b_btn",
    "sarrus_fix_btn",
    "metric_fix_dims_btn",
    "laplace_suggest_btn",
    "make_square_btn",
    "combo_contradiction_btn",
)



def _digit_from_key_event(event) -> Optional[str]:
    """Extrae el dígito '0'..'9' desde fila superior o teclado numérico."""
    key = event.key()
    if Qt.Key_0 <= key <= Qt.Key_9:
        return chr(ord("0") + (key - Qt.Key_0))
    nv = event.nativeVirtualKey()
    if 0x30 <= nv <= 0x39:
        return chr(nv)
    if 0x60 <= nv <= 0x69:
        return chr(ord("0") + (nv - 0x60))
    return None


def _is_editable_widget(widget) -> bool:
    """Devuelve True si el widget es un campo de entrada de texto o numérico."""
    if widget is None:
        return False
    if isinstance(
        widget,
        (QLineEdit, QPlainTextEdit, QTextEdit, QSpinBox, QDoubleSpinBox),
    ):
        return True
    if isinstance(widget, QComboBox) and widget.isEditable():
        return True
    return False


def _page_header_html(subtitle: str) -> str:
    """Encabezado de página: nombre del módulo destacado y descripción tenue."""
    title, _sep, detail = subtitle.partition("  ·  ")
    html = (
        f"<span style='font-size:22px; font-weight:600; color:{COLOR_TEXT_PRIMARY};'>{title}</span>"
    )
    if detail:
        html += (
            f"<span style='font-size:15px; color:{COLOR_TEXT_MUTED};'>"
            f"&nbsp;&nbsp;&nbsp;{detail}</span>"
        )
    return html



class MainWindow(QMainWindow):
    """Shell multi-módulo: barra lateral de navegación y diez vistas persistentes."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("PrettyCalc — Álgebra lineal")
        self.setWindowIcon(brand_icon())
        self.setMinimumSize(1080, 680)
        self.resize(1380, 800)
        app = QApplication.instance()
        if app is not None:
            prepare_application(app)
        palette = get_app_palette()
        if palette is not None:
            if app is not None:
                app.setPalette(palette)
            self.setPalette(palette)
        self.setStyleSheet(get_global_stylesheet())
        self._setup_ui()
        self._setup_shortcuts()

    def resizeEvent(self, event) -> None:  # noqa: N802
        # Nada se anima mientras se redimensiona la ventana: lo pendiente salta al final.
        if event.oldSize().isValid() and event.oldSize() != event.size():
            motion.finish_all()
        super().resizeEvent(event)
        if self.nav_bar.is_drawer_open():
            self.nav_bar.close_drawer()

    def showEvent(self, event) -> None:  # noqa: N802
        super().showEvent(event)
        # Windows pinta la barra de título blanca aunque el tema sea oscuro.
        apply_title_bar_theme(self, dark=ACTIVE_THEME != "light")
        # El logotipo se dibuja una vez al abrir; no se repite al cambiar de módulo.
        self.nav_bar.brand_mark.play_intro()

    def _setup_ui(self) -> None:
        root_widget = QWidget()
        root_widget.setObjectName("rootWidget")
        self.setCentralWidget(root_widget)

        shell = QHBoxLayout(root_widget)
        shell.setContentsMargins(0, 0, 0, 0)
        shell.setSpacing(0)

        # El riel ocupa su columna; la barra se superpone encima y, al pasar el
        # cursor, se despliega como cajón sobre el lienzo sin empujar el contenido.
        self.nav_rail_space = QWidget()
        self.nav_rail_space.setObjectName("navRailSpace")
        self.nav_rail_space.setFixedWidth(COMPACT_WIDTH)
        shell.addWidget(self.nav_rail_space)
        self.nav_bar = ModularNavigationBar(root_widget)
        self.nav_bar.module_changed.connect(self._on_module_changed)
        root_widget.installEventFilter(self)

        self.shortcuts_btn = self.nav_bar.add_footer_item("?", "Atajos de teclado", "Atajos")
        self.shortcuts_btn.setToolTip("Atajos de teclado (F1)")
        self.shortcuts_btn.clicked.connect(self.show_shortcuts)

        self.appearance_btn = self.nav_bar.add_footer_item("Aa", "Apariencia", "Apariencia")
        self.appearance_btn.setAccessibleName("Apariencia y accesibilidad")
        self.appearance_btn.setToolTip("Tema, alto contraste y tamaño de la interfaz (Ctrl+,)")
        self.appearance_btn.clicked.connect(self.show_preferences)

        content = QWidget()
        content.setObjectName("contentArea")
        main_layout = QVBoxLayout(content)
        main_layout.setContentsMargins(22, 16, 22, 16)
        main_layout.setSpacing(12)
        shell.addWidget(content, stretch=1)

        self.subtitle_lbl = QLabel()
        self.subtitle_lbl.setObjectName("pageHeader")
        self.subtitle_lbl.setTextFormat(Qt.RichText)
        self.subtitle_lbl.setText(_page_header_html(_MODULE_SUBTITLES[0]))
        main_layout.addWidget(self.subtitle_lbl)

        self.exam_guide_panel = ExamGuidePanel(self)
        self.exam_guide_panel.subitemSelected.connect(self._on_exam_subitem_selected)
        main_layout.addWidget(self.exam_guide_panel)

        self.module_stack = QStackedWidget()
        self.linear_systems_view = LinearSystemsView()
        self.matrix_operations_view = MatrixOperationsView()
        self.vectors_view = VectorsView()
        self.matrix_equations_view = MatrixEquationsView()
        self.determinants_view = DeterminantsView()
        self.lu_view = LUFactorizationView()
        self.module_stack.addWidget(self.linear_systems_view)
        self.module_stack.addWidget(self.matrix_operations_view)
        self.module_stack.addWidget(self.vectors_view)
        self.module_stack.addWidget(self.matrix_equations_view)
        self.module_stack.addWidget(self.determinants_view)
        self.module_stack.addWidget(self.lu_view)
        self.linear_transformations_view = LinearTransformationsView()
        self.module_stack.addWidget(self.linear_transformations_view)
        self.vector_spaces_view = VectorSpacesView()
        self.module_stack.addWidget(self.vector_spaces_view)
        self.numerical_methods_view = NumericalMethodsView()
        self.module_stack.addWidget(self.numerical_methods_view)
        self.iterative_view = IterativeMethodsView()
        self.module_stack.addWidget(self.iterative_view)
        main_layout.addWidget(self.module_stack, stretch=1)
        self.determinants_view.inverseExported.connect(self._send_inverse_to_matrices)
        self._register_reveals()
        self._exam_request_indicator = ExamRequestIndicator(root_widget)
        self.nav_bar.use_drawer()
        self._place_nav()

    def _place_nav(self) -> None:
        root = self.centralWidget()
        if root is None:
            return
        self.nav_bar.setGeometry(0, 0, self.nav_bar.width(), root.height())
        self.nav_bar.raise_()
        if hasattr(self, "_exam_request_indicator"):
            self._exam_request_indicator.reposition()
            if self._exam_request_indicator.isVisible():
                self._exam_request_indicator.raise_()

    def eventFilter(self, watched, event) -> bool:  # noqa: N802
        if watched is self.centralWidget() and event.type() == QEvent.Type.Resize:
            self._place_nav()
        elif self._handle_exam_chord_event(watched, event):
            return True
        return super().eventFilter(watched, event)

    def closeEvent(self, event) -> None:  # noqa: N802
        app = QApplication.instance()
        if app is not None:
            app.removeEventFilter(self)
        super().closeEvent(event)

    def _belongs_to_this_window(self, watched) -> bool:
        if watched is self:
            return True
        if isinstance(watched, QWidget):
            return watched.window() is self
        return False

    def _handle_exam_chord_event(self, watched, event) -> bool:
        """Captura N + dígitos (1..131) y el avance paso a paso con W."""
        if event.type() != QEvent.Type.KeyPress:
            return False
        if not self._belongs_to_this_window(watched):
            return False

        key = event.key()
        mods = event.modifiers()

        if (
            key == Qt.Key_Escape
            and not mods
            and hasattr(self, "exam_guide_panel")
            and self.exam_guide_panel.isVisible()
        ):
            self._clear_exam_chord()
            self._dismiss_exam_guide()
            return True

        if (
            key == Qt.Key_W
            and not (mods & (Qt.ControlModifier | Qt.AltModifier | Qt.MetaModifier))
            and self._staged_exam_fill is not None
            and self._staged_exam_fill.has_remaining()
        ):
            if event.isAutoRepeat():
                return True
            self._clear_exam_chord()
            self._advance_staged_exam_fill()
            return True

        if _is_editable_widget(watched) or _is_editable_widget(QApplication.focusWidget()):
            if self._exam_chord_digits or self._exam_prefix_armed:
                self._clear_exam_chord()
            return False

        # Nunca interferir con atajos que usan Ctrl o Alt (Ctrl+E, Ctrl+Shift+E, Ctrl+1..0, etc.)
        if mods & (Qt.ControlModifier | Qt.AltModifier):
            if (self._exam_chord_digits or self._exam_prefix_armed) and key not in (
                Qt.Key_Control,
                Qt.Key_Shift,
                Qt.Key_Alt,
            ):
                self._clear_exam_chord()
            return False

        if key == Qt.Key_N:
            if event.isAutoRepeat():
                return True
            self._exam_chord_digits = ""
            self._exam_prefix_armed = True
            self._exam_chord_timer.stop()
            self._exam_arm_timer.start()
            return True

        if not (self._exam_prefix_armed or self._exam_chord_digits):
            return False

        digit = _digit_from_key_event(event)
        if digit is not None:
            self._append_exam_digit(digit)
            return True

        if self._exam_chord_digits and key in (Qt.Key_Return, Qt.Key_Enter):
            self._commit_exam_chord()
            return True

        if self._exam_chord_digits and key == Qt.Key_Backspace:
            self._exam_chord_digits = self._exam_chord_digits[:-1]
            if self._exam_chord_digits:
                self._exam_chord_timer.start()
            else:
                self._exam_chord_timer.stop()
                self._exam_arm_timer.start()
            return True

        if key == Qt.Key_Escape:
            self._clear_exam_chord()
            return False

        if key in (Qt.Key_Shift, Qt.Key_CapsLock, Qt.Key_NumLock):
            return False

        self._clear_exam_chord()
        return False

    def _append_exam_digit(self, digit: str) -> None:
        self._exam_prefix_armed = True
        if hasattr(self, "_exam_arm_timer"):
            self._exam_arm_timer.stop()
        if len(self._exam_chord_digits) < 3:
            self._exam_chord_digits += digit
        self._exam_chord_timer.start()

    def _clear_exam_chord(self) -> None:
        self._exam_chord_digits = ""
        self._exam_prefix_armed = False
        if hasattr(self, "_exam_chord_timer"):
            self._exam_chord_timer.stop()
        if hasattr(self, "_exam_arm_timer"):
            self._exam_arm_timer.stop()

    def _commit_exam_chord(self) -> None:
        digits = self._exam_chord_digits
        self._clear_exam_chord()
        if not digits:
            return
        number = int(digits)
        if number in EXERCISES_BY_NUMBER:
            self.stage_exam_exercise(number)

    def _register_reveals(self) -> None:
        """Paneles, avisos y pestañas que entran con un fundido al aparecer."""
        for index in range(self.module_stack.count()):
            view = self.module_stack.widget(index)
            motion.fade_when_shown(*(getattr(view, name, None) for name in _REVEALED_PANELS))
            for tabs in view.findChildren(QTabWidget):
                motion.fade_page_changes(tabs)

    def _send_inverse_to_matrices(self, matrix) -> None:
        """Determinantes → Matrices: abre el Módulo 2 con A⁻¹ en la página de la inversa."""
        self.set_module(1)
        self.matrix_operations_view.receive_inverse(matrix)

    def _setup_shortcuts(self) -> None:
        for index in range(10):  # Ctrl+1 … Ctrl+9 y Ctrl+0 para el décimo (Métodos Iterativos)
            action = QAction(self)
            action.setShortcut(QKeySequence(f"Ctrl+{(index + 1) % 10}"))
            action.triggered.connect(lambda _checked=False, i=index: self.set_module(i))
            self.addAction(action)
        help_action = QAction(self)
        help_action.setShortcut(QKeySequence(Qt.Key_F1))
        help_action.triggered.connect(self.show_shortcuts)
        self.addAction(help_action)
        prefs_action = QAction(self)
        prefs_action.setShortcut(QKeySequence("Ctrl+,"))
        prefs_action.triggered.connect(self.show_preferences)
        self.addAction(prefs_action)
        self._exam_auto_solve = True
        self._exam_chord_digits = ""
        self._exam_prefix_armed = False
        self._staged_exam_fill: Optional[StagedExamFill] = None
        self._exam_chord_timer = QTimer(self)
        self._exam_chord_timer.setSingleShot(True)
        self._exam_chord_timer.setInterval(500)
        self._exam_chord_timer.timeout.connect(self._commit_exam_chord)
        self._exam_arm_timer = QTimer(self)
        self._exam_arm_timer.setSingleShot(True)
        self._exam_arm_timer.setInterval(2000)
        self._exam_arm_timer.timeout.connect(self._clear_exam_chord)
        app = QApplication.instance()
        if app is not None:
            app.installEventFilter(self)
        self._exam_shortcut = QShortcut(QKeySequence("Ctrl+E"), self)
        self._exam_shortcut.setContext(Qt.WidgetWithChildrenShortcut)
        self._exam_shortcut.activated.connect(self.open_exam_selector)
        self._exam_toggle_shortcut = QShortcut(QKeySequence("Ctrl+Shift+E"), self)
        self._exam_toggle_shortcut.setContext(Qt.WidgetWithChildrenShortcut)
        self._exam_toggle_shortcut.activated.connect(self.toggle_exam_guide)

    def _dismiss_exam_guide(self) -> None:
        if hasattr(self, "exam_guide_panel") and self.exam_guide_panel.isVisible():
            self.exam_guide_panel.dismiss()

    def toggle_exam_guide(self) -> None:
        """Alterna la visibilidad del panel de guía del último ejercicio cargado (Ctrl+Shift+E)."""
        panel = getattr(self, "exam_guide_panel", None)
        if panel is None:
            return
        if panel.isVisible():
            panel.dismiss()
        elif getattr(panel, "_exercise", None) is not None:
            panel.setVisible(True)

    def open_exam_selector(self) -> None:
        """Abre el selector oculto de ejercicios de la guía (Ctrl+E)."""
        dialog = ExamSelectorDialog(self)
        if dialog.exec():
            exercise = dialog.selected_exercise()
            if exercise is not None:
                self._staged_exam_fill = None
                self._exam_auto_solve = dialog.auto_solve()
                dispatch_exam_exercise(
                    self, exercise, auto_solve=self._exam_auto_solve
                )

    def stage_exam_exercise(
        self,
        number: int,
        *,
        subitem_key: Optional[str] = None,
    ) -> None:
        """Registra el numeral (1..131) para rellenarlo valor por valor con ``W``."""
        exercise = get_exercise(number)
        subitem = None
        if subitem_key is not None:
            subitem = next(
                (s for s in exercise.subitems if s.key == subitem_key), None
            )
        self._exam_auto_solve = False
        self._staged_exam_fill = build_staged_exam_fill(
            self, exercise, subitem=subitem
        )
        if hasattr(self, "_exam_request_indicator"):
            self._exam_request_indicator.pulse()

    def _advance_staged_exam_fill(self) -> bool:
        if self._staged_exam_fill is None:
            return False
        advanced = self._staged_exam_fill.advance()
        if not self._staged_exam_fill.has_remaining():
            self._staged_exam_fill = None
        return advanced

    def load_exam_exercise(
        self,
        number: int,
        *,
        auto_solve: bool = True,
        subitem_key: Optional[str] = None,
        show_guide: bool = True,
    ) -> None:
        """Carga e inyecta directamente un numeral (1..131) en su módulo."""
        exercise = get_exercise(number)
        subitem = None
        if subitem_key is not None:
            subitem = next(
                (s for s in exercise.subitems if s.key == subitem_key), None
            )
        self._staged_exam_fill = None
        self._exam_auto_solve = auto_solve
        dispatch_exam_exercise(
            self,
            exercise,
            auto_solve=auto_solve,
            subitem=subitem,
            show_guide=show_guide,
        )

    def _on_exam_subitem_selected(self, exercise, subitem) -> None:
        dispatch_exam_exercise(
            self,
            exercise,
            auto_solve=getattr(self, "_exam_auto_solve", True),
            subitem=subitem,
        )

    def show_shortcuts(self) -> None:
        """Hoja de atajos de teclado (F1)."""
        dialog = ShortcutsDialog(self)
        dialog.exec()

    def show_preferences(self) -> None:
        """Tema y escala; ofrece reiniciar para aplicarlos."""
        dialog = PreferencesDialog(self)
        if dialog.exec() and dialog.restart_requested:
            restart_application()

    def set_module(self, index: int) -> None:
        """Conmuta el módulo visible y sincroniza la barra de navegación."""
        self._on_module_changed(index)
        self.nav_bar.set_current_index(index, emit=False)

    def _on_module_changed(self, index: int) -> None:
        if index < 0 or index >= self.module_stack.count():
            return
        # Lo que vuela entre widgets pertenece al módulo que se va: salta a su final.
        motion.finish_all()
        changing = index != self.module_stack.currentIndex()
        if changing:
            # La página que se va se desvanece encima de la que llega (por
            # instantánea: nunca un efecto sobre una página con decenas de campos).
            motion.crossfade_out(self.module_stack, motion.BASE)
            motion.crossfade_out(self.subtitle_lbl, motion.BASE)
        self.module_stack.setCurrentIndex(index)
        if 0 <= index < len(_MODULE_SUBTITLES):
            self.subtitle_lbl.setText(_page_header_html(_MODULE_SUBTITLES[index]))

    @property
    def matrix_grid(self):
        return self.linear_systems_view.matrix_grid

    @property
    def solve_btn(self):
        return self.linear_systems_view.solve_btn

    @property
    def reset_btn(self):
        return self.linear_systems_view.reset_btn

    @property
    def dashboard_card(self):
        return self.linear_systems_view.dashboard_card

    @property
    def stepper_carousel(self):
        return self.linear_systems_view.stepper_carousel

    def solve_system(self) -> None:
        self.linear_systems_view.solve_system()

    def reset_matrix(self) -> None:
        self.linear_systems_view.reset_matrix()

    def load_sample_case1(self) -> None:
        self.set_module(0)
        self.linear_systems_view.load_sample_case1()

    def load_sample_case2(self) -> None:
        self.set_module(0)
        self.linear_systems_view.load_sample_case2()

    def load_sample_case3(self) -> None:
        self.set_module(0)
        self.linear_systems_view.load_sample_case3()


def apply_scale_environment() -> float:
    """Aplica la escala guardada vía ``QT_SCALE_FACTOR`` antes de crear la aplicación.

    Respeta un ``QT_SCALE_FACTOR`` puesto por el usuario; solo lo administra si
    lo puso PrettyCalc (marca ``PRETTYCALC_SCALE_APPLIED``), para que un
    reinicio desde Preferencias tome la escala nueva.
    """
    _theme, scale = load_appearance()
    user_owned = "QT_SCALE_FACTOR" in os.environ and "PRETTYCALC_SCALE_APPLIED" not in os.environ
    if user_owned:
        return scale
    if abs(scale - 1.0) > 1e-6:
        os.environ["QT_SCALE_FACTOR"] = f"{scale:g}"
        os.environ["PRETTYCALC_SCALE_APPLIED"] = "1"
    else:
        os.environ.pop("QT_SCALE_FACTOR", None)
        os.environ.pop("PRETTYCALC_SCALE_APPLIED", None)
    return scale


def run_app():
    """Arranque de la aplicación GUI (misma apariencia en Windows, Linux y macOS)."""
    apply_scale_environment()
    configure_platform_environment()
    configure_high_dpi()
    app = QApplication(sys.argv)
    app.setOrganizationName("PrettyCalc")
    app.setApplicationName("PrettyCalc")
    prepare_application(app)
    app.setWindowIcon(brand_icon())
    palette = get_app_palette()
    if palette is not None:
        app.setPalette(palette)
    app.setStyleSheet(get_global_stylesheet())
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    run_app()
