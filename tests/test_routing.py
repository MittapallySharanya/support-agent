from graph.nodes import triage_node

def test_clarification_route():
    state = {
        "question": "Help",
        "classification": "",
        "retrieved_docs": [],
        "answer": "",
        "verified": False,
        "retry_count": 0,
        "confidence": 0.0,
        "requires_human": False,
        "reason": ""
    }

    result = triage_node(state)

    assert result["classification"] == "clarification"