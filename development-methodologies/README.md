# Development Methodologies and Testing

## Agile

Agile work is delivered in short increments. Testing is continuous, with automated tests running for each increment and manual acceptance tests used to confirm user experience.

## Scrum

A Scrum team plans testing in backlog refinement and sprint planning, validates acceptance criteria during the sprint, and includes test evidence in sprint review and retrospective decisions.

## Kanban

Kanban may visualise testing states such as Planned, In Test, Blocked, Failed and Done. The board should limit work in progress and expose test bottlenecks rather than treating test completion as only a final event.

## Waterfall

In a Waterfall lifecycle, testing activities occur after the relevant implementation phase. This laboratory is suited to stage-gate test plans, formal expected results and independent verification, although late defect discovery can increase cost.

## Relationship to Unit 13 testing

| Methodology | Testing emphasis | Typical evidence |
|---|---|---|
| Agile | Continuous feedback and changing requirements | CI runs, fast unit/API tests, acceptance stories |
| Scrum | Sprint-level quality goals and ceremonies | Sprint test plan, defects, review evidence |
| Kanban | Flow, bottlenecks and work in progress | Board states, cycle time, blocked tests |
| Waterfall | Sequenced verification against baselines | Signed test plans, formal cases, audit trail |
