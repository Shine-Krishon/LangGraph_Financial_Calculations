from schema import AgentState, PercentageInput, PercentageOutput

def calculate_percentage(data: PercentageInput) -> PercentageOutput:

    """
    This is a function to calculate the percentage of a given value.

    """
    val = data["value"]
    pct = data["percentage"]
    result = val * (pct / 100.0)

    return {
        "calculated_amount": result,
        "status": "success",
        "agent_name": "PercentageAgent",
        "log": f"Calculated {pct}% of {val:.2f} = {result:.2f}"
    }

def percentage_node(state: AgentState):
    """
    This is the Percentage Agent node that calculates the percentage of the current value.
    """
    inp: PercentageInput = {
        "value": state["value"],
        "percentage": state["percentage_input"]
    }

    out = calculate_percentage(inp)

    return {
        "operand": out["calculated_amount"],
        "current_agent": out["agent_name"],
        "status": out["status"],
        "logs": state["logs"] + [f"{out['agent_name']}: {out['log']}"]
    }
