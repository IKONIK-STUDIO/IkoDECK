from PySide6.QtCore import QRect, Qt, QTimer
from PySide6.QtGui import QColor, QFont, QGuiApplication, QPainter
from PySide6.QtWidgets import QWidget
from config import HIDE_MS, WIDTH, HEIGHT, MARGIN

class VolumeOSD(QWidget):
    def __init__(self):
        super().__init__(
            None,
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.Tool,
        )
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAttribute(Qt.WA_ShowWithoutActivating)
        self.resize(WIDTH, HEIGHT)
        self.level = 0.0
        self.muted = False

        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.hide)

    def show_level(self, level: float, muted: bool = False):
        self.level = max(0.0, min(1.0, level))
        self.muted = muted
        screen = QGuiApplication.primaryScreen().availableGeometry()
        self.move(screen.right() - WIDTH - MARGIN, screen.bottom() - HEIGHT - MARGIN)
        self.show()
        self.update()
        self.timer.start(HIDE_MS)

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        p.setPen(Qt.NoPen)
        p.setBrush(QColor(20, 20, 20, 210))
        p.drawRoundedRect(self.rect(), 14, 14)
        bar_x, bar_top, bar_w = 30, 50, 30
        bar_h = HEIGHT - 100
        p.setBrush(QColor(70, 70, 70))
        p.drawRoundedRect(bar_x, bar_top, bar_w, bar_h, 8, 8)
        fill_h = int(bar_h * self.level)
        p.setBrush(QColor(120, 120, 120) if self.muted else QColor(255, 170, 0))
        p.drawRoundedRect(bar_x, bar_top + bar_h - fill_h, bar_w, fill_h, 8, 8)
        p.setPen(QColor(255, 255, 255))
        font = QFont()
        font.setPointSize(14)
        font.setBold(True)
        p.setFont(font)
        text = "Muted" if self.muted else str(round(self.level *100))
        p.drawText(QRect(0, 0, WIDTH, 40), Qt.AlignCenter, text)

        p.end()

