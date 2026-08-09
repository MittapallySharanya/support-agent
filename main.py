from graph.workflow import graph
import json

question = input("Enter your question: ")

state = {
    "question": question,
    "classification": "",
    "retrieved_docs": [],
    "answer": "",
    "verified": False,
    "retry_count": 0,
    "confidence": 0.0,
    "requires_human": False,
    "reason": ""
}

# Run the graph
result = graph.invoke(state)

output = {
    "classification": result["classification"],
    "answer": result["answer"],
    "sources": [
        {
            "document": doc["document"]
        }
        for doc in result["retrieved_docs"]
    ],
    "confidence": result["confidence"],
    "requires_human": result["requires_human"],
    "reason": result["reason"]
}

print("\nFinal Output:")
print(json.dumps(output, indent=4))