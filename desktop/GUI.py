import os
import subprocess
import sys
from pathlib import Path

import serial
from serial.tools import list_ports
from PIL import Image
from PySide6.QtCore import QSize, QThread, QTimer, Qt, Signal
from PySide6.QtGui import QColor, QFont, QIcon, QPainter, QPen, QPixmap
from PySide6.QtWidgets import (
    QApplication, QButtonGroup, QComboBox, QDialog, QFileDialog, QFrame,
    QGridLayout, QHBoxLayout, QLabel, QLineEdit, QListWidget, QMainWindow,
    QMessageBox, QPlainTextEdit, QPushButton, QStackedWidget, QToolButton,
    QVBoxLayout, QWidget,
)

from config import BAUD, POLL_MS, IDLE_TIMEOUT, UPDATE_TIMEOUT, KEYS, IMAGES_DIR
from core.picture_upload import upload_picture, load_key_size, ALLOWED_EXTENSION
from core.serial_io import update_picture
from core.terminal_dump import dump_to_file
from core.auto_find_deck import find_deck
from core.key_press import parse_key_press
from core.key_bindings import parse_connect, load_bindings, save_bindings
from core.encoder import parse_encoder
from core.volume import change_volume, toggle_mute, get_volume
from core.volume_osd import VolumeOSD


# ---------- Brand ----------

BRAND_BLUE = "#00A3E8"
WHITE = "#FFFFFF"
BLACK = "#000000"

ASSETS = Path(__file__).resolve().parent / "assets"
LOGO_PATH = ASSETS / "iko the engineer logo.png"
PFP_PATH = ASSETS / "iko the engineer pfp.png"
DECK_ICON_PATH = ASSETS / "ikodeck-icon-small.png"

STYLE = f"""
QWidget {{
    background-color: {BRAND_BLUE};
    color: {WHITE};
    font-family: Arial;
    font-size: 15px;
}}
QLabel#title {{
    font-family: 'Comic Sans MS';
    font-size: 30px;
    font-weight: bold;
}}
QLabel#deckbox {{
    font-family: 'Comic Sans MS';
    font-size: 22px;
    font-weight: bold;
    border: 2px solid {WHITE};
    padding: 10px 16px;
}}
QLabel#box {{
    border: 1px solid {WHITE};
    padding: 8px;
}}
QFrame#panel {{
    border: 1px solid {WHITE};
}}
QLabel#preview {{
    border: 1px solid {WHITE};
}}
QPushButton, QToolButton {{
    background-color: transparent;
    color: {WHITE};
    border: 2px solid {WHITE};
    padding: 6px 12px;
}}
QPushButton:hover, QToolButton:hover {{
    background-color: rgba(255, 255, 255, 40);
}}
QPushButton:pressed, QToolButton:pressed {{
    background-color: rgba(0, 0, 0, 60);
}}
QPushButton:focus, QToolButton:focus {{
    border: 3px solid {BLACK};
}}
QPushButton:disabled, QToolButton:disabled {{
    color: rgba(255, 255, 255, 110);
    border: 2px solid rgba(255, 255, 255, 110);
}}
QPushButton#nav {{
    text-align: left;
    padding: 10px 14px;
}}
QPushButton#nav:checked {{
    border: 3px solid {WHITE};
    font-weight: bold;
}}
QComboBox, QLineEdit, QListWidget, QPlainTextEdit {{
    background-color: {BRAND_BLUE};
    border: 1px solid {WHITE};
    padding: 4px;
}}
QComboBox QAbstractItemView {{
    background-color: {BRAND_BLUE};
    color: {WHITE};
    border: 1px solid {WHITE};
    selection-background-color: {WHITE};
    selection-color: {BRAND_BLUE};
}}
QListWidget::item:selected {{
    background-color: {WHITE};
    color: {BRAND_BLUE};
}}
QPlainTextEdit#terminal {{
    font-family: Consolas;
    font-size: 14px;
}}
QDialog, QMessageBox {{
    background-color: {BRAND_BLUE};
}}
"""


def image_filter() -> str:
    patterns = " ".join(f"*{ext}" for ext in sorted(ALLOWED_EXTENSION))
    return f"Supported images ({patterns})"


# ---------- Button actions (used when a key has no binding) ----------

def action_1():
    subprocess.Popen(["notepad.exe"])


def action_2():
    print("Button 2 works")


ACTIONS = {
    1: action_1,
    2: action_2,
}


# ---------- Background workers ----------

class FindWorker(QThread):
    found = Signal(object)

    def run(self):
        self.found.emit(find_deck())


class UpdateWorker(QThread):
    succeeded = Signal()
    failed = Signal(str)
    line = Signal(str)

    def __init__(self, ser: serial.Serial, paths: list[Path]):
        super().__init__()
        self.ser = ser
        self.paths = paths

    def run(self):
        try:
            update_picture(self.ser, self.paths, log=self.line.emit)
            self.succeeded.emit()
        except Exception as e:
            self.failed.emit(f"{type(e).__name__}: {e}")


# ---------- Widgets ----------

class EncoderDial(QWidget):
    """Circle that shows the value an encoder is sending, as in the design."""

    def __init__(self, text: str):
        super().__init__()
        self.setFixedSize(150, 150)
        self.text = text

    def set_text(self, text: str):
        self.text = text
        self.update()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        pen = QPen(QColor(WHITE))
        pen.setWidth(2)
        p.setPen(pen)
        p.setBrush(Qt.NoBrush)
        p.drawEllipse(2, 2, self.width() - 4, self.height() - 4)

        font = QFont("Arial", 22)
        font.setBold(True)
        p.setFont(font)
        p.drawText(self.rect(), Qt.AlignCenter, self.text)
        p.end()


# ---------- Main window ----------

class DebugWindow(QMainWindow):
    TITLES = ["Setup", "Keys", "Debug"]

    def __init__(self):
        super().__init__()
        self.setWindowTitle("IkoDECK")
        if PFP_PATH.is_file():
            self.setWindowIcon(QIcon(str(PFP_PATH)))
        self.resize(1000, 700)
        self.setStyleSheet(STYLE)

        # State
        self.ser = None
        self.worker = None
        self.scanner = None
        self.pictures = [None] * KEYS
        self.bindings = load_bindings() or {}
        self.encoder_last = {}
        self.osd = VolumeOSD()  # keep a reference so the window stays alive

        # Serial polling timer
        self.timer = QTimer(self)
        self.timer.setInterval(POLL_MS)
        self.timer.timeout.connect(self.poll_serial)

        # ----- Header: character, deck icon, current page title -----
        logo = QLabel()
        logo_file = LOGO_PATH if LOGO_PATH.is_file() else PFP_PATH
        if logo_file.is_file():
            logo.setPixmap(QPixmap(str(logo_file)).scaledToHeight(96, Qt.SmoothTransformation))
        else:
            logo.setText("Iko")

        deck_logo = QLabel()
        deck_logo.setObjectName("deckbox")
        if DECK_ICON_PATH.is_file():
            deck_logo.setPixmap(QPixmap(str(DECK_ICON_PATH)).scaledToHeight(96, Qt.SmoothTransformation))
        else:
            deck_logo.setText("IkoDECK")

        self.title = QLabel("Setup")
        self.title.setObjectName("title")

        header = QHBoxLayout()
        header.addWidget(logo)
        header.addWidget(deck_logo)
        header.addStretch(1)
        header.addWidget(self.title)

        # ----- Pages -----
        self.stack = QStackedWidget()
        self.stack.addWidget(self._setup_page())
        self.stack.addWidget(self._keys_page())
        self.stack.addWidget(self._debug_page())

        # ----- Left navigation -----
        nav_col = QVBoxLayout()
        self.nav_buttons: list[QPushButton] = []
        group = QButtonGroup(self)
        for i, name in enumerate(self.TITLES):
            btn = QPushButton(name)
            btn.setObjectName("nav")
            btn.setCheckable(True)
            btn.clicked.connect(lambda checked=False, k=i: self.show_page(k))
            group.addButton(btn)
            self.nav_buttons.append(btn)
            nav_col.addWidget(btn)
        nav_col.addStretch(1)

        body = QHBoxLayout()
        body.addLayout(nav_col)
        body.addWidget(self.stack, 1)

        root = QVBoxLayout()
        root.addLayout(header)
        root.addLayout(body, 1)

        central = QWidget()
        central.setLayout(root)
        self.setCentralWidget(central)

        # ----- Initial state -----
        self.show_page(0)
        self.refresh_ports()
        for n in range(1, KEYS + 1):
            self.refresh_key_title(n)
        self.update_send_button()

        for key, path in sorted(self.bindings.items()):
            self.log_line(f"Loaded binding: key {key} -> {path}")

        try:
            self.dial1.set_text(f"{round(get_volume() * 100)}%")
        except Exception:
            pass

    # ----- Page builders -----

    def _setup_page(self) -> QWidget:
        page = QFrame()
        page.setObjectName("panel")
        layout = QVBoxLayout(page)

        row = QHBoxLayout()
        self.auto_find_btn = QPushButton("Auto find")
        self.status_label = QLabel("Not connected")
        self.status_label.setObjectName("box")
        self.connect_btn = QPushButton("Connect")
        row.addWidget(self.auto_find_btn)
        row.addWidget(self.status_label, 1)
        row.addWidget(self.connect_btn)

        self.port_box = QComboBox()
        self.port_list = QListWidget()
        self.port_list.itemClicked.connect(lambda item: self.select_port(item.text()))
        refresh_btn = QPushButton("Refresh ports")

        layout.addLayout(row)
        layout.addWidget(QLabel("Manual ports"))
        layout.addWidget(self.port_box)
        layout.addWidget(self.port_list, 1)
        layout.addWidget(refresh_btn, alignment=Qt.AlignLeft)

        self.auto_find_btn.clicked.connect(self.start_scan)
        self.connect_btn.clicked.connect(self.toggle_connection)
        refresh_btn.clicked.connect(self.refresh_ports)
        return page

    def _keys_page(self) -> QWidget:
        page = QFrame()
        page.setObjectName("panel")
        layout = QVBoxLayout(page)

        grid = QGridLayout()
        self.key_buttons: list[QToolButton] = []
        self.key_app_labels: list[QLabel] = []
        self.key_app_buttons: list[QPushButton] = []
        for n in range(1, KEYS + 1):
            btn = QToolButton()
            btn.setToolButtonStyle(Qt.ToolButtonTextUnderIcon)
            btn.setIconSize(QSize(96, 96))
            btn.setMinimumSize(190, 170)
            btn.clicked.connect(lambda checked=False, k=n: self.open_picture_dialog(k))
            self.key_buttons.append(btn)

            app_btn = QPushButton("Choose app")
            app_btn.clicked.connect(lambda checked=False, k=n: self.choose_key_app(k))
            app_label = QLabel()
            app_label.setWordWrap(True)
            app_label.setAlignment(Qt.AlignCenter)
            self.key_app_labels.append(app_label)
            self.key_app_buttons.append(app_btn)
            tile = QWidget()
            tile_layout = QVBoxLayout(tile)
            tile_layout.setContentsMargins(0, 0, 0, 0)
            tile_layout.addWidget(btn)
            tile_layout.addWidget(app_label)
            tile_layout.addWidget(app_btn)

            row, col = divmod(n - 1, 3)
            grid.addWidget(tile, row, col)

        self.dial1 = EncoderDial("--%")
        self.dial2 = EncoderDial("--%")
        grid.addWidget(self.dial1, 0, 3, alignment=Qt.AlignCenter)
        grid.addWidget(self.dial2, 1, 3, alignment=Qt.AlignCenter)
        layout.addLayout(grid, 1)

        bottom = QHBoxLayout()
        self.key_label = QLabel("Last key: -")
        self.send_btn = QPushButton("Send to deck")
        self.send_btn.clicked.connect(self.send_pictures)
        bottom.addWidget(self.key_label, 1)
        bottom.addWidget(self.send_btn)
        layout.addLayout(bottom)
        return page

    def _debug_page(self) -> QWidget:
        page = QFrame()
        page.setObjectName("panel")
        layout = QVBoxLayout(page)

        row = QHBoxLayout()
        self.raw_input = QLineEdit()
        self.raw_input.setPlaceholderText("Command, e.g. KEY_PRESS_1 or connect_KEY_PRESS_4->C:\\path\\app.exe")
        raw_btn = QPushButton("Send raw")
        row.addWidget(self.raw_input, 1)
        row.addWidget(raw_btn)

        self.log = QPlainTextEdit()
        self.log.setObjectName("terminal")
        self.log.setReadOnly(True)
        self.log.setMaximumBlockCount(5000)

        bottom = QHBoxLayout()
        save_btn = QPushButton("Save log")
        clear_btn = QPushButton("Clear terminal")
        bottom.addStretch(1)
        bottom.addWidget(save_btn)
        bottom.addWidget(clear_btn)

        layout.addLayout(row)
        layout.addWidget(self.log, 1)
        layout.addLayout(bottom)

        raw_btn.clicked.connect(self.send_raw)
        self.raw_input.returnPressed.connect(self.send_raw)
        save_btn.clicked.connect(self.save_log)
        clear_btn.clicked.connect(self.log.clear)
        return page

    # ----- Navigation and logging -----

    def show_page(self, index: int):
        self.stack.setCurrentIndex(index)
        self.title.setText(self.TITLES[index])
        self.nav_buttons[index].setChecked(True)

    def log_line(self, text: str):
        self.log.appendPlainText(text)

    # ----- Ports and connection -----

    def refresh_ports(self):
        current = self.port_box.currentText()
        self.port_box.clear()
        self.port_list.clear()
        for info in list_ports.comports():
            self.port_box.addItem(info.device)
            self.port_list.addItem(info.device)
        idx = self.port_box.findText(current)
        if idx >= 0:
            self.port_box.setCurrentIndex(idx)

    def select_port(self, name: str):
        idx = self.port_box.findText(name)
        if idx >= 0:
            self.port_box.setCurrentIndex(idx)

    def toggle_connection(self):
        if self.ser:
            self.disconnect_port()
        else:
            self.connect_manual()

    def connect_manual(self):
        port = self.port_box.currentText()
        if not port:
            QMessageBox.warning(self, "No port", "Choose a port from the list first.")
            return
        try:
            self.ser = serial.Serial(port, BAUD, timeout=IDLE_TIMEOUT)
        except serial.SerialException as e:
            QMessageBox.critical(self, "Connection failed", str(e))
            return
        self.finish_connect(port)

    def start_scan(self):
        if self.ser:
            self.log_line("Already connected")
            return
        self.log_line("Scanning for IkoDECK (this can take a few seconds)...")
        self.auto_find_btn.setEnabled(False)
        self.connect_btn.setEnabled(False)
        self.scanner = FindWorker()
        self.scanner.found.connect(self.on_scan_done)
        self.scanner.start()

    def on_scan_done(self, ser):
        self.auto_find_btn.setEnabled(True)
        self.connect_btn.setEnabled(True)
        if ser is None:
            self.log_line("No IkoDECK found")
            QMessageBox.warning(self, "Not found", "No IkoDECK found. Check the cable and drivers.")
            return
        self.ser = ser
        self.finish_connect(ser.port)

    def finish_connect(self, port):
        self.ser.timeout = IDLE_TIMEOUT
        self.encoder_last.clear()
        self.status_label.setText(f"Connected: {port}")
        self.connect_btn.setText("Disconnect")
        self.log_line(f"Connected to {port} at {BAUD} baud")
        self.timer.start()
        self.update_send_button()

    def disconnect_port(self):
        if self.worker is not None:
            self.log_line("Cannot disconnect while an update is running")
            return
        self.timer.stop()
        if self.ser:
            self.ser.close()
            self.ser = None
        self.status_label.setText("Not connected")
        self.connect_btn.setText("Connect")
        self.log_line("Disconnected")
        self.update_send_button()

    # ----- Keys and pictures -----

    def choose_key_app(self, n: int):
        path, _ = QFileDialog.getOpenFileName(
            self,
            f"Application for key {n}",
            "",
            "Applications (*.exe);;All files (*)",
        )
        if not path:
            return

        self.bindings[n] = path
        save_bindings(self.bindings)
        self.refresh_key_title(n)
        self.log_line(f"Bound key {n} -> {path}")

    def refresh_key_title(self, n: int):
        btn = self.key_buttons[n - 1]
        path = self.pictures[n - 1]

        if path and Path(path).is_file():
            btn.setIcon(QIcon(str(path)))
        else:
            btn.setIcon(QIcon())

        if n in self.bindings:
            name = Path(self.bindings[n]).stem
        elif n in ACTIONS:
            name = "Default"
        else:
            name = "No action"

        btn.setText(f"Key {n}")
        self.key_app_labels[n - 1].setText(f"App: {name}")
        self.key_app_buttons[n - 1].setText("Change app" if n in self.bindings else "Choose app")

    def open_picture_dialog(self, n: int):
        dlg = QDialog(self)
        dlg.setWindowTitle(f"Key {n} picture")
        layout = QVBoxLayout(dlg)

        preview = QLabel()
        preview.setObjectName("preview")
        preview.setFixedSize(131, 131)
        preview.setAlignment(Qt.AlignCenter)
        layout.addWidget(preview, alignment=Qt.AlignCenter)
        layout.addWidget(QLabel("Shown at deck size (131 x 131 px)"), alignment=Qt.AlignCenter)

        row = QHBoxLayout()
        change_btn = QPushButton("Change")
        delete_btn = QPushButton("Delete")
        close_btn = QPushButton("Close")
        row.addWidget(change_btn)
        row.addWidget(delete_btn)
        row.addWidget(close_btn)
        layout.addLayout(row)

        def show_preview():
            path = self.pictures[n - 1]
            if path and Path(path).is_file():
                preview.setPixmap(QPixmap(str(path)))
            else:
                preview.clear()
                preview.setText("No picture")

        def change():
            file, _ = QFileDialog.getOpenFileName(dlg, f"Picture for key {n}", "", image_filter())
            if not file:
                return
            try:
                self.pictures[n - 1] = str(upload_picture(file))
            except Exception as e:
                QMessageBox.critical(dlg, "Picture error", f"{type(e).__name__}: {e}")
                return
            self.log_line(f"Key {n} picture set: {Path(file).name}")
            self.refresh_key_title(n)
            show_preview()
            self.update_send_button()

        def delete():
            self.pictures[n - 1] = None
            self.log_line(f"Key {n} picture removed")
            self.refresh_key_title(n)
            show_preview()
            self.update_send_button()

        change_btn.clicked.connect(change)
        delete_btn.clicked.connect(delete)
        close_btn.clicked.connect(dlg.accept)
        show_preview()
        dlg.exec()

    def blank_picture(self) -> Path:
        """A black key image, used for keys that have no picture."""
        IMAGES_DIR.mkdir(parents=True, exist_ok=True)
        path = IMAGES_DIR / "blank.png"
        if not path.is_file():
            Image.new("RGB", load_key_size(), (0, 0, 0)).save(path, "PNG")
        return path

    def update_send_button(self):
        ready = self.ser is not None and self.worker is None
        self.send_btn.setEnabled(ready)

    def send_pictures(self):
        if self.ser is None or self.worker is not None:
            return

        paths: list[Path] = []
        for n, stored in enumerate(self.pictures, start=1):
            if stored and Path(stored).is_file():
                paths.append(Path(stored))
            else:
                self.log_line(f"Key {n} has no picture, sending black")
                paths.append(self.blank_picture())

        self.timer.stop()
        self.ser.timeout = UPDATE_TIMEOUT
        self.log_line("TX: STREAM_DECK_UPDATE + 6 pictures")

        self.worker = UpdateWorker(self.ser, paths)
        self.worker.line.connect(self.log_line)
        self.worker.succeeded.connect(lambda: self.log_line("Update finished"))
        self.worker.failed.connect(lambda msg: self.log_line(f"ERROR: {msg}"))
        self.worker.finished.connect(self.on_worker_finished)
        self.update_send_button()
        self.worker.start()

    def on_worker_finished(self):
        self.worker = None
        if self.ser:
            self.ser.timeout = IDLE_TIMEOUT
            self.timer.start()
        self.update_send_button()

    # ----- Commands -----

    def send_raw(self):
        text = self.raw_input.text().strip()
        if not text:
            return

        # connect_KEY_PRESS_n->path binds a program to a key
        if text.lower().startswith("connect_key_press_"):
            self.connect_key(text)
            self.raw_input.clear()
            return

        # KEY_PRESS_n runs the key locally, like a real press
        key = parse_key_press(text)
        if key is not None:
            self.log_line(f"CMD: {text}")
            self.handle_key_press(key, "command")
            self.raw_input.clear()
            return

        # Anything else goes to the deck as a raw line
        if not self.ser:
            self.log_line("Not connected")
            return
        self.ser.write((text + "\n").encode("ascii", errors="replace"))
        self.log_line(f"TX: {text}")
        self.raw_input.clear()

    def connect_key(self, text: str):
        parsed = parse_connect(text)
        if parsed is None:
            self.log_line("Bad format. Use: connect_KEY_PRESS_4->C:\\path\\program.exe")
            return
        key, path = parsed
        if not 1 <= key <= KEYS:
            self.log_line(f"Key must be between 1 and {KEYS}")
            return
        if not os.path.exists(path):
            self.log_line(f"File not found: {path}")
            return
        self.bindings[key] = path
        save_bindings(self.bindings)
        self.refresh_key_title(key)
        self.log_line(f"Bound key {key} -> {path}")

    # ----- Serial input -----

    def poll_serial(self):
        if not self.ser:
            return
        try:
            while self.ser.in_waiting:
                line = self.ser.readline().decode("ascii", errors="replace").strip()
                if not line:
                    continue
                self.log_line(f"RX: {line}")
                if self.handle_encoder(line):
                    continue
                key = parse_key_press(line)
                if key is not None:
                    self.handle_key_press(key, "real")
        except serial.SerialException as e:
            self.log_line(f"Serial error: {e}")
            self.disconnect_port()

    def handle_key_press(self, key: int, source: str):
        self.key_label.setText(f"Last key: {key}")
        self.log_line(f"KEY {key} pressed ({source})")

        try:
            if key in self.bindings:          # user binding first
                os.startfile(self.bindings[key])
            elif key in ACTIONS:              # default action
                ACTIONS[key]()
            else:
                self.log_line(f"No action set for key {key}")
        except Exception as e:
            self.log_line(f"Action {key} failed: {type(e).__name__}: {e}")

    def handle_encoder(self, line: str) -> bool:
        """Handles POT_n messages. Returns True if the line was an encoder message."""
        parsed = parse_encoder(line)
        if parsed is None:
            return False

        kind, n, position = parsed
        try:
            if kind == "press":
                self.log_line(f"ENCODER {n} button pressed")
                if n == 1:                       # encoder 1 mutes/unmutes
                    muted = toggle_mute()
                    self.log_line(f"Output {'muted' if muted else 'unmuted'}")
                    self.dial1.set_text("Muted" if muted else f"{round(get_volume() * 100)}%")
                    self.osd.show_level(get_volume(), muted)
                return True

            # The DECK sends the absolute position, so compare with the last one
            last = self.encoder_last.get(n)
            self.encoder_last[n] = position
            if n == 2:
                self.dial2.set_text(f"{position}")
            if last is None:
                self.log_line(f"ENCODER {n} position: {position}")
                return True

            delta = position - last
            if delta == 0:
                return True
            self.log_line(f"ENCODER {n} turned {delta:+d}")
            if n == 1:                           # encoder 1 controls volume
                level = change_volume(delta)
                self.log_line(f"Volume {round(level * 100)}%")
                self.dial1.set_text(f"{round(level * 100)}%")
                self.osd.show_level(level)
        except Exception as e:
            self.log_line(f"Encoder {n} failed: {type(e).__name__}: {e}")
        return True

    # ----- Saving and closing -----

    def save_log(self):
        path = dump_to_file("GUI log", self.log.toPlainText())
        self.log_line(f"Log saved to {path}")

    def closeEvent(self, event):
        if self.worker is not None:
            self.worker.wait()
        if self.ser:
            self.ser.close()
        super().closeEvent(event)


def main():
    app = QApplication(sys.argv)
    window = DebugWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
