# IkoDECK Hardware

This directory contains the KiCad source projects and Gerber archives currently available for the IkoDECK hardware. The PCB source files are design artifacts and should not be treated as proof that a board has been manufactured, assembled, or electrically verified.

## PCB projects

| Project | KiCad files | Gerber archive |
|---|---|---|
| Main board | [`pcb/Main/Main.kicad_pro`](pcb/Main/Main.kicad_pro), [`pcb/Main/Main.kicad_sch`](pcb/Main/Main.kicad_sch), [`pcb/Main/Main.kicad_pcb`](pcb/Main/Main.kicad_pcb) | [`pcb/Gerber/Main-Gerber.zip`](pcb/Gerber/Main-Gerber.zip) |
| Button matrix | [`pcb/Matrix/Matrix.kicad_pro`](pcb/Matrix/Matrix.kicad_pro), [`pcb/Matrix/Matrix.kicad_sch`](pcb/Matrix/Matrix.kicad_sch), [`pcb/Matrix/Matrix.kicad_pcb`](pcb/Matrix/Matrix.kicad_pcb) | [`pcb/Gerber/Matrix-Gerber.zip`](pcb/Gerber/Matrix-Gerber.zip) |

Each KiCad project includes its project settings, schematic, and PCB layout. Open the `.kicad_pro` file in KiCad to inspect or edit the corresponding design. The Gerber ZIP files are manufacturing outputs; review their contents and verify the board revision before ordering fabrication.

## 3D models

The [`3d-models/`](3d-models/) directory currently contains a `TODO` placeholder. No enclosure or other 3D model is documented as available yet.

## Related documentation

- [Temporary wiring guide](../docs/assembly/wiring-guide.md) — current firmware GPIO assignments and prototype wiring notes.
- [Assembly guide](../docs/assembly/assembly-guide.md) — physical assembly guidance and current limitations.
- [Bill of materials](../BOM/README.md) — component list and sourcing information.
- [Development roadmap](../docs/project/roadmap.md) — hardware design and testing status.

The temporary wiring guide describes the current ESP32 prototype configuration. Confirm that it matches the specific PCB revision before connecting or powering hardware.
