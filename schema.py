from typing import TypedDict, Literal, List, Optional

"""
This module defines the data schemas for the shared state.
Also has schemas for inputs & outputs for the three agents.

"""

class AgentState(TypedDict):
    value: float
    percentage_input: float
    operand: float
    operation: Literal["add", "sub", "div"]
    current_agent: str
    status: str
    logs: List[str]
    error: Optional[str]

class PercentageInput(TypedDict):
    value: float
    percentage: float

class PercentageOutput(TypedDict):
    calculated_amount: float
    status: Literal["success", "error"]
    agent_name: str
    log: str

class ArithmeticInput(TypedDict):
    base_value: float
    operand: float
    operation: Literal["add", "sub", "div"]

class ArithmeticOutput(TypedDict):
    final_value: float
    status: Literal["success", "error"]
    agent_name: str
    log: str
    error_message: Optional[str]

class AuditInput(TypedDict):
    value_to_check: float
    previous_status: str

class AuditOutput(TypedDict):
    verified_status: Literal["success", "fail"]
    agent_name: str
    log: str
