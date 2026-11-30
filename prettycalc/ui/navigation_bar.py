"""Navegación lateral entre los módulos de PrettyCalc.

Con diez módulos, la barra segmentada superior recortaba los rótulos
(«eterminant», «Ecuacione»). La barra lateral muestra cada módulo con su
marca tipográfica y su nombre completo; en ventanas de portátil se pliega a
un riel con la marca y el rótulo corto debajo (el nombre completo queda en
el tooltip), para dejarle el ancho al contenido.

Los elementos se dibujan con ``QPainter`` y los tokens del tema: así la
marca (en Fira Code) y el nombre (en Inter) conviven en un mismo botón y se
ven idénticos en Windows y en Linux.
"""

from __future__ import annotations

from pathlib import Path
from typing import List, Optional, Sequence, Tuple

try:
    from PySide6.QtWidgets import (
        QApplication,
        QButtonGroup,
        QFrame,
        QGraphicsDropShadowEffect,
        QHBoxLayout,
        QLabel,
        QPushButton,
        QSizePolicy,
        QVBoxLayout,
        QWidget,
    )
    from PySide6.QtCore import QRectF, QSize, Qt, QTimer, Signal
    from PySide6.QtGui import QColor, QFontMetrics, QIcon, QPainter, QPen, QPixmap
    from PySide6.QtSvg import QSvgRenderer
except ImportError:
    QWidget = object  # type: ignore
    QPushButton = object  # type: ignore
    Signal = lambda *args: None  # type: ignore

from prettycalc.ui import motion
from prettycalc.ui.theme import (
    COLOR_BG_BASE,
    COLOR_INTERACTIVE_IDLE,
    COLOR_TEXT_MUTED,
    COLOR_TEXT_PRIMARY,
    FONT_FAMILY_MONO,
    FONT_FAMILY_SANS,
    ui_font,
)


# Marcas tipográficas (no emojis): los emojis se dibujan con Segoe UI Emoji en
# Windows y con Noto Color Emoji en Linux, y se veían distintos en cada sistema.
MODULE_TABS: Sequence[Tuple[str, str]] = (
    ("[A|b]", "Sistemas Lineales"),
    ("A·B", "Álgebra Matricial"),
    ("ℝⁿ", "Vectores en ℝⁿ"),
    ("Ax", "Ecuaciones Matriciales"),
    ("det", "Determinantes"),
    ("LU", "Factorización LU"),
    ("T(v)", "Transformaciones Lineales"),
    ("EV", "Espacios Vectoriales"),
    ("Num", "Métodos Numéricos"),
    ("x⁽ᵏ⁾", "Métodos Iterativos"),
)

#: Rótulos cortos para ventanas angostas (el rótulo completo queda en el tooltip).
SHORT_LABELS: Sequence[str] = ("Sistemas", "Matrices", "Vectores", "Ecuaciones", "Determinantes", "LU", "Transform.", "Espacios", "Numéricos", "Iterativos")

#: Ancho de la barra desplegada y del riel plegado (px).
EXPANDED_WIDTH = 276
COMPACT_WIDTH = 96
#: Ancho del cajón que se despliega sobre el lienzo al pasar el cursor por el riel.
DRAWER_WIDTH = 300
#: Espera antes de abrir o cerrar el cajón (evita parpadeos al cruzar el riel).
DRAWER_OPEN_DELAY_MS = 140
DRAWER_CLOSE_DELAY_MS = 220

_ITEM_HEIGHT = 40
_RAIL_ITEM_HEIGHT = 54
_RAIL_LABEL_PX = 11
_CHIP_W = 40
_CHIP_H = 24
_PAD_X = 10
_GAP = 12
_LABEL_PX = 14
_CHIP_PX = 12


class NavItem(QPushButton):
    """Elemento de la barra lateral: marca en una pastilla + nombre del módulo.

    ``text()`` devuelve el nombre completo (lo usan los lectores de pantalla y
    las pruebas); el dibujo lo hace ``paintEvent`` para combinar dos fuentes.
    """

    def __init__(
        self,
        glyph: str,
        label: str,
        short_label: Optional[str] = None,
        parent: Optional[QWidget] = None,
    ) -> None:
        super().__init__(label, parent)
        self.glyph = glyph
        self.short_label = short_label or label
        self._compact = False
        self._hovered = False
        self._hover_t = 0.0
        self._hover_tween = None
        #: Mientras la barra desliza el indicador, el elemento activo no pinta el suyo.
        self.indicator_external = False
        #: 0 en el riel; 1 con el cajón abierto (el nombre completo a la derecha).
        self._drawer_reveal = 0.0
        self._keyboard_focus = False
        self.setObjectName("navItem")
        self.setCursor(Qt.PointingHandCursor)
        self.setFocusPolicy(Qt.TabFocus)
        self.setFixedHeight(_ITEM_HEIGHT)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.setAttribute(Qt.WA_Hover, True)
        self.setFont(ui_font(_LABEL_PX, weight=500))

    # -- geometría -------------------------------------------------------
    def label_rect(self) -> "QRectF":
        """Zona del nombre: lo que queda a la derecha de la marca."""
        left = _PAD_X + _CHIP_W + _GAP
        return QRectF(left, 0, max(0, self.width() - left - _PAD_X), self.height())

    def visible_label(self) -> str:
        """Rótulo que se dibuja: el nombre completo o, en el riel, el corto."""
        return self.short_label if self._compact else self.text()

    def label_fits(self) -> bool:
        """``True`` si el rótulo visible entra completo (sin elipsis)."""
        if self._compact:
            metrics = QFontMetrics(ui_font(_RAIL_LABEL_PX, weight=500))
            return metrics.horizontalAdvance(self.short_label) <= self.width() - 6
        metrics = QFontMetrics(self.font())
        return metrics.horizontalAdvance(self.text()) <= self.label_rect().width()

    def set_compact(self, compact: bool) -> None:
        self._compact = compact
        self.setFixedHeight(_RAIL_ITEM_HEIGHT if compact else _ITEM_HEIGHT)
        self.update()

    def set_drawer_reveal(self, reveal: float) -> None:
        """Cuánto se ve el nombre completo junto a la marca (el riel no se mueve)."""
        self._drawer_reveal = max(0.0, min(1.0, reveal))
        self.update()

    def drawer_label_fits(self) -> bool:
        """El nombre completo cabe en el cajón abierto."""
        rail = COMPACT_WIDTH - 10
        available = DRAWER_WIDTH - 10 - rail - 12
        return QFontMetrics(self.font()).horizontalAdvance(self.text()) <= available

    def sizeHint(self) -> "QSize":  # noqa: N802
        if self._compact:
            return QSize(COMPACT_WIDTH - 10, _RAIL_ITEM_HEIGHT)
        metrics = QFontMetrics(self.font())
        width = _PAD_X * 2 + _CHIP_W + _GAP + metrics.horizontalAdvance(self.text())
        return QSize(width, _ITEM_HEIGHT)

    def minimumSizeHint(self) -> "QSize":  # noqa: N802
        return QSize(_CHIP_W + 2 * _PAD_X, _ITEM_HEIGHT)

    # -- estados ---------------------------------------------------------
    def _fade_hover(self, target: float) -> None:
        """El tinte de hover entra y sale con un fundido corto (está pintado: es barato)."""
        if self._hover_tween is not None:
            tween, self._hover_tween = self._hover_tween, None
            if motion.is_alive(tween):
                try:
                    tween.finished.disconnect()
                except (RuntimeError, TypeError):
                    pass
                tween.stop()
            motion._forget(tween)
        start = self._hover_t

        def step(t: float) -> None:
            self._hover_t = motion.lerp(start, target, motion.ease(motion.CURVE_ENTER, t))
            self.update()

        def done() -> None:
            self._hover_t = target
            self._hover_tween = None
            self.update()

        self._hover_tween = motion.run(self, motion.ms(motion.FAST), step, done)

    def enterEvent(self, event) -> None:  # noqa: N802
        self._hovered = True
        self._fade_hover(1.0)
        super().enterEvent(event)

    def leaveEvent(self, event) -> None:  # noqa: N802
        self._hovered = False
        self._fade_hover(0.0)
        super().leaveEvent(event)

    def hover_strength(self) -> float:
        return self._hover_t

    def focusInEvent(self, event) -> None:  # noqa: N802
        # El anillo solo aparece al llegar con el teclado, no con el foco
        # inicial de la ventana ni con un clic.
        self._keyboard_focus = event.reason() in (Qt.TabFocusReason, Qt.BacktabFocusReason)
        super().focusInEvent(event)

    def focusOutEvent(self, event) -> None:  # noqa: N802
        self._keyboard_focus = False
        super().focusOutEvent(event)

    def paintEvent(self, _event) -> None:  # noqa: N802
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing, True)
        painter.setRenderHint(QPainter.TextAntialiasing, True)
        rect = QRectF(self.rect()).adjusted(0.5, 0.5, -0.5, -0.5)
        active = self.isChecked()

        if active and not self.indicator_external:
            paint_nav_indicator(painter, rect, self._compact)
        elif not active and (self._hover_t > 0 or self.isDown()):
            strength = 1.0 if self.isDown() else self._hover_t
            painter.setPen(Qt.NoPen)
            painter.setBrush(QColor(rgba_to_qcolor(COLOR_TEXT_PRIMARY, 0.06 * strength)))
            painter.drawRoundedRect(rect, 8, 8)

        if self.hasFocus() and self._keyboard_focus:
            painter.setPen(QPen(QColor(COLOR_TEXT_PRIMARY), 1.5))
            painter.setBrush(Qt.NoBrush)
            painter.drawRoundedRect(rect.adjusted(1, 1, -1, -1), 7, 7)

        rail = COMPACT_WIDTH - 10  # ancho del elemento en el riel
        if self._compact:
            # La marca queda fija en la columna del riel aunque el cajón se abra.
            chip = QRectF((rail - _CHIP_W) / 2, 7, _CHIP_W, _CHIP_H)
        else:
            chip = QRectF(_PAD_X, (self.height() - _CHIP_H) / 2, _CHIP_W, _CHIP_H)
        painter.setPen(Qt.NoPen)
        if active:
            painter.setBrush(QColor(COLOR_INTERACTIVE_IDLE))
        else:
            painter.setBrush(QColor(rgba_to_qcolor(COLOR_INTERACTIVE_IDLE, 0.12)))
        painter.drawRoundedRect(chip, 6, 6)
        painter.setFont(ui_font(_CHIP_PX, mono=True, weight=600))
        painter.setPen(QColor(COLOR_BG_BASE if active else COLOR_INTERACTIVE_IDLE))
        painter.drawText(chip, Qt.AlignCenter, self.glyph)

        painter.setPen(QColor(COLOR_TEXT_PRIMARY if (active or self._hovered) else COLOR_TEXT_MUTED))
        if self._compact:
            reveal = self._drawer_reveal
            if reveal < 1.0:
                font = ui_font(_RAIL_LABEL_PX, weight=600 if active else 500)
                painter.setFont(font)
                painter.setOpacity(1.0 - reveal)
                area = QRectF(2, chip.bottom() + 3, rail - 4, self.height() - chip.bottom() - 6)
                text = QFontMetrics(font).elidedText(self.short_label, Qt.ElideRight, int(area.width()))
                painter.drawText(area, Qt.AlignHCenter | Qt.AlignTop, text)
            if reveal > 0.0:
                painter.setOpacity(reveal)
                painter.setFont(self.font())
                area = QRectF(rail + 2, 0, max(0.0, self.width() - rail - 12), self.height())
                text = QFontMetrics(self.font()).elidedText(self.text(), Qt.ElideRight, int(area.width()))
                painter.drawText(area, Qt.AlignVCenter | Qt.AlignLeft, text)
            painter.setOpacity(1.0)
        else:
            painter.setFont(self.font())
            area = self.label_rect()
            text = QFontMetrics(self.font()).elidedText(self.text(), Qt.ElideRight, int(area.width()))
            painter.drawText(area, Qt.AlignVCenter | Qt.AlignLeft, text)
        painter.end()


def paint_nav_indicator(painter: "QPainter", rect: "QRectF", compact: bool) -> None:
    """Tinte del módulo activo y, en la barra desplegada, su pastilla de acento."""
    painter.save()
    painter.setPen(Qt.NoPen)
    painter.setBrush(QColor(rgba_to_qcolor(COLOR_INTERACTIVE_IDLE, 0.16)))
    painter.drawRoundedRect(rect, 8, 8)
    # Pastilla de acento a la izquierda: dónde estoy, de un vistazo.
    if not compact:
        painter.setBrush(QColor(COLOR_INTERACTIVE_IDLE))
        painter.drawRoundedRect(QRectF(rect.left() - 0.5, rect.top() + 9.5, 3, rect.height() - 19), 1.5, 1.5)
    painter.restore()


def rgba_to_qcolor(hex_color: str, alpha: float) -> "QColor":
    """``QColor`` translúcido a partir de un token (equivalente a ``theme.rgba``)."""
    color = QColor(hex_color)
    color.setAlphaF(max(0.0, min(1.0, alpha)))
    return color


#: Logotipo sin el texto (para iconos y la barra lateral). El logotipo
#: completo, con «Pretty[Calc]», está en ``Docs/logo.svg``.
LOGO_MARK_PATH = Path(__file__).resolve().parent / "assets" / "logo-mark.svg"

_logo_renderer: Optional["QSvgRenderer"] = None


def _renderer() -> "QSvgRenderer":
    global _logo_renderer
    if _logo_renderer is None:
        _logo_renderer = QSvgRenderer(str(LOGO_MARK_PATH))
    return _logo_renderer


def paint_brand_mark(painter: "QPainter", rect: "QRectF") -> None:
    """Dibuja el logotipo en ``rect`` (barra lateral e icono de la ventana)."""
    _renderer().render(painter, rect)


def _element_rect(element: str, rect: "QRectF") -> "QRectF":
    """Dónde cae un elemento del SVG al dibujar el logotipo en ``rect``."""
    renderer = _renderer()
    box = renderer.viewBoxF()
    bounds = renderer.transformForElement(element).mapRect(renderer.boundsOnElement(element))
    sx, sy = rect.width() / box.width(), rect.height() / box.height()
    return QRectF(rect.x() + bounds.x() * sx, rect.y() + bounds.y() * sy, bounds.width() * sx, bounds.height() * sy)


class BrandMark(QWidget):
    """Logotipo de PrettyCalc: la matriz aumentada [A | b] con sus pivotes.

    Al abrir la app, los corchetes se dibujan desde el centro y después
    aparecen las entradas con la diagonal de pivotes (una sola vez). La
    ventana es usable desde el primer instante.
    """

    def __init__(self, size: int = 34, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._size = size
        self._intro_t = 1.0
        self._intro_played = False
        self._intro_tween = None
        self.setFixedSize(size, size)
        self.setAccessibleName("PrettyCalc")

    def play_intro(self) -> bool:
        """Dibuja el logotipo por partes (≤ 600 ms). No se repite."""
        if self._intro_played:
            return False
        self._intro_played = True
        duration = motion.ms(560)
        if duration <= 0 or not _renderer().elementExists("brackets"):
            return False
        self._intro_t = 0.0

        def step(t: float) -> None:
            self._intro_t = t
            self.update()

        def done() -> None:
            self._intro_t = 1.0
            self._intro_tween = None
            self.update()

        self._intro_tween = motion.run(self, duration, step, done)
        return True

    def is_playing_intro(self) -> bool:
        return self._intro_tween is not None

    def paintEvent(self, _event) -> None:  # noqa: N802
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing, True)
        rect = QRectF(0, 0, self._size, self._size)
        if self._intro_t >= 1.0:
            paint_brand_mark(painter, rect)
            painter.end()
            return
        renderer = _renderer()
        renderer.render(painter, "frame", _element_rect("frame", rect))
        # Corchetes: se trazan desde el centro hacia los extremos.
        k = motion.ease(motion.CURVE_MOVE, motion.local(self._intro_t, 0.0, 0.6))
        target = _element_rect("brackets", rect)
        if k > 0:
            painter.save()
            half = target.height() * k / 2 + 1
            painter.setClipRect(QRectF(target.left() - 2, target.center().y() - half, target.width() + 4, 2 * half))
            renderer.render(painter, "brackets", target)
            painter.restore()
        alpha = motion.ease(motion.CURVE_ENTER, motion.local(self._intro_t, 0.45, 0.55))
        if alpha > 0:
            painter.setOpacity(alpha)
            renderer.render(painter, "entries", _element_rect("entries", rect))
            painter.setOpacity(1.0)
        painter.end()


def brand_icon() -> "QIcon":
    """Icono de la ventana y de la barra de tareas: el mismo logotipo, en varios tamaños."""
    icon = QIcon()
    for size in (16, 24, 32, 48, 64, 128, 256):
        pixmap = QPixmap(size, size)
        pixmap.fill(Qt.transparent)
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.Antialiasing, True)
        paint_brand_mark(painter, QRectF(0, 0, size, size))
        painter.end()
        icon.addPixmap(pixmap)
    return icon


def wordmark_html() -> str:
    """«Pretty[Calc]» como en el logotipo: Inter y, entre corchetes, Fira Code."""
    return (
        f"<span style='font-family:{FONT_FAMILY_SANS}; font-weight:600; color:{COLOR_TEXT_PRIMARY};'>Pretty</span>"
        f"<span style='font-family:{FONT_FAMILY_MONO}; font-weight:700; color:{COLOR_INTERACTIVE_IDLE};'>[Calc]</span>"
    )


class ModularNavigationBar(QFrame):
    """Barra lateral de módulos. Emite ``module_changed(int)`` al conmutar.

    Incluye la marca de la aplicación arriba y un pie con herramientas
    (``add_footer_item``). ``set_compact(True)`` la pliega a un riel.
    """

    module_changed = Signal(int)

    def __init__(
        self,
        parent: Optional[QWidget] = None,
        tabs: Sequence[Tuple[str, str]] = MODULE_TABS,
    ) -> None:
        super().__init__(parent)
        self.setObjectName("sideNav")
        self.setAttribute(Qt.WA_StyledBackground, True)
        self._buttons: List[NavItem] = []
        self._footer_items: List[NavItem] = []
        self._compact = False
        self._group = QButtonGroup(self)
        self._group.setExclusive(True)
        self._setup_ui(tabs)
        self._group.idClicked.connect(self._on_id_clicked)
        self.setFixedWidth(EXPANDED_WIDTH)
        self._drawer_open = False
        self._drawer_t = 0.0
        self._drawer_tween = None
        self._drawer_timer = QTimer(self)
        self._drawer_timer.setSingleShot(True)
        self._drawer_timer.timeout.connect(self._apply_drawer_intent)
        self._drawer_intent = False
        self._shown_index = 0
        self._slide_from: Optional[QRectF] = None
        self._slide_item: Optional[NavItem] = None
        self._slide_t = 1.0
        self._slide_tween = None

    def _setup_ui(self, tabs: Sequence[Tuple[str, str]]) -> None:
        self._layout = QVBoxLayout(self)
        self._layout.setContentsMargins(8, 18, 8, 12)
        self._layout.setSpacing(2)

        brand = QWidget()
        brand_row = QHBoxLayout(brand)
        brand_row.setContentsMargins(10, 0, 6, 0)
        brand_row.setSpacing(12)
        self.brand_mark = BrandMark(40)
        brand_row.addWidget(self.brand_mark, 0, Qt.AlignVCenter)
        self._brand_text = QWidget()
        text_box = QVBoxLayout(self._brand_text)
        text_box.setContentsMargins(0, 0, 0, 0)
        text_box.setSpacing(0)
        self.title_label = QLabel(wordmark_html())
        self.title_label.setObjectName("appTitle")
        self.title_label.setTextFormat(Qt.RichText)
        self.title_label.setAccessibleName("PrettyCalc")
        self.title_label.setStyleSheet("font-size: 19px; letter-spacing: -0.01em; background: transparent;")
        caption = QLabel("Álgebra lineal")
        caption.setStyleSheet(f"font-size: 12px; color: {COLOR_TEXT_MUTED};")
        text_box.addWidget(self.title_label)
        text_box.addWidget(caption)
        brand_row.addWidget(self._brand_text, 1, Qt.AlignVCenter)
        self._brand_row = brand_row
        self._layout.addWidget(brand)
        self._layout.addSpacing(22)

        self._section_caption = QLabel("MÓDULOS")
        self._section_caption.setObjectName("sideNavCaption")
        self._section_caption.setStyleSheet(
            f"font-size: 11px; font-weight: 600; letter-spacing: 0.12em; "
            f"color: {COLOR_TEXT_MUTED}; padding: 0 0 6px 12px;"
        )
        self._layout.addWidget(self._section_caption)

        for index, (glyph, label) in enumerate(tabs):
            short = SHORT_LABELS[index] if index < len(SHORT_LABELS) else label
            btn = NavItem(glyph, label, short)
            shortcut_digit = (index + 1) % 10
            btn.setToolTip(f"{label}  (Ctrl+{shortcut_digit})")
            btn.setAccessibleName(label)
            btn.setCheckable(True)
            self._group.addButton(btn, index)
            self._buttons.append(btn)
            self._layout.addWidget(btn)

        self._layout.addStretch(1)
        self._footer_rule = QFrame()
        self._footer_rule.setObjectName("sideNavRule")
        self._footer_rule.setFixedHeight(1)
        self._layout.addWidget(self._footer_rule)
        self._layout.addSpacing(8)

        if self._buttons:
            self._buttons[0].setChecked(True)

    def add_footer_item(self, glyph: str, label: str, short_label: Optional[str] = None) -> NavItem:
        """Agrega una herramienta al pie (atajos, apariencia…) y la devuelve."""
        item = NavItem(glyph, label, short_label)
        item.setAccessibleName(label)
        item.set_compact(self._compact)
        self._footer_items.append(item)
        self._layout.addWidget(item)
        return item

    def _on_id_clicked(self, index: int) -> None:
        # Primero el cambio de módulo (que lleva lo anterior a su final), después el deslizamiento.
        self.module_changed.emit(index)
        self._slide_to(index)

    # -- indicador deslizante ------------------------------------------------
    def _item_rect(self, item: QWidget) -> QRectF:
        return QRectF(item.geometry()).adjusted(0.5, 0.5, -0.5, -0.5)

    def _end_slide(self) -> None:
        tween, self._slide_tween = self._slide_tween, None
        if tween is not None and motion.is_alive(tween):
            try:
                tween.finished.disconnect()
            except (RuntimeError, TypeError):
                pass
            tween.stop()
        motion._forget(tween)
        if self._slide_item is not None and motion.is_alive(self._slide_item):
            self._slide_item.indicator_external = False
            self._slide_item.update()
        self._slide_item = None
        self._slide_from = None
        self._slide_t = 1.0
        self.update()

    def _slide_to(self, index: int) -> None:
        """Un solo indicador se desliza del módulo anterior al nuevo (clic o Ctrl+número)."""
        previous = self._shown_index
        self._shown_index = index
        from_rect = None
        if self._slide_tween is not None and self._slide_from is not None and self._slide_item is not None:
            # Interrumpido: parte de donde está ahora, sin encolar.
            k = motion.ease(motion.CURVE_MOVE, self._slide_t)
            from_rect = motion.lerp_rect(self._slide_from, self._item_rect(self._slide_item), k)
        self._end_slide()
        if not (0 <= previous < len(self._buttons)) or previous == index or not 0 <= index < len(self._buttons):
            return
        duration = motion.ms(motion.BASE)
        if duration <= 0 or not self.isVisible():
            return
        item = self._buttons[index]
        self._slide_from = from_rect or self._item_rect(self._buttons[previous])
        self._slide_item = item
        item.indicator_external = True
        item.update()
        self._slide_t = 0.0

        def step(t: float) -> None:
            self._slide_t = t
            self.update()

        def done() -> None:
            self._slide_tween = None
            self._end_slide()

        self._slide_tween = motion.run(self, duration, step, done)

    def is_sliding(self) -> bool:
        return self._slide_tween is not None

    def paintEvent(self, event) -> None:  # noqa: N802
        super().paintEvent(event)
        if self._slide_item is None or self._slide_from is None:
            return
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing, True)
        k = motion.ease(motion.CURVE_MOVE, self._slide_t)
        rect = motion.lerp_rect(self._slide_from, self._item_rect(self._slide_item), k)
        paint_nav_indicator(painter, rect, self._compact)
        painter.end()

    def current_index(self) -> int:
        return self._group.checkedId()

    def set_current_index(self, index: int, emit: bool = True) -> None:
        """Selecciona el módulo `index` (0-based)."""
        if index < 0 or index >= len(self._buttons):
            return
        if self._buttons[index].isChecked() and not emit:
            return
        self._buttons[index].setChecked(True)
        if emit:
            self.module_changed.emit(index)
        self._slide_to(index)

    def is_compact(self) -> bool:
        return self._compact

    def set_compact(self, compact: bool) -> None:
        """Riel con rótulos cortos cuando el ancho no alcanza: nunca un rótulo recortado."""
        if compact == self._compact:
            return
        self._compact = compact
        self._end_slide()
        self._brand_text.setVisible(not compact)
        self._section_caption.setVisible(not compact)
        self._brand_row.setContentsMargins(0 if compact else 10, 0, 0 if compact else 6, 0)
        self._brand_row.setAlignment(self.brand_mark, Qt.AlignCenter if compact else Qt.AlignVCenter)
        side = 5 if compact else 8
        self._layout.setContentsMargins(side, 18, side, 12)
        for item in self._buttons + self._footer_items:
            item.set_compact(compact)
        self.setFixedWidth(COMPACT_WIDTH if compact else EXPANDED_WIDTH)

    # -- cajón sobre el riel ----------------------------------------------------
    def use_drawer(self) -> None:
        """Riel de iconos fijo; el nombre de cada módulo aparece en un cajón al pasar el cursor.

        El cajón se superpone al lienzo (no empuja el contenido) y la marca de
        cada módulo no se mueve al abrirse: solo aparece su nombre a la derecha.
        Con el teclado (Tab) se abre igual y se cierra al salir del riel.
        """
        self.set_compact(True)
        self._brand_row.setAlignment(self.brand_mark, Qt.AlignLeft | Qt.AlignVCenter)
        rail_left = (COMPACT_WIDTH - 10 - self.brand_mark.width()) // 2
        self._brand_row.setContentsMargins(rail_left, 0, 6, 0)
        app = QApplication.instance()
        if app is not None:
            app.focusChanged.connect(self._on_focus_changed)

    def is_drawer_open(self) -> bool:
        return self._drawer_open

    def drawer_progress(self) -> float:
        return self._drawer_t

    def open_drawer(self) -> None:
        self._set_drawer(True)

    def close_drawer(self) -> None:
        self._set_drawer(False)

    def enterEvent(self, event) -> None:  # noqa: N802
        self._request_drawer(True)
        super().enterEvent(event)

    def leaveEvent(self, event) -> None:  # noqa: N802
        # Solo el foco que llegó con el teclado mantiene el cajón abierto; el
        # foco inicial de la ventana o el de un clic, no.
        if not self._keyboard_focus_inside():
            self._request_drawer(False)
        super().leaveEvent(event)

    def keyPressEvent(self, event) -> None:  # noqa: N802
        if event.key() == Qt.Key_Escape and self._drawer_open:
            self.close_drawer()
            event.accept()
            return
        super().keyPressEvent(event)

    def _keyboard_focus_inside(self) -> bool:
        focus = QApplication.focusWidget()
        inside = focus is not None and (focus is self or self.isAncestorOf(focus))
        return inside and bool(getattr(focus, "_keyboard_focus", False))

    def _on_focus_changed(self, _old, new) -> None:
        if not motion.is_alive(self) or not self._compact:
            return
        inside = new is not None and (new is self or self.isAncestorOf(new))
        if inside and getattr(new, "_keyboard_focus", False):
            self._request_drawer(True, delay=0)
        elif not inside and not self.underMouse():
            self._request_drawer(False, delay=0)

    def _request_drawer(self, open_: bool, delay: Optional[int] = None) -> None:
        """Intención de abrir o cerrar, con una espera corta para no parpadear."""
        self._drawer_intent = open_
        if delay is None:
            delay = DRAWER_OPEN_DELAY_MS if open_ else DRAWER_CLOSE_DELAY_MS
        if delay <= 0:
            self._drawer_timer.stop()
            self._apply_drawer_intent()
        else:
            self._drawer_timer.start(delay)

    def _apply_drawer_intent(self) -> None:
        self._set_drawer(self._drawer_intent)

    def _set_drawer(self, open_: bool) -> None:
        if open_ == self._drawer_open:
            return
        self._drawer_open = open_
        if not open_:
            self._brand_text.setVisible(False)
        if open_:
            self.raise_()
            # Sombra solo mientras el cajón está sobre el lienzo; el riel en reposo no la lleva.
            if self.graphicsEffect() is None:
                shadow = QGraphicsDropShadowEffect(self)
                shadow.setBlurRadius(28)
                shadow.setOffset(6, 0)
                shadow.setColor(QColor(0, 0, 0, 110))
                self.setGraphicsEffect(shadow)
        start = self._drawer_t
        target = 1.0 if open_ else 0.0
        if self._drawer_tween is not None:
            tween, self._drawer_tween = self._drawer_tween, None
            if motion.is_alive(tween):
                try:
                    tween.finished.disconnect()
                except (RuntimeError, TypeError):
                    pass
                tween.stop()
            motion._forget(tween)

        def step(t: float) -> None:
            curve = motion.CURVE_ENTER if open_ else motion.CURVE_EXIT
            self._apply_drawer_progress(motion.lerp(start, target, motion.ease(curve, t)))

        def done() -> None:
            self._drawer_tween = None
            self._apply_drawer_progress(target)
            if not self._drawer_open and self.graphicsEffect() is not None:
                self.setGraphicsEffect(None)

        duration = motion.ms(motion.BASE if open_ else motion.FAST)
        self._drawer_tween = motion.run(self, duration, step, done)

    def _apply_drawer_progress(self, t: float) -> None:
        self._drawer_t = t
        self.setFixedWidth(int(round(motion.lerp(COMPACT_WIDTH, DRAWER_WIDTH, t))))
        # El nombre de la app aparece cuando ya hay espacio para él (nunca recortado).
        self._brand_text.setVisible(self._drawer_open and t >= 0.85)
        for item in self._buttons + self._footer_items:
            item.set_drawer_reveal(t)
        self._end_slide()

    @property
    def buttons(self) -> List[QPushButton]:
        return list(self._buttons)

    @property
    def footer_items(self) -> List[QPushButton]:
        return list(self._footer_items)
