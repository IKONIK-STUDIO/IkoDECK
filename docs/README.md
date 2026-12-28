# IkoDECK Documentation Center

Welcome to the IkoDECK documentation center. This directory contains the technical documentation, development guidelines, hardware instructions, and user guides for the project.

Use this page to find the documentation relevant to your role and task.

## Recommended Reading Paths

### For Builders

1. [System Overview](architecture/system-overview.md) - Understand the overall structure of IkoDECK.
2. [Wiring Guide](assembly/wiring-guide.md) - Check the current electrical connections and pin assignments.
3. [Assembly Guide](assembly/assembly-guide.md) - Follow the physical assembly instructions.
4. [Troubleshooting](assembly/troubleshooting.md) - Diagnose common hardware problems.
5. [Firmware Installation](usage/installation.md#esp32-firmware-installation) - Build and upload the firmware to the ESP32.

### For Users

1. [System Overview](architecture/system-overview.md) - Learn how the device and desktop application work together.
2. [Desktop Application Installation](usage/installation.md#desktop-application-installation) - Check the desktop application's planned installation steps and current status.
3. [User Guide](usage/user-guide.md) - Learn how to use and configure IkoDECK.

### For Developers

1. [Project Overview](project/overview.md) - Understand the purpose and scope of IkoDECK.
2. [Project Goals and Requirements](project/goals.md) - Review the project's requirements and expected functionality.
3. [Development Setup](development/setup.md) - Prepare the development environment.
4. [Coding Guidelines](development/coding-guidelines.md) - Follow the project's coding and architectural conventions.
5. [Communication Protocol](architecture/communication-protocol.md) - Understand the communication between the desktop application and ESP32.

## System Architecture (`architecture/`)

For developers and contributors who need to understand the internal structure and communication of IkoDECK.

- [System Overview](architecture/system-overview.md) - Explains the main components of IkoDECK and how they work together.
- [Communication Protocol](architecture/communication-protocol.md) - Documents the serial messages for image transfer, buttons, and rotary encoders.

## Assembly and Hardware (`assembly/`)

For people building, assembling, testing, or modifying the physical device.

- [Assembly Guide](assembly/assembly-guide.md) - Describes the physical assembly process and component installation.
- [Wiring Guide](assembly/wiring-guide.md) - Documents the current electrical connections, power requirements, and GPIO assignments.
- [Troubleshooting](assembly/troubleshooting.md) - Helps identify and resolve common hardware and connection problems.

## Hardware Design Files (`hardware/`)

The repository's [`hardware/` directory](../hardware/README.md) contains the Main and Matrix KiCad projects and their Gerber archives. The hardware README lists the available source and manufacturing files; consult it before fabrication.

## Development Guides (`development/`)

For developers working on the Python desktop application or ESP32 firmware.

- [Development Setup](development/setup.md) - Explains how to prepare the required development environments and tools.
- [Coding Guidelines](development/coding-guidelines.md) - Defines naming conventions, formatting rules, modularity, testing, and dependency management.

## Project Planning (`project/`)

For contributors who need to understand the project's purpose, requirements, development progress, and planned work.

- [Project Overview](project/overview.md) - Introduces IkoDECK, its purpose, and its main components.
- [Project Goals and Requirements](project/goals.md) - Defines the project's mandatory goals, requirements, and scope.
- [Development Roadmap](project/roadmap.md) - Tracks development phases, tasks, milestones, and their current status.

## References and Libraries (`references/`)

For developers who need information about external resources, libraries, dependencies, and technical references.

- [Libraries and Dependencies](references/libraries.md) - Lists the external libraries used by the project and explains their purpose.
- [External Resources](references/external-resources.md) - Collects useful external documentation, technical references, and project resources.

## User Documentation (`usage/`)

For people installing, configuring, and using IkoDECK.

- [Desktop Application Installation](usage/installation.md) - Defines the planned end-user installation topics; details are in progress.
- [User Guide](usage/user-guide.md) - Describes how to configure the six buttons and use the device's available functions.

---

## Documentation Maintenance

- Keep this index synchronized with the actual contents of the `docs/` directory.
- Add a link and a short description whenever a new documentation file is created.
- Update or remove links when files are renamed, moved, or deleted.
- Use relative Markdown links so that navigation works directly within the GitHub repository.
- Keep descriptions short and focused on what each document explains.
- Do not duplicate technical explanations from the linked documents.
