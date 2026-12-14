# Advanced testing laboratory

## Exercise 1: Combined evidence
Run Unit 13 combined evidence from Actions. Download the artifact and inspect combined.xlsx and Unit13_Master_Test_Evidence.xlsx. Check which frameworks actually produced evidence. A missing report is not a pass.

## Exercise 2: Controlled defects
Run Unit 13 controlled regression lab manually. Compare baseline and mutated XML and logs. A mutation killed by a failing assertion demonstrates detection; investigate failures to distinguish assertions from environment problems. A surviving mutation suggests a test gap. The main application remains unchanged.

## Exercise 3: Dashboard
Open dashboard/index.html locally. Import combined.json and history.json from their respective artifacts. Explain the distribution of outcomes and recommend additional tests.

## Exercise 4: Student evidence
Complete the master test plan with requirement IDs, inputs, expected outcomes and reproduction steps before executing tests. Record actual outcomes and evidence references afterwards. Complete acceptance and usability tests with human participants and synthetic data. Explain skipped or unexecuted cases. Do not treat historical traceability statuses as current execution results.

## Limitations
The workbook includes blank student templates, not completed assessment evidence. Regression history is currently per experiment, not persistent across commits. Performance and security evidence require separate manual workflow execution. SOAP, full mutation frameworks and AI assistance remain future work.
