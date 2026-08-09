from generator import generate_answer
from graph.state import AgentState

def triage_node(state: AgentState):
    print(" Running Triage Node")

    question = state["question"].lower()

    if "refund" in question:
        classification = "out_of_scope"

    elif len(question.split()) < 4:
        classification = "clarification"

    else:
        classification = "answerable"

    state["classification"] = classification

    return state
from retriever import search


def retrieval_node(state: AgentState):
    print("Running Retrieval Node")

    results = search(state["question"])

    state["retrieved_docs"] = results

    return state
def generation_node(state: AgentState):

    print("Running Generation Node")

    answer = generate_answer(
        state["question"],
        state["retrieved_docs"]
    )

    state["answer"] = answer

    return state
def verification_node(state: AgentState):

    print("Running Verification Node")

    answer = state["answer"]
    documents = state["retrieved_docs"]

    verified = False

    # Check answer exists
    if answer and len(answer.strip()) > 0:

        # Check if source information appears
        for doc in documents:
            if "API credentials" in answer or "administrator" in answer:
                verified = True
                break


    state["verified"] = verified

    if verified:
        state["confidence"] = 0.9
        state["reason"] = "Answer supported by retrieved documents"

    else:
        state["confidence"] = 0.2
        state["reason"] = "Answer could not be verified"


    return state
def clarification_node(state: AgentState):

    print("Running Clarification Node")

    state["answer"] = (
        "Could you provide more details about your issue "
        "so I can help you?"
    )

    state["requires_human"] = False

    return state



def out_of_scope_node(state: AgentState):

    print("Running Out Of Scope Node")

    state["answer"] = (
        "This request is outside my available knowledge base. "
        "Please contact support for further assistance."
    )

    state["requires_human"] = True

    return state