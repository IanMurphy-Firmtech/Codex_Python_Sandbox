# FSD.md
Functional Specification Document (FSD) for this repo. Read this at the start of each session. Update this file before making code changes.

## Overview
- Purpose: Serve as a reusable starter template for new Python projects.
- In scope: Local `.venv` creation, a runnable hello world script with subroutines, a `.gitignore`, a `requirements.txt`, a startup script for session setup, VS Code debug configuration and settings, and a simple GUI window with a button launched from `hello.py` via a `--gui` flag and implemented in a separate module.
- Out of scope: Packaging, CI/CD, deployment, and application-specific features (to be added per project).

## Users and use cases
- Primary users: Developer (Ian) and future project contributors.
- Secondary users: None.
- Key user flows: Create/activate venv; run hello world script; launch optional GUI; use VS Code debug profile.

## Functional requirements
- FR-001: Provide a hello world script that prints `Hello, world!`.
- FR-002: Provide a local virtual environment at `.venv`.
- FR-003: Provide a `.gitignore` that excludes the local venv and Python artifacts.
- FR-004: Provide a `requirements.txt` for dependencies.
- FR-005: Provide a repo-root start script that activates the venv.
- FR-006: Hello world includes at least one subroutine for demonstration.
- FR-007: Provide a VS Code launch configuration to debug `hello.py`.
- FR-008: Provide VS Code settings to pin the workspace interpreter to `.venv`.
- FR-009: Provide a GUI window with a "Click Me" button launched from `hello.py` using a `--gui` flag.
- FR-010: Implement the GUI in a separate module imported by `hello.py`.
- FR-011: Allow running the GUI module directly for quick checks.

## Non-functional requirements
- Performance: Startup should be instantaneous for the hello world script.
- Reliability: Script runs on Windows with the store-installed Python.
- Security/privacy: No external network calls; no user data storage.
- Accessibility: N/A (CLI only).

## Data and integrations
- Data sources: None.
- Storage: None.
- APIs/integrations: None.

## Interfaces and UX
- UI surfaces: Command line.
- Navigation: N/A.
- Error states: Standard Python errors if venv or script is missing.

## Constraints and assumptions
- Constraints: Windows environment; Python installed via Microsoft Store.
- Assumptions: `python` is on PATH and can create venvs; template is copied before project-specific changes.

## Acceptance criteria
- AC-001: Running `python hello.py` prints `Hello, world!`.
- AC-002: `.venv` exists and can be activated on Windows.
- AC-003: `.gitignore` excludes `.venv`.
- AC-004: `requirements.txt` exists at repo root.
- AC-005: Start script exists and activates the venv on Windows.
- AC-006: Hello world defines and calls a subroutine.
- AC-007: `.vscode/launch.json` exists and runs `hello.py` under the venv.
- AC-008: `.vscode/settings.json` pins interpreter to `.venv`.
- AC-009: Running `hello.py --gui` opens a window with a "Click Me" button.
- AC-010: GUI code lives in a separate module and is called from `hello.py`.
- AC-011: Running `python gui.py` opens the GUI window.

## Open questions
- Q-001: Confirm preferred script name if not `hello.py`.
- Q-002: Confirm whether to keep the GUI demo in all derived projects.

## Template checklist
- TC-001: Rename the project and update `README.md` for the new purpose.
- TC-002: Decide whether to keep or remove the GUI demo (`gui.py`) and `--gui` flag.
- TC-003: Add project-specific dependencies to `requirements.txt`.
- TC-004: Update acceptance criteria to match the new project scope.

## Change log
- 2026-01-29: Initial template.
- 2026-01-30: Filled initial requirements for Python sandbox.
- 2026-01-30: Added `.gitignore` and `requirements.txt` requirements.
- 2026-01-30: Added start script requirement.
- 2026-01-30: Added subroutine requirement for hello world.
- 2026-01-30: Added VS Code debug configuration.
- 2026-01-30: Pinned VS Code interpreter to `.venv`.
- 2026-01-30: Added GUI button window requirement.
- 2026-01-30: Added `--gui` flag to control GUI launch.
- 2026-01-30: Split GUI into a separate module.
- 2026-01-30: Added standalone GUI module entry point.
