# V2 Test Plan

## Objective

Verify V1 against `REQ-001` to `REQ-010` and establish traceability for later automated and manual testing stages.

## Scope

### In scope

- Python unit and exception tests
- REST registration, login, catalogue, basket and checkout tests
- Boundary value and invalid-input testing
- SQLite-backed temporary test databases

### Out of scope for V2

- Public or internet-facing deployment
- C#, Playwright, k6/Locust, SOAP, ZAP and student manual evidence
- Production credential testing

## Test environment

- Python 3.13.14
- Flask 3.1.3
- pytest 9.1.1
- pytest-cov 7.0.0
- Isolated temporary SQLite database per pytest fixture

## Entry criteria

- V1 application starts locally
- Python dependencies install successfully
- Synthetic data is available

## Exit criteria

- Stable test IDs are assigned
- Each requirement has a traceability status
- JUnit XML is generated
- Unimplemented test cases are marked NOT EXECUTED

## Planned tests

| Test ID | Requirement | Methodology | Priority | Status |
|---|---|---|---|---|
| TC-PY-001 | REQ-005, REQ-006 | Boundary and unit testing | High | Executed |
| TC-PY-002 | REQ-010 | Exception and negative testing | Medium | Executed |
| TC-PY-003 | REQ-003 | Functional testing | High | Executed |
| TC-PY-004 | REQ-001, REQ-002 | Functional testing | High | Executed |
| TC-PY-005 | REQ-001, REQ-010 | Validation testing | High | Executed |
| TC-PY-006 | REQ-001 | Negative testing | Medium | Executed |
| TC-PY-007 | REQ-002, REQ-010 | Security and negative testing | High | Executed |
| TC-PY-008 | REQ-004, REQ-007, REQ-008 | Functional and security testing | High | Executed |
| TC-PY-009 | REQ-004, REQ-010 | Negative testing | Medium | Executed |
| TC-MAN-001 | REQ-009 | Manual acceptance testing | Medium | Not executed |

## Execution evidence

JUnit XML is the authoritative automated status source: `test-results/junit.xml`. Traceability files are supporting maps and must not invent pass results.
