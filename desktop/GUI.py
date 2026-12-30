import os
import subprocess
import sys
from pathlib import Path

import serial
from serial.tools import list_ports
from PySide6.QtCore import QThread, QTimer, Signal
from PySide6.QtWidgets import (
    QApplication, QComboBox, QFileDialog, QHBoxLayout, QLabel, QLineEdit,
    QMainWindow, QMessageBox, QPlainTextEdit, QPushButton, QTabWidget,
    QVBoxLayout, QWidget,
)
from core.picture_upload import upload_picture, ALLOWED_EXTENSION
from core.serial_io import update_picture
from core.terminal_dump import dump_to_file
from config import BAUD, POLL_MS, IDLE_TIMEOUT, UPDATE_TIMEOUT, KEYS
from core.auto_find_deck import find_deck
from core.key_press import parse_key_press
from core.key_bindings import parse_connect, load_bindings, save_bindings
from core.encoder import parse_encoder
from core.volume import change_volume, toggle_mute
from core.volume_osd import VolumeOSD


# ---------- Default button actions (used when a key has no binding) ----------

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


# ---------- Main window ----------

class DebugWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("IkoDECK debug")
        self.resize(850, 650)

        self.ser: serial.Serial | None = None
        self.worker: UpdateWorker | None = None
        self.scanner: FindWorker | None = None
        self.pictures: list[Path] = []
        self.bindings: dict[int, str] = load_bindings() or {}
        self.encoder_last: dict[int, int] = {}
        self.osd = VolumeOSD()

        # Widgets
        self.port_box = QComboBox()
        self.connect_btn = QPushButton("Connect")
        refresh_btn = QPushButton("Refresh")
        self.select_btn = QPushButton("Select 6 pictures")
        self.send_btn = QPushButton("Send pictures")
        self.send_btn.setEnabled(False)
        self.picture_label = QLabel("No pictures selected")

        self.key_label = QLabel("Last key: -")
        self.bindings_view = QPlainTextEdit()
        self.bindings_view.setReadOnly(True)

        self.raw_input = QLineEdit()
        self.raw_input.setPlaceholderText("Raw line, KEY_PRESS_n, or connect_KEY_PRESS_n->path")
        raw_btn = QPushButton("Send raw")
        self.log = QPlainTextEdit()
        self.log.setReadOnly(True)
        self.log.setMaximumBlockCount(5000)
        save_btn = QPushButton("Save log")
        clear_btn = QPushButton("Clear terminal")

        # Tab 1: Setup
        setup_tab = QWidget()
        setup_layout = QVBoxLayout(setup_tab)
        port_row = QHBoxLayout()
        port_row.addWidget(QLabel("Port:"))
        port_row.addWidget(self.port_box, 1)
        port_row.addWidget(refresh_btn)
        port_row.addWidget(self.connect_btn)
        pic_row = QHBoxLayout()
        pic_row.addWidget(self.select_btn)
        pic_row.addWidget(self.send_btn)
        pic_row.addWidget(self.picture_label, 1)
        setup_layout.addLayout(port_row)
        setup_layout.addLayout(pic_row)
        setup_layout.addStretch(1)

        # Tab 2: Keys
        keys_tab = QWidget()
        keys_layout = QVBoxLayout(keys_tab)
        keys_layout.addWidget(QLabel("Custom bindings (add with connect_KEY_PRESS_n->path in the Debug tab):"))
        keys_layout.addWidget(self.bindings_view, 1)
        keys_layout.addWidget(self.key_label)

        # Tab 3: Debug
        debug_tab = QWidget()
        debug_layout = QVBoxLayout(debug_tab)
        raw_row = QHBoxLayout()
        raw_row.addWidget(self.raw_input, 1)
        raw_row.addWidget(raw_btn)
        debug_layout.addLayout(raw_row)
        debug_layout.addWidget(self.log, 1)
        status_row = QHBoxLayout()
        status_row.addStretch(1)
        status_row.addWidget(save_btn)
        status_row.addWidget(clear_btn)
        debug_layout.addLayout(status_row)

        tabs = QTabWidget()
        tabs.addTab(setup_tab, "Setup")
        tabs.addTab(keys_tab, "Keys")
        tabs.addTab(debug_tab, "Debug")
        self.setCentralWidget(tabs)

        # Polls the serial port for incoming lines
        self.timer = QTimer(self)
        self.timer.setInterval(POLL_MS)
        self.timer.timeout.connect(self.poll_serial)

        # Signals
        refresh_btn.clicked.connect(self.refresh_ports)
        self.connect_btn.clicked.connect(self.toggle_connection)
        self.select_btn.clicked.connect(self.select_pictures)
        self.send_btn.clicked.connect(self.send_pictures)
        raw_btn.clicked.connect(self.send_raw)
        self.raw_input.returnPressed.connect(self.send_raw)
        save_btn.clicked.connect(self.save_log)
        clear_btn.clicked.connect(self.log.clear)

        self.refresh_ports()
        self.update_bindings_view()
        for key, path in sorted(self.bindings.items()):
            self.log_line(f"Loaded binding: key {key} -> {path}")

    # ----- Logging, ports and bindings view -----

    def log_line(self, text: str):
        self.log.appendPlainText(text)

    def update_bindings_view(self):
        if not self.bindings:
            return
        lines = [f"Key {k} -> {p}" for k, p in sorted(self.bindings.items())]
        self.bindings_view.setPlainText("\n".join(lines))

    def refresh_ports(self):
        current = self.port_box.currentText()
        self.port_box.clear()
        self.port_box.addItem("Auto-find")
        for info in list_ports.comports():
            self.port_box.addItem(info.device)
        idx = self.port_box.findText(current)
        if idx >= 0:
            self.port_box.setCurrentIndex(idx)

    # ----- Connection -----

    def toggle_connection(self):
        if self.ser:
            self.disconnect_port()
        else:
            self.connect_port()

    def connect_port(self):
        choice = self.port_box.currentText()

        if choice == "Auto-find":
            self.log_line("Scanning for IkoDECK (this can take a few seconds)...")
            self.connect_btn.setEnabled(False)
            self.scanner = FindWorker()
            self.scanner.found.connect(self.on_scan_done)
            self.scanner.start()
            return

        try:
            self.ser = serial.Serial(choice, BAUD, timeout=IDLE_TIMEOUT)
        except serial.SerialException as e:
            QMessageBox.critical(self, "Connection failed", str(e))
            return
        self.finish_connect(choice)

    def on_scan_done(self, ser):
        self.connect_btn.setEnabled(True)
        if ser is None:
            self.log_line("No IkoDECK found")
            QMessageBox.warning(self, "Not found", "No IkoDECK found. Check the cable and drivers.")
            return
        self.ser = ser
        self.finish_connect(ser.port)

    def finish_connect(self, port):
        self.encoder_last.clear()
        self.ser.timeout = IDLE_TIMEOUT
        self.log_line(f"Connected to {port} at {BAUD} baud")
        self.connect_btn.setText("Disconnect")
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
        self.log_line("Disconnected")
        self.connect_btn.setText("Connect")
        self.update_send_button()

    # ----- Pictures -----

    def select_pictures(self):
        patterns = " ".join(f"*{ext}" for ext in sorted(ALLOWED_EXTENSION))
        files, _ = QFileDialog.getOpenFileNames(
            self, "Select 6 pictures", "",
            f"Supported images ({patterns})",
        )
        if not files:
            return
        if len(files) != 6:
            QMessageBox.warning(self, "Wrong count", f"Select exactly 6 pictures, you selected {len(files)}.")
            return
        try:
            self.pictures = [upload_picture(f) for f in files]
        except Exception as e:
            QMessageBox.critical(self, "Picture error", f"{type(e).__name__}: {e}")
            return

        self.picture_label.setText("6 pictures ready")
        self.log_line("Stored 6 pictures:")
        for p in self.pictures:
            self.log_line(f"  {p}")
        self.update_send_button()

    def update_send_button(self):
        ready = self.ser is not None and len(self.pictures) == 6 and self.worker is None
        self.send_btn.setEnabled(ready)

    def send_pictures(self):
        self.timer.stop()
        self.ser.timeout = UPDATE_TIMEOUT

        self.log_line("TX: STREAM_DECK_UPDATE + 6 pictures")
        self.worker = UpdateWorker(self.ser, self.pictures)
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

    # ----- Commands and key presses -----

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
        self.update_bindings_view()
        self.log_line(f"Bound key {key} -> {path}")

    def handle_encoder(self, line: str) -> bool:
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
                    self.osd.show_level(get_volume(), muted)
                return True

            # kind == "value": the DECK sends the absolute position, so compare with the last one
            last = self.encoder_last.get(n)
            self.encoder_last[n] = position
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
                self.osd.show_level(level)
        except Exception as e:
            self.log_line(f"Encoder {n} failed: {type(e).__name__}: {e}")
        return True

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
                return True

            # kind == "value": the DECK sends the absolute position, so compare with the last one
            last = self.encoder_last.get(n)
            self.encoder_last[n] = position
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