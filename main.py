

"""
Github Repository: 
Requirements to run the code:

        langgraph

"""


from langgraph.graph import StateGraph, START, END
from schema import AgentState
from agents.PercentageAgent import percentage_node
from agents.ArithmeticAgent import arithmetic_node
from agents.AuditAgent import audit_node

def run():
    """
    This is the Coordinator function that sets the data flow graph and runs the agents in sequence.
    
    """
    graph = StateGraph(AgentState)

    graph.add_node("percentage", percentage_node)
    graph.add_node("arithmetic", arithmetic_node)
    graph.add_node("audit", audit_node)

    graph.add_edge(START, "percentage")
    graph.add_edge("percentage", "arithmetic")
    graph.add_edge("arithmetic", "audit")
    graph.add_edge("audit", END)

    app = graph.compile()

    """"
    Get user inputs for the intial value, percentage and the number of years.

    """

    try:
        val = float(input("Enter Value (Default - 1000): "))
        if val < 0:
            raise ValueError
    except ValueError:
        print("Invalid input for Value, Using the default value 1000.")
        val = 1000.0
    try:
        pct = float(input("Enter Percentage (Default - 10): "))
        if pct < 0 or pct > 100:
            raise ValueError
    except ValueError:
        print("Invalid input for Percentage, Using the default value 10.")
        pct = 10.0
    try:
        years = int(input("Enter Years (Default - 5): "))
        if years < 0:
            raise ValueError
    except ValueError:
        print("Invalid input for Years, Using the default value 5.")
        years = 5

    initial_state: AgentState = {
        "value": val,
        "percentage_input": pct,
        "operand": 0.0,
        "operation": "add",
        "current_agent": "start",
        "status": "start",
        "logs": [],
        "error": None
    }

    state = initial_state

    for year in range(1, years + 1):
        print(f"\n--- Year {year} ---")

        old_log_count = len(state["logs"])

        for step in app.stream(state):
            for _, updated_state in step.items():
                state = {**state, **updated_state}

        for i in range(old_log_count, len(state["logs"])):
            print(state["logs"][i])

        print(f"\nYear {year} -> {state['value']:.2f}")

        if state["status"] != "success":
            break

    print(f"\nFinal Value: {state['value']:.2f}")

if __name__ == "__main__":
    run()
