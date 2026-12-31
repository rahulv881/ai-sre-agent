"""Bounded incident graph. No mutating tools, credentials, network or shell."""
from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from src.mvp import investigate


class IncidentState(TypedDict, total=False):
    incident: str
    service: str
    result: dict


def build_graph():
    def triage(state: IncidentState) -> dict:
        return {"result": investigate(state["incident"], state["service"])}

    def review(state: IncidentState) -> dict:
        result = dict(state["result"])
        # A recommendation is never an execution authorization.
        result["approval_required_for_mutations"] = True
        result["executed"] = False
        return {"result": result}

    graph = StateGraph(IncidentState)
    graph.add_node("triage_read_only", triage)
    graph.add_node("approval_boundary", review)
    graph.add_edge(START, "triage_read_only")
    graph.add_edge("triage_read_only", "approval_boundary")
    graph.add_edge("approval_boundary", END)
    return graph.compile()


GRAPH = build_graph()


def run_investigation(incident: str, service: str) -> dict:
    return GRAPH.invoke({"incident": incident, "service": service}, config={"recursion_limit": 5})["result"]
