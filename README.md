# Local-First Support Agent Network

## Overview

This project implements a Local-First Support Agent Network using LangGraph and locally running Hugging Face models. The workflow classifies support requests, retrieves relevant information from a local knowledge base, generates responses using a local language model, and verifies the generated answer before returning it.

No remote language model APIs are used.

---

## Features

* Local Hugging Face embedding model
* Local Hugging Face language model
* LangGraph orchestration
* Typed shared state
* Conditional routing
* Verification node
* Source references
* Structured JSON output

---

## Workflow

```
User Question
      |
      v
Triage
      |
      +-----------------------+
      |                       |
Answerable             Clarification
      |                       |
Retrieval              Ask for Details
      |
Generation
      |
Verification
      |
      v
Return JSON Response

Out-of-Scope
      |
Safe Response
```

---

## Models Used

### Embedding Model

* sentence-transformers/all-MiniLM-L6-v2

### Language Model

* TinyLlama/TinyLlama-1.1B-Chat-v1.0

Both models are downloaded from Hugging Face and run locally.

---

## Technologies

* Python
* LangGraph
* Hugging Face Transformers
* Sentence Transformers
* FAISS
* PyTorch

---

## Folder Structure

```
support-agent/

│── data/
│   ├── kb/
│   └── resolved_cases.json
│
│── graph/
│   ├── nodes.py
│   ├── state.py
│   └── workflow.py
│
│── tests/
│
│── generator.py
│── retriever.py
│── verifier.py
│── main.py
│── requirements.txt
│── README.md
```

---

## Installation

Create a virtual environment.

```
python -m venv venv
```

Activate it.

Windows:

```
venv\Scripts\activate
```

Install dependencies.

```
pip install -r requirements.txt
```

Run the application.

```
python main.py
```

---

## Sample Questions

* Can a read-only user create API credentials?
* My scheduled exports stopped after changing my workspace timezone.
* Help
* Write a refund for my subscription.

---

## Output Format

```json
{
  "classification": "answerable",
  "answer": "...",
  "sources": [
    {
      "document": "users.md"
    }
  ],
  "confidence": 0.90,
  "requires_human": false,
  "reason": "Answer supported by retrieved documents"
}
```

---

## Hardware Used

CPU: Intel Processor

RAM: 8 GB

GPU: None

Operating System: Windows 11

---

## AI Assistance Disclosure

OpenAI ChatGPT was used as a coding assistant for implementation guidance, debugging, and documentation. All code was reviewed, executed, and tested locally before submission.
