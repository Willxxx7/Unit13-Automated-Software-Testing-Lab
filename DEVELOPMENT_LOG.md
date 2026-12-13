# Development Log

## 2026-12-13 - Initial investigation

- Verified repository root and remote: `Willxxx7/Unit13-Automated-Software-Testing-Lab`.
- Existing useful files: `README.md` and `LICENSE` preserved.
- Installed toolchain observed: Python 3.13.14, Node.js 26.15.0, npm 11.21.3, Git 2.56.1.windows.1, .NET SDK 10.0.400.
- Baseline commit: `543c5d0`.
- Repository worktree initially contained `.codemap/` and `.vscode/` editor metadata; these are not application source.

## V1 - Implementation and validation

- Added Flask application, SQLite database initialisation and synthetic catalogue seed data.
- Added registration, login, logout, basket, checkout, stock validation and discount routes.
- Added 10 requirement records with measurable acceptance criteria.
- Added pytest fixtures, parameterised discount tests, exception tests and REST endpoint tests.
- Corrected the initial 24999-pence test expectation from 2499 to 2500 pence because 10% of 24999 rounded half-up is 2500.

### Executed evidence

- Command: `python -m pytest -q --cov=app --cov-report=term-missing --cov-report=html:htmlcov`
- Result: 16 passed, 0 failed, 0 skipped.
- Application coverage: 89% (184 statements; 163 executed; 21 missed).
- JUnit evidence: `test-results/junit.xml`.
- HTML coverage: `htmlcov/index.html`.

### V2 - Requirements and traceability

- Added stable `TC-PY-001` to `TC-PY-009` pytest identifiers and requirement markers.
- Added CSV and JSON requirement traceability matrices.
- Added the V2 test plan and regression baseline.
- Added Agile, Scrum, Kanban and Waterfall testing guidance.
- Added defect and change-request GitHub issue templates.
- Marked REQ-009 as NOT EXECUTED because no automated or completed manual evidence exists.

### Executed V2 evidence

- Command: `python scripts\validate_traceability.py`
- Result: Traceability validation passed; 10 requirements and 9 automated test IDs found.
- Command: `python -m pytest -q --cov=app --cov-report=term-missing --cov-report=html:htmlcov`
- Result: 16 passed, 0 failed, 0 skipped.
- Application coverage: 89% (184 statements; 163 executed; 21 missed).
- JUnit evidence: `test-results/junit.xml`.
- HTML coverage: `htmlcov/index.html`.

### Unresolved / later stages

- C# MSTest, Playwright, API, performance and security frameworks are not yet implemented.
- The Mission Control dashboard and reporting engine are not yet implemented.
- Defect, regression and teaching resources are not yet complete.
