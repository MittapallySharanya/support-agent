from langgraph.graph import StateGraph, END

from graph.state import AgentState

from graph.nodes import (
    triage_node,
    retrieval_node,
    generation_node,
    verification_node,
    clarification_node,
    out_of_scope_node
)


builder = StateGraph(AgentState)


# Add nodes

builder.add_node(
    "triage",
    triage_node
)

builder.add_node(
    "retrieval",
    retrieval_node
)

builder.add_node(
    "generation",
    generation_node
)

builder.add_node(
    "verification",
    verification_node
)

builder.add_node(
    "clarification",
    clarification_node
)

builder.add_node(
    "out_of_scope",
    out_of_scope_node
)


# Entry

builder.set_entry_point("triage")


# Conditional routing function

def route_question(state):

    if state["classification"] == "answerable":
        return "retrieval"

    elif state["classification"] == "clarification":
        return "clarification"

    elif state["classification"] == "out_of_scope":
        return "out_of_scope"

    else:
        return "out_of_scope"



builder.add_conditional_edges(
    "triage",
    route_question
)


# Main answer flow

builder.add_edge(
    "retrieval",
    "generation"
)


builder.add_edge(
    "generation",
    "verification"
)


def verification_route(state):

    if state["verified"]:
        return "end"

    elif state["retry_count"] < 1:
        state["retry_count"] += 1
        return "retry"

    else:
        return "end"



builder.add_conditional_edges(
    "verification",
    verification_route,
    {
        "retry": "generation",
        "end": END
    }
)


# Other routes

builder.add_edge(
    "clarification",
    END
)


builder.add_edge(
    "out_of_scope",
    END
)


graph = builder.compile()