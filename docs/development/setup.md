## Desktop Application Development

### Requirements

- Windows 10 or Windows 11
- Python 3.12 recommended
- Git
- USB data cable for hardware testing

### Python Environment

From the repository root:

```powershell
cd desktop
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirement.txt
```

### Run the Application

```powershell
.\.venv\Scripts\python.exe GUI.py
```

### Build the Windows Executable

```powershell
.\.venv\Scripts\python.exe -m pip install pyinstaller

.\.venv\Scripts\python.exe -m PyInstaller --clean --onefile --windowed --name IkoDECK --add-data "assets:assets" GUI.py
```

The executable is created in `desktop/dist/`.

### Manual Testing

- Verify that all three application pages open correctly.
- Test automatic device discovery.
- Import and upload six different images.
- Verify physical key events and executable bindings.
- Test rotary encoder rotation and button presses.
- Verify Windows volume and mute controls.
- Test log export.