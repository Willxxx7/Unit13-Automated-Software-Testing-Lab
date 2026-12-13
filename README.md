# Unit 13 Automated Software Testing Laboratory

A controlled educational laboratory for Pearson BTEC Level 3 Unit 13. It combines a fictional retail system with unit, API, web, performance, security and reporting exercises.

## V1 quick start

```powershell
python -m pip install -r requirements.txt
python -m flask --app app.main run --debug
```

Open `http://127.0.0.1:5000` for the catalogue interface.

Run V1 tests:

```powershell
python -m pytest -q --cov=app --cov-report=term-missing --cov-report=html:htmlcov
```

## Available V1 API

- `GET /api/products`
- `POST /api/register`
- `POST /api/login`
- `POST /api/logout`
- `GET /api/basket`
- `POST /api/basket`
- `POST /api/checkout`

## Evidence and safety

- The application uses synthetic data only.
- Test databases are temporary and excluded from Git.
- Performance and security testing must remain local or explicitly authorised.
- See `ROADMAP.md` for stages and `DEVELOPMENT_LOG.md` for actual results.
- Requirements begin in `client_requirements/README.md`.

## V2 traceability

- Requirement register: `client_requirements/README.md`
- Validation: `python scripts/validate_traceability.py`
- CSV matrix: `client_requirements/traceability.csv`
- JSON matrix: `client_requirements/traceability.json`
- Test plan: `test-plans/V2-test-plan.md`
- Regression baseline: `regression-testing/README.md`
- Development methodology comparison: `development-methodologies/README.md`

## Repository status

V1 provides the stable application and pytest slice. V2 adds requirement traceability and test planning. Later stages add frameworks, reporting, defect management and the Mission Control dashboard incrementally.
