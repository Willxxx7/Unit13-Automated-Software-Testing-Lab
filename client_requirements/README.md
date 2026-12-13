# Client Requirements Specification

All requirements are synthetic and uniquely identifiable.

| Requirement ID | Requirement | Acceptance criteria | Priority |
|---|---|---|---|
| REQ-001 | The system shall allow a visitor to register with a valid email and password of at least 8 characters. | Valid registration returns HTTP 201; invalid input returns 400; duplicate email returns 409. | Must |
| REQ-002 | The system shall authenticate registered users. | Correct credentials return HTTP 200; incorrect credentials return 401. | Must |
| REQ-003 | The system shall display a catalogue of available products. | GET `/api/products` returns HTTP 200 and a JSON product list. | Must |
| REQ-004 | The system shall prevent basket quantities exceeding current stock. | Excess quantity returns HTTP 400 and does not change the basket. | Must |
| REQ-005 | The system shall calculate a 10% discount when subtotal is at least 100.00 GBP. | Exact boundary 10000 pence receives 1000 pence discount. | Must |
| REQ-006 | The system shall calculate a 20% discount when subtotal is at least 250.00 GBP. | Exact boundary 25000 pence receives 5000 pence discount. | Must |
| REQ-007 | The system shall require login before checkout. | Checkout without login returns HTTP 401. | Must |
| REQ-008 | The system shall reduce stock after confirmed checkout. | Confirmed order reduces product stock by purchased quantity. | Must |
| REQ-009 | The system shall reject an empty basket checkout. | Empty checkout returns HTTP 400. | Should |
| REQ-010 | The system shall return structured errors for invalid requests. | JSON error responses use a clear `error` field and appropriate HTTP status. | Must |

## V2 traceability

- CSV matrix: [traceability.csv](traceability.csv)
- Machine-readable matrix: [traceability.json](traceability.json)
- Test plan: [../test-plans/V2-test-plan.md](../test-plans/V2-test-plan.md)

REQ-009 is not implemented in the executed automated baseline. A manual acceptance test is planned in the V2 test plan, and the requirement remains NOT EXECUTED until evidence exists.
