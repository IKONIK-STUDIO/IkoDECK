
# Security Policy

> **Found a security vulnerability?**
>
> Report it privately to:
>
> **[contact@iko-the-engineer.dev](mailto:contact@iko-the-engineer.dev)**
>
> Please do not disclose security vulnerabilities through public GitHub Issues.

## 1. Supported Versions

Security updates are provided for the following versions:

| Version | Security Support |
|---|---|
| Latest published release | Supported |
| Older releases | Not guaranteed |

Users are encouraged to use the latest available version of IkoDECK to ensure they benefit from the most recent security fixes.

During development, security issues will be addressed in the current development version.

## 2. Why You Should Not Open a Public Issue

**Do not report security vulnerabilities through public GitHub Issues.**

A publicly disclosed vulnerability can expose every affected IkoDECK installation to potential attacks before a fix is available.

This is particularly important because the IkoDECK desktop application executes local commands and actions on the user's computer.

Improper input handling or insufficient validation of serial messages could potentially lead to unauthorized command execution or other unintended operations on the host computer.

For example, a vulnerability involving incorrectly validated serial messages could allow specially crafted input from a connected device to trigger unintended behavior in the desktop application.

Publishing technical details in a public issue would immediately make this information available to potential attackers, putting users at risk before a security update can be prepared.

Please use the private reporting channel described below.

## 3. How to Report a Vulnerability

Security vulnerabilities should be reported privately by email:

**Security contact:** [contact@iko-the-engineer.dev](mailto:contact@iko-the-engineer.dev)

Please include the subject:

`IkoDECK Security Vulnerability Report`

Do not publish proof-of-concept code, exploit instructions, or detailed vulnerability descriptions in public repositories, issues, or discussions before a fix has been released.

## 4. What to Include in a Report

To help investigate and resolve the issue, please include as much of the following information as possible:

1. **Affected component:** Identify the affected part of the project, such as the desktop application or the ESP32 firmware.
2. **Affected version:** Specify the version, release, or commit in which the vulnerability was discovered.
3. **Description:** Explain the vulnerability and its potential impact.
4. **Reproduction steps:** Provide the exact steps required to reproduce the issue.
5. **Technical details:** Include relevant logs, error messages, configuration details, or other technical information.
6. **Potential impact:** Describe what an attacker could potentially achieve, such as unauthorized command execution in the desktop application.
7. **Suggested fix:** If available, provide a possible mitigation or recommended solution.

Please avoid including personal information, credentials, or other sensitive data that is not necessary for investigating the vulnerability.

## 5. Response and Fix Process

The following process is intended to handle security reports responsibly:

1. **Report received:** The report is received through the private email address.
2. **Initial review:** The reported vulnerability is reviewed to determine whether it affects IkoDECK.
3. **Investigation:** The affected component and potential impact are examined.
4. **Fix development:** A correction or mitigation is developed and tested.
5. **Release:** A fixed version is prepared and made available to users.
6. **Disclosure:** Once a fix is available, relevant security information may be published so users can understand the issue and update their installations.

An initial response is generally targeted within 7 days of receiving a report. Investigation and resolution times may vary depending on the complexity and severity of the vulnerability.

Please allow reasonable time for investigation and remediation before disclosing the vulnerability publicly.

## 6. Responsible Disclosure

We appreciate responsible security research and reports that help make IkoDECK safer.

Security researchers are expected to:

- Report vulnerabilities privately.
- Avoid accessing, modifying, or deleting data belonging to other users.
- Avoid disrupting services or causing damage.
- Give the maintainers reasonable time to investigate and prepare a fix.
- Avoid public disclosure of vulnerability details before a fix is available.

Our goal is to protect IkoDECK users while allowing security issues to be investigated and resolved responsibly.