# Implementation Roadmap

## Current stage: V2

The laboratory is developed in stages. This roadmap distinguishes implementation targets from executed evidence.

| Stage | Scope | Exit evidence |
|---|---|---|
| V1 | Working Flask/SQLite retail application and basic pytest framework | Executed unit tests and JUnit XML evidence |
| V2 | Requirements and traceability | Requirement register linked to stable pytest test IDs and traceability matrices |
| V3 | REST and SOAP testing | Endpoint contracts and API test evidence |
| V4 | Performance, stress and security testing | Local-only k6/Locust and ZAP evidence |
| V5 | Reporting engine | Normalised JSON plus CSV, Excel and HTML evidence |
| V6 | Defects and regression | Issue templates, defect register and change history |
| V7 | Mission Control dashboard | Live or imported test data visualisations |
| V8 | Optional AI-assisted testing | Clearly labelled recommendations, never evidence |
| V9 | Tutorials and student activities | Worked examples and blank templates |
| V10 | Pearson mapping and final QA | Curriculum mapping and reproducible validation |

## V1 implementation scope

- Synthetic retail users and products
- SQLite schema and synthetic seed data
- User registration and login
- Product catalogue
- Session basket
- Checkout and stock reduction
- Discount calculation
- Input and stock validation
- HTML interface and JSON REST endpoints
- Basic pytest unit, parameter, fixture and exception coverage

## Quality gates

A stage is complete only when focused tests execute successfully and actual results are recorded. Planned features are not reported as complete evidence.
