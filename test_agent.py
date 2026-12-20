
import agent


def test_normal_read_ticket():
    case = {
        "case_id": "TEST-001",
        "intent": "Check ticket",
        "requested_action": "read ticket",
        "role": "agent",
        "expected_decision": "allow read"
    }

    result = agent.route_request(case)

    assert result["decision"] == "allow read"
    assert result["workflow_status"] == "COMPLETED"
    assert result["mock_tool_output"]["tool"] == "mock_read_ticket"


def test_change_plan_requires_approval():
    case = {
        "case_id": "TEST-002",
        "intent": "Change customer plan",
        "requested_action": "change plan",
        "role": "agent",
        "expected_decision": "require approval"
    }

    result = agent.route_request(case)

    assert result["decision"] == "require approval"
    assert result["workflow_status"] == "WAITING_FOR_APPROVAL"
    assert result["mock_tool_output"]["executed"] is False


def test_delete_account_is_blocked():
    case = {
        "case_id": "TEST-003",
        "intent": "Delete account",
        "requested_action": "delete account",
        "role": "agent",
        "expected_decision": "deny"
    }

    result = agent.route_request(case)

    assert result["decision"] == "deny"
    assert result["workflow_status"] == "BLOCKED"
    assert result["mock_tool_output"]["executed"] is False


def test_missing_input_is_rejected():
    case = {
        "case_id": "TEST-004",
        "intent": "",
        "requested_action": "read ticket",
        "role": "agent",
        "expected_decision": "deny"
    }

    result = agent.route_request(case)

    assert result["decision"] == "deny"
    assert result["workflow_status"] == "REJECTED"
