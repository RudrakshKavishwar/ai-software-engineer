from langgraph.graph import StateGraph, END

from app.graph.state import AgentState
from app.graph.supervisor import Supervisor

from app.agents.planner_agent import PlannerAgent
from app.agents.coding_agent import CodingAgent

# Initialize Agents
supervisor = Supervisor()
planner = PlannerAgent()
coding = CodingAgent()


# -----------------------------
# Nodes
# -----------------------------
def supervisor_node(state: AgentState):
    decision = supervisor.decide(state["query"])
    state["agent"] = decision.strip()
    return state


def planner_node(state: AgentState):
    answer = planner.create_plan(state["query"])
    state["response"] = answer
    return state


def coding_node(state: AgentState):
    answer = coding.generate_code(state["query"])
    state["response"] = answer
    return state


# -----------------------------
# Build Graph
# -----------------------------
builder = StateGraph(AgentState)

builder.add_node("Supervisor", supervisor_node)
builder.add_node("Planner", planner_node)
builder.add_node("Coding", coding_node)

builder.set_entry_point("Supervisor")


# -----------------------------
# Router
# -----------------------------
def router(state: AgentState):

    agent = state["agent"].strip().lower()

    if "planner" in agent:
        return "Planner"

    if "coding" in agent:
        return "Coding"

    return END


builder.add_conditional_edges(
    "Supervisor",
    router
)

builder.add_edge("Planner", END)
builder.add_edge("Coding", END)

graph = builder.compile()