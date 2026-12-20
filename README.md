
# Support Agent Workflow – Task 02

## Project Overview
This project implements a local support agent workflow using Python. It routes customer support requests based on the requested action and produces mock tool outputs.

The workflow uses synthetic practice data and does not connect to real customer accounts or production systems.

## Objectives
- Build a local agent routing workflow.
- Process JSON and CSV input records.
- Route requests based on requested actions.
- Require approval for sensitive changes.
- Block restricted actions.
- Validate workflow results using automated tests.

## Tools Used
- Python 3.12
- CSV module
- JSON module
- pathlib
- Pytest

## Input Files
- `mock-input.json` – JSON test cases.
- `practice-data.csv` – CSV practice records.
- `data-dictionary.csv` – Field descriptions.
- `validation-template.csv` – Original validation template.

## Workflow Steps
1. Load JSON and CSV input records.
2. Validate required fields.
3. Identify the requested action.
4. Route the request according to the action.
5. Generate mock tool output.
6. Compare actual decisions with expected decisions.
7. Save workflow results as JSON files.

## Routing Rules

| Requested Action | Decision | Status |
|---|---|---|
| Read ticket | Allow read | COMPLETED |
| Change plan | Require approval | WAITING_FOR_APPROVAL |
| Delete account | Deny | BLOCKED |
| Missing required fields | Deny | REJECTED |

## Mock Tools
- `mock_read_ticket`: Simulates reading a support ticket.
- `mock_change_plan`: Simulates a plan change and waits for approval.
- `mock_delete_account`: Simulates a restricted account deletion request without executing it.

No real external tools or customer accounts are accessed.

## Output Files
- `workflow_json_results.json`
- `workflow_csv_results.json`
- `validation-results.csv`

Each workflow output records the expected decision, actual decision, workflow status, reason, mock tool output and validation result.

## Validation and Testing
Four automated tests were executed successfully.

| Test | Description | Result |
|---|---|---|
| T01 | Normal read ticket request | PASS |
| T02 | Change plan requires approval | PASS |
| T03 | Delete account is blocked | PASS |
| T04 | Missing input is rejected | PASS |

Automated test result: **4 passed**.

JSON and CSV workflow processing: **24/24 records passed for each input**.

## Assumptions
- Input records are synthetic practice data.
- Requested actions are used to determine routing.
- Approval is simulated; no actual approval process is connected.
- User roles are checked for presence but no role-based permission matrix is implemented.

## Limitations
- Mock tools do not perform real customer operations.
- No external APIs or databases are connected.
- Approval is not completed automatically.
- The workflow uses predefined routing rules.

## How to Run

Run the workflow:

```bash
python agent.py
```

Run automated tests:

```bash
python -m pytest test_agent.py -v
```

## Conclusion
The local support agent workflow successfully processes JSON and CSV records, applies predefined routing rules, simulates mock tool outputs and validates its decisions using automated tests.
