Self Healing Python Project

Overview

- Python port of `project_self_healing`.
- Mirrors Java structure: config, page objects, object repository, and tests.

How to install

1. Create a virtual environment
   - Windows PowerShell: `python -m venv .venv && . .venv/Scripts/Activate.ps1`
2. Install requirements
   - `pip install -r requirements.txt`

How to run tests (optional)

- `pytest -q`

Notes

- The original Java project integrates with a broader Driven framework. This Python port preserves public behavior and structure for page objects, configuration, and test flows. External endpoints used by tests may not be reachable in your environment.


