# Coding Guidelines

This document defines the coding, formatting, and architectural guidelines for the IkoDECK project. These rules apply to both the Python desktop application and the C/C++ ESP32 firmware.

## 1. General Principles and Modularity

All code should follow these principles:

- Write clear, readable, and maintainable code.
- Prefer simple solutions over unnecessary complexity.
- Keep functions and classes focused on a single responsibility.
- Avoid duplicated code when a shared implementation is appropriate.
- Use meaningful names for variables, functions, classes, and files.
- Avoid unnecessary global variables and hardcoded values.
- Keep hardware-specific, communication, and application logic separated.
- Do not introduce unnecessary abstractions or dependencies.

### Project Architecture

The desktop application and ESP32 firmware must remain logically separated.

**Desktop application (`desktop/`):**

- The user interface must only handle presentation and user interaction.
- PySide6 interface elements must not directly manage serial ports.
- Image importing, conversion, resizing, and processing must be handled by separate modules.
- Serial communication must be implemented independently of the graphical interface.
- Button configuration and action execution should be separated from interface code.

**ESP32 firmware (`firmware/`):**

- Button handling, serial communication, and display management should be organized into separate logical modules where practical.
- Hardware-specific functionality should be kept separate from protocol handling.

## 2. Naming Conventions

Use `camelCase` for variables and functions in both Python and C/C++.

| Language / Area | Variables and Functions | Classes | Constants |
| :--- | :--- | :--- | :--- |
| Python (`desktop/`) | `camelCase` | `PascalCase` | `UPPER_SNAKE_CASE` |
| C/C++ (`firmware/`) | `camelCase` | `PascalCase` | `UPPER_SNAKE_CASE` |

Additional naming rules:

- Use descriptive names instead of unclear abbreviations.
- Boolean variables should have meaningful names, such as `isConnected` or `hasReceivedImage`.
- Function names should describe the operation they perform.
- Class names should describe the object or responsibility they represent.
- Keep naming consistent throughout the project.

## 3. Python Desktop Application Guidelines

### Formatting

- Use 4 spaces for indentation.
- Do not use tabs for indentation.
- Follow standard Python syntax and conventions where they do not conflict with the project's naming rules.
- Keep lines reasonably short and avoid unnecessarily complex expressions.
- Separate logical sections with blank lines.
- Use double quotes for strings consistently.

### Functions and Classes

- Keep functions focused and avoid excessively long functions.
- Use classes when they provide a clear organizational or architectural benefit.
- Use type hints for function parameters and return values where practical.
- Use docstrings for public classes and functions when their purpose or behavior is not immediately obvious.
- Avoid unnecessary inheritance and deeply nested structures.

### PySide6 Guidelines

- Keep interface code separate from application logic.
- Do not implement serial communication directly inside button callbacks or interface widgets.
- Do not perform image conversion or resizing directly inside interface widgets.
- Use separate modules or classes for communication and image processing.
- Avoid blocking the graphical interface with long-running operations.
- Handle background operations without blocking the main GUI thread.
- Keep interface components focused on displaying information and receiving user input.

## 4. C/C++ ESP32 Firmware Guidelines

### Formatting

Use the following formatting style for conditional statements, loops, and function bodies:

```cpp
if (condition) {
    // Code
}

void exampleFunction() {
    // Code
}
```

Additional rules:

- Use 4 spaces for indentation.
- Place the opening brace on the same line as the statement or function declaration.
- Place the closing brace on a separate line.
- Use spaces around operators.
- Keep statements and functions readable.
- Avoid unnecessarily long functions and deeply nested conditions.

### Firmware Structure

- Separate button detection from serial communication.
- Keep image reception and display handling logically organized.
- Avoid unnecessary blocking operations.
- Use constants for hardware pin assignments and other fixed configuration values.
- Keep the firmware consistent with `communication-protocol.md`.

### Timing and Blocking Operations

- Do not use long blocking `delay()` calls in the main loop.
- Prefer non-blocking timing with `millis()` where appropriate.
- The main loop must remain responsive to physical button presses and incoming serial data.
- Avoid waiting for lengthy operations when other device events need to be processed.

## 5. Error Handling and Logging

### Python

- Handle expected errors explicitly.
- Use exception handling for serial communication failures, timeouts, missing devices, and file operations.
- Serial communication errors must not crash the graphical interface.
- Avoid empty `except` blocks that silently hide errors.
- Provide useful error messages that help identify the cause of a problem.
- Use Python's standard `logging` module for application logging.

### C/C++ Firmware

- Check the result of operations that may fail.
- Handle incomplete or invalid serial data safely.
- Avoid assuming that every incoming message or image transfer is valid.
- Use meaningful error messages or status responses where supported by the protocol.
- Avoid adding undocumented serial protocol messages.
- Use serial output for debugging when appropriate, without interfering with normal protocol communication.

### General Logging Rules

- Log important errors and unexpected events.
- Avoid excessive logging during normal operation.
- Do not log passwords, API keys, private credentials, or other sensitive information.
- Keep log messages understandable and relevant.

## 6. Testing Requirements

Changes should be tested before they are submitted.

### Unit Testing

- Test individual functions and modules independently where practical.
- Test image processing with different input images.
- Test button configuration and action handling.
- Test error handling and invalid input cases.
- Test firmware logic independently when possible.

### Integration Testing

- Test communication between the desktop application and ESP32.
- Verify device initialization using `STREAM_DECK_INITIAL`.
- Verify the picture update handshake using `STREAM_DECK_UPDATE`.
- Test image transfer and the `PICTURE_LOSSLESS` / `PICTURE_LOSS` responses.
- Verify that all six button press messages are handled correctly.
- Test the complete workflow with the physical device whenever possible.

### Testing Rules

- Do not claim that functionality has been tested if it has not.
- Document known limitations and untested behavior in the relevant Pull Request.
- Repeat relevant tests after modifying related functionality.

## 7. Dependencies and External Libraries

- Prefer standard libraries when they are sufficient.
- Avoid adding dependencies without a clear reason.
- Check whether a library is actively maintained and compatible with the project.
- Consider licensing and redistribution requirements before introducing external code.
- Keep dependencies documented and reproducible.

Whenever a new external dependency is added, the following actions are required:

1. Add it to the appropriate dependency configuration file.
2. Update `docs/references/libraries.md`.
3. Document its purpose and where it is used.
4. Include relevant version information where applicable.
5. Check its license and compatibility.

Do not commit downloaded library caches, generated build files, or local development environments.

## 8. Documentation and Maintenance

- Keep documentation consistent with the actual implementation.
- Update relevant documentation whenever code behavior, configuration, hardware assignments, or communication details change.
- Follow the repository's `CONTRIBUTING.md` requirements.
- Keep comments accurate and remove outdated explanations.
- Do not leave unfinished code or temporary debugging logic in submitted changes without documenting it.

These guidelines apply to all contributors and should be followed consistently throughout the development of IkoDECK.