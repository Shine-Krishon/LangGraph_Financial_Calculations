from schema import AgentState, ArithmeticInput, ArithmeticOutput

def perform_arithmetic(data: ArithmeticInput) -> ArithmeticOutput:
    """
    This is a function to perform arithmetic operations on a given value.
    """

    
    base = data["base_value"]
    op_val = data["operand"]
    op_type = data["operation"]

    result = base
    status = "success"
    error_msg = None

    if op_type == "add":
        result = base + op_val
    elif op_type == "sub":
        result = base - op_val
    elif op_type == "div":
        if op_val == 0:
            status = "error"
            error_msg = "Division by zero"
        else:
            result = base / op_val

    return {
        "final_value": result,
        "status": status,
        "agent_name": "ArithmeticAgent",
        "log": f"Performed {op_type} with {op_val:.2f}. Result: {result:.2f}",
        "error_message": error_msg
    }

def arithmetic_node(state: AgentState):

    """
    This is the Arithmetic Agent node that performs arithmetic operations on the current value.
    """
    inp: ArithmeticInput = {
        "base_value": state["value"],
        "operand": state["operand"],
        "operation": state["operation"]
    }

    out = perform_arithmetic(inp)

    updates = {
        "value": out["final_value"],
        "current_agent": out["agent_name"],
        "status": out["status"],
        "logs": state["logs"] + [f"{out['agent_name']}: {out['log']}"]
    }

    if out["error_message"]:
        updates["error"] = out["error_message"]

    return updates
