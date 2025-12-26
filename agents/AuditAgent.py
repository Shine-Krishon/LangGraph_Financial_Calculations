from schema import AgentState, AuditInput, AuditOutput

def perform_audit(data: AuditInput) -> AuditOutput:

    """
    This is a function to perform an audit check on the current value.
    
    """
    val = data["value_to_check"]
    prev_status = data["previous_status"]

    if prev_status == "error":
        status = "fail"
        log = "Audit Failed due to previous error."
    elif val < 0:
        status = "fail"
        log = "Audit Failed: Negative value detected."
    else:
        status = "success"
        log = "Audit Passed: Value is valid."

    return {
        "verified_status": status,
        "agent_name": "AuditAgent",
        "log": log
    }

def audit_node(state: AgentState):

    """

    This is the Audit Agent node that verifies the current value.
    
    """
    inp: AuditInput = {
        "value_to_check": state["value"],
        "previous_status": state["status"]
    }

    out = perform_audit(inp)

    return {
        "value": state["value"],
        "status": out["verified_status"],
        "current_agent": out["agent_name"],
        "logs": state["logs"] + [f"{out['agent_name']}: {out['log']}"]
    }
