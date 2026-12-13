# Regression Testing Baseline

## Stable baseline

The V1/V2 stable suite is the first regression baseline:

- `TC-PY-001` through `TC-PY-009`
- 16 pytest cases, including parameterised boundary cases
- JUnit evidence: `test-results/junit.xml`
- Coverage evidence: `htmlcov/index.html`

## After a change

1. Record the software version and Git commit SHA.
2. Run the complete pytest baseline.
3. Compare requirement mappings and JUnit results.
4. Add or update tests for changed behaviour.
5. Record newly failed tests as defects, not as successful evidence.
6. Re-run the full baseline after a fix and retain the before/after evidence.

The baseline does not prove every methodology. Usability, acceptance, SOAP, performance and security changes require their own planned and executed evidence.
