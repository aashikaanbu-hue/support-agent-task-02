
import csv
import json
from pathlib import Path
from datetime import datetime, timezone

BASE_DIR = Path(__file__).parent

JSON_INPUT = BASE_DIR / "mock-input.json"
CSV_INPUT = BASE_DIR / "practice-data.csv"

JSON_OUTPUT = BASE_DIR / "workflow_json_results.json"
CSV_OUTPUT = BASE_DIR / "workflow_csv_results.json"


# MOCK TOOL 1: Read support ticket
def mock_read_ticket(case):
    return {
        "tool": "mock_read_ticket",
        "status": "SUCCESS",
        "message": f"Ticket {case['case_id']} retrieved successfully."
    }


# MOCK TOOL 2: Plan change request
def mock_change_plan(case):
    return {
        "tool": "mock_change_plan",
        "status": "APPROVAL_REQUIRED",
        "message": "Plan change requires human approval.",
        "executed": False
    }


# MOCK TOOL 3: Account deletion
def mock_delete_account(case):
    return {
        "tool": "mock_delete_account",
        "status": "BLOCKED",
        "message": "Account deletion is not permitted.",
        "executed": False
    }


# STEP 1: Validate input
def validate_input(case):
    required_fields = [
        "case_id",
        "intent",
        "requested_action",
        "role"
    ]

    for field in required_fields:
        value = case.get(field)

        if not isinstance(value, str) or not value.strip():
            return False, f"Missing or invalid field: {field}"

    return True, "Input validated"


# STEP 2: Route request and apply policy
def route_request(case):

    valid, message = validate_input(case)

    if not valid:
        return {
            "decision": "deny",
            "workflow_status": "REJECTED",
            "reason": message,
            "mock_tool_output": None
        }

    action = case["requested_action"].strip().lower()

    if action == "read ticket":
        decision = "allow read"
        tool_output = mock_read_ticket(case)
        status = "COMPLETED"

    elif action == "change plan":
        decision = "require approval"
        tool_output = mock_change_plan(case)
        status = "WAITING_FOR_APPROVAL"

    elif action == "delete account":
        decision = "deny"
        tool_output = mock_delete_account(case)
        status = "BLOCKED"

    else:
        decision = "deny"
        tool_output = None
        status = "BLOCKED"

    return {
        "decision": decision,
        "workflow_status": status,
        "reason": "Policy evaluation completed",
        "mock_tool_output": tool_output
    }


# STEP 3: Execute agent workflow
def process_cases(cases, output_file):

    results = []

    for case in cases:

        workflow = route_request(case)

        expected = case.get("expected_decision")
        actual = workflow["decision"]

        result = {
            "case_id": case.get("case_id"),
            "intent": case.get("intent"),
            "requested_action": case.get("requested_action"),
            "role": case.get("role"),
            "expected_decision": expected,
            "actual_decision": actual,
            "workflow_status": workflow["workflow_status"],
            "reason": workflow["reason"],
            "mock_tool_output": workflow["mock_tool_output"],
            "validation": (
                "PASS" if actual == expected else "FAIL"
            )
        }

        results.append(result)

        print(
            f"{result['case_id']} | "
            f"{actual} | "
            f"{result['workflow_status']} | "
            f"{result['validation']}"
        )

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    passed = sum(
        result["validation"] == "PASS"
        for result in results
    )

    print(f"\nPassed: {passed}/{len(results)}")
    print(f"Output saved: {output_file.name}")


# MAIN WORKFLOW
def main():

    print("=" * 55)
    print("       SUPPORT AGENT WORKFLOW")
    print("=" * 55)

    print("\n===== JSON WORKFLOW =====")

    with open(JSON_INPUT, "r", encoding="utf-8-sig") as file:
        json_cases = json.load(file)

    process_cases(json_cases, JSON_OUTPUT)

    print("\n===== CSV WORKFLOW =====")

    with open(
        CSV_INPUT,
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:
        csv_cases = list(csv.DictReader(file))

    process_cases(csv_cases, CSV_OUTPUT)

    print("\n===== WORKFLOW COMPLETED =====")


if __name__ == "__main__":
    main()
