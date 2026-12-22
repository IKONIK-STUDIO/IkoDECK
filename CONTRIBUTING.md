# Contributing to IkoDECK

Thank you for your interest in contributing to IkoDECK. This document describes the rules and expectations for anyone contributing to the project, including internal team members and external developers.

## 1. Principles and Originality

All contributions must follow these principles:

- **Original work:** Contributions must represent the contributor's own work. Do not submit complete designs, programs, CAD models, or other materials copied from existing projects.
- **Third-party materials:** External code, libraries, designs, images, and other resources must be properly acknowledged. Include the original source and applicable license information where relevant.
- **Respect existing requirements:** Contributions must remain consistent with the project's documented goals, requirements, and architecture.
- **Keep changes focused:** Avoid unrelated modifications in the same contribution.
- **Review before submission:** Contributors are responsible for checking their changes before submitting them.

Third-party references may be used for research and inspiration, but they must not replace independent project design.

## 2. Reporting Bugs and Suggesting Features

### Reporting Bugs

Before submitting a bug report:

1. Check whether the problem has already been reported in GitHub Issues.
2. Make sure the problem can be reproduced.
3. Collect relevant information, such as logs, screenshots, serial output, and environment details.
4. Create an issue using the **Bug Report** template.

Bug reports should clearly describe:

- The affected component.
- What happened.
- What was expected to happen.
- Steps to reproduce the problem.
- Relevant hardware and software versions.
- Additional technical information when available.

Security vulnerabilities must not be reported through public GitHub Issues. Follow the private reporting procedure described in `SECURITY.md`.

### Suggesting Features

Before proposing a new feature:

1. Check whether a similar suggestion already exists.
2. Explain the problem or limitation the feature would address.
3. Describe the proposed behavior.
4. Identify the affected component, if possible.

Use the **Feature Request** issue template when submitting a proposal.

A feature request does not automatically mean that the feature will be implemented. New functionality must be reviewed against the project's goals and requirements.

## 3. Pull Request Workflow

All code, hardware, and documentation changes must be submitted through a Pull Request.

### Before Opening a Pull Request

- Make sure the changes are relevant to IkoDECK.
- Test the modified functionality where possible.
- Check that no unrelated files or changes are included.
- Update all affected documentation.
- Verify that third-party materials are properly attributed.
- Review the changes for errors and unintended side effects.

### Pull Request Requirements

Every Pull Request must:

- Provide a clear summary of the changes.
- Explain the reason for the changes.
- Identify the affected components.
- Describe the tests performed.
- Mention anything that could not be tested.
- Include relevant screenshots, photographs, or other evidence when useful.

Use the repository's `.github/PULL_REQUEST_TEMPLATE.md` when creating a Pull Request.

### Review and Approval

- Every significant change should receive a sanity-check from another team member.
- Hardware designs, wiring changes, and other physical modifications should be independently checked before implementation.
- Reviewers should verify technical correctness, consistency with project requirements, and documentation accuracy.
- Changes should not be considered complete until the review has been addressed.

## 4. Component-Specific Guidelines

### ESP32 Firmware (`firmware/`)

- Firmware changes must follow the documented serial communication protocol.
- GPIO assignments must remain consistent with the wiring documentation.
- Any GPIO assignment change requires updates to both `firmware/README.md` and `docs/assembly/wiring-guide.md`.
- Button identification and image handling must remain consistent with the documented device behavior.
- Rotary encoder messages must remain consistent with `communication-protocol.md` and the desktop interface requirements.
- Firmware changes must be tested with the relevant hardware whenever possible.
- Do not introduce undocumented protocol messages or change existing message behavior without coordinating with the desktop application developer.

### Python Desktop Application (`desktop/`)

- Python code must follow `docs/development/coding-guidelines.md`.
- Keep the desktop application compatible with the documented serial communication protocol.
- Changes to image processing must preserve the documented image requirements.
- Changes to button configuration or actions must remain consistent with the project goals.
- Test modified functionality and document any platform-specific limitations.
- Keep the initial CLI implementation and the planned PySide6 interface consistent with the project's development scope.

### Hardware and CAD

- Hardware modifications must be compatible with the documented project requirements.
- CAD source files and relevant manufacturing files must be kept up to date.
- Changes to physical dimensions, mounting points, connectors, or component placement must be documented.
- Hardware designs should receive a sanity-check from another team member before manufacturing.
- Relevant photographs, assembly instructions, and wiring documentation must be updated when necessary.

### Bill of Materials (`BOM/`)

- Every component addition, removal, or replacement must be reflected in `BOM/BOM.csv`.
- Update quantities, unit prices, supplier information, and purchase links where applicable.
- Recalculate the total component cost after changes.
- Document relevant alternatives and compatibility considerations.
- Keep the BOM consistent with the actual hardware design.

## 5. Keeping Documentation Up to Date

Documentation is part of the implementation, not an optional follow-up task.

**A code or hardware change will not be accepted if its related documentation has not been updated.**

Examples:

| Change | Required documentation update |
| :--- | :--- |
| GPIO assignment change | `firmware/README.md` and `docs/assembly/wiring-guide.md` |
| Serial protocol change | `communication-protocol.md` and relevant desktop/firmware documentation |
| New device input or protocol message | `communication-protocol.md` and relevant desktop/firmware documentation |
| New or modified desktop functionality | Relevant documentation in `docs/` |
| Component replacement | `BOM/BOM.csv` and relevant hardware documentation |
| CAD or enclosure modification | Relevant CAD and assembly documentation |
| Changed project requirements | `docs/project/goals.md` |

Contributors must also check whether other documents, diagrams, tables, or examples have become outdated because of their changes.

Documentation updates should be included in the same Pull Request as the implementation whenever possible.

## 6. General Expectations

- Communicate clearly with other contributors.
- Discuss major architectural or hardware changes before implementing them.
- Do not silently introduce new dependencies, technologies, or protocol behavior.
- Do not mark unfinished functionality as completed.
- Keep the repository organized and consistent with its existing structure.
- Ask for clarification when a requirement is unclear rather than making assumptions.

By contributing to IkoDECK, you agree to follow these guidelines and help maintain a consistent, original, and properly documented project.
