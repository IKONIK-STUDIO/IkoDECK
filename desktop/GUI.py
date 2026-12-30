import subprocess
import sys
from pathlib import Path
import serial
import os
from serial.tools import list_ports
from PySide6.QtCore import QThread, QTimer, Signal
from PySide6.QtWidgets import (
    QApplication, QComboBox, QFileDialog, QHBoxLayout, QLabel, QLineEdit,
    QMainWindow, QMessageBox, QPlainTextEdit, QPushButton, QVBoxLayout, QWidget,
)
from core.picture_upload import upload_picture, ALLOWED_EXTENSION
from core.serial_io import update_picture
from core.terminal_dump import dump_to_file
from config import BAUD, POLL_MS, IDLE_TIMEOUT, UPDATE_TIMEOUT, KEYS
from core.auto_find_deck import find_deck
from core.key_press import parse_key_press
from core.key_bindings import parse_connect, load_bindings, save_bindings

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

def action_1():
    subprocess.Popen(["notepad.exe"])

def action_2():
    print("Button works")

def action_3():
    print("Button works")

def action_4():
    print("Button works")

def action_5():
    print("Button works")

def action_6():
    print("Button works")

ACTIONS = {
    1: action_1,
    2: action_2,
    3: action_3,
    4: action_4,
    5: action_5,
    6: action_6,
}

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

class DebugWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("IkoDECK debug")
        self.resize(850, 650)

        self.ser: serial.Serial | None = None
        self.worker: UpdateWorker | None = None
        self.scanner: FindWorker | None = None
        self.pictures: list[Path] = []
        self.bindings: dict[int, str] = load_bindings()

        # Port row
        self.port_box = QComboBox()
        refresh_btn = QPushButton("Refresh")
        self.connect_btn = QPushButton("Connect")
        port_row = QHBoxLayout()
        port_row.addWidget(QLabel("Port:"))
        port_row.addWidget(self.port_box, 1)
        port_row.addWidget(refresh_btn)
        port_row.addWidget(self.connect_btn)

        # Picture row
        self.select_btn = QPushButton("Select 6 pictures")
        self.send_btn = QPushButton("Send pictures")
        self.send_btn.setEnabled(False)
        self.picture_label = QLabel("No pictures selected")
        pic_row = QHBoxLayout()
        pic_row.addWidget(self.select_btn)
        pic_row.addWidget(self.send_btn)
        pic_row.addWidget(self.picture_label, 1)

        # Raw line row
        self.raw_input = QLineEdit()
        self.raw_input.setPlaceholderText("Raw line to send, e.g. STREAM_DECK_UPDATE")
        raw_btn = QPushButton("Send raw")
        raw_row = QHBoxLayout()
        raw_row.addWidget(self.raw_input, 1)
        raw_row.addWidget(raw_btn)

        # Log and status row
        self.log = QPlainTextEdit()
        self.log.setReadOnly(True)
        self.log.setMaximumBlockCount(5000)
        self.key_label = QLabel("Last key: -")
        save_btn = QPushButton("Save log")
        clear_btn = QPushButton("Clear terminal")
        status_row = QHBoxLayout()
        status_row.addWidget(self.key_label, 1)
        status_row.addWidget(save_btn)
        status_row.addWidget(clear_btn)

        layout = QVBoxLayout()
        layout.addLayout(port_row)
        layout.addLayout(pic_row)
        layout.addLayout(raw_row)
        layout.addWidget(self.log, 1)
        layout.addLayout(status_row)

        central = QWidget()
        central.setLayout(layout)
        self.setCentralWidget(central)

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

        for key, path in sorted(self.bindings).items():
            self.log_line(f"Loaded binding: key {key} -> {path}")

    def log_line(self, text: str):
        self.log.appendPlainText(text)

    def refresh_ports(self):
        current = self.port_box.currentText()
        self.port_box.clear()
        self.port_box.addItem("Auto-find")
        for info in list_ports.comports():
            self.port_box.addItem(info.device)
        idx = self.port_box.findText(current)
        if idx >= 0:
            self.port_box.setCurrentIndex(idx)

    def toggle_connection(self):
        if self.ser:
            self.disconnect_port()
        else:
            self.connect_port()

    def connect_port(self):
        choice = self.port_box.currentText()

        if choice == "Auto-find":
            self.log_line("Scannig for IkoDECK (this can take a few seconds)...")
            self.connect_btn.setEnabled(False)
            self.scanner = FindWorker()
            self.scanner.found.connect(self.on_scan_done)
            self.scanner.start()
            return
        try:
            self.ser = serial.Serial(choice, BAUD, timeout=IDLE_TIMEOUT)
        except serial.SerialException as e:
            QMessageBox.cirtical(self, "Connection failed", str(e))
            return
        self.finish_connect(choice)

    def on_scan_done(self, ser):
        self.connect_btn.setEnabled(True)
        if ser is None:
            self.log_line("No IkoDECK found")
            QMessageBox.warning(self, "Not found", "No IkoDECK found. Check the cable and drivers")
            return
        self.ser = ser
        self.finish_connect(ser.port)

    def finish_connect(self, port):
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

    def send_raw(self):
        if text.lower().startswith("connect_key_press"):
            self.conncet_key(text)
            self.raw_input.clear()
            return
        key = parse_key_press(text)
        if key is not None:
            self.log_line(f"CMD: {text}")
            self.handle_key_press(key, "command")
            self.raw_input.clear()
            return
        if not self.ser:
            self.log_line("Not connected")
            return
        self.ser.write((text + "\n").encode("ascii", errors="replace"))
        self.log_line(f"TX: {text}")
        self.raw_input.clear()

    def poll_serial(self):
        if not self.ser:
            return
        try:
            while self.ser.in_waiting:
                line = self.ser.readline().decode("ascii", errors="replace").strip()
                if not line:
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
        action = ACTIONS.get(key)
        if action is None:
            self.log_line(f"No action set for key {key}")
            return
        try:
            action()
        except Exception as e:
            self.log_line(f"Action {key} failed: {type(e).__name__}: {e}")
        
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