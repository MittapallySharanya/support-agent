from typing import TypedDict, List, Dict

class AgentState(TypedDict):
    question: str
    classification: str
    retrieved_docs: List[Dict]
    answer: str
    verified: bool
    retry_count: int
    confidence: float
    requires_human: bool
    reason: str