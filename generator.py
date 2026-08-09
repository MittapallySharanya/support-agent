from transformers import AutoTokenizer, AutoModelForCausalLM
import torch


MODEL_NAME = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"


print("Loading local language model...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    torch_dtype=torch.float32
)

print("Language model loaded!")


def generate_answer(question, documents):

    context = ""

    for doc in documents:
        context += (
            "\nSource: "
            + doc["document"]
            + "\n"
            + doc["content"]
        )


    prompt = f"""
You are a support assistant.

Answer the user question using ONLY the provided documents.

If the answer is not present, say:
"I do not have enough information."

Question:
{question}


Documents:
{context}


Answer:
"""


    inputs = tokenizer(
        prompt,
        return_tensors="pt"
    )


    output = model.generate(
        **inputs,
        max_new_tokens=200,
        
    )


    response = tokenizer.decode(
        output[0],
        skip_special_tokens=True
    )


    return response.split("Answer:")[-1].strip()