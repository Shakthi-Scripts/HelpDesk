from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from app.config import GENERATOR_MODEL
from app.retriever import retrieve

print("Loading generator model...")

tokenizer = AutoTokenizer.from_pretrained(GENERATOR_MODEL)
model = AutoModelForSeq2SeqLM.from_pretrained(GENERATOR_MODEL)

print("Generator loaded.")


def generate_answer(question: str):

    docs = retrieve(question)

    if not docs:
        return {
            "question": question,
            "category": "Unknown",
            "confidence": 0,
            "generated_answer": "Sorry, I couldn't find a relevant answer.",
            "retrieved_documents": []
        }

    context = ""

    for doc in docs:
        context += (
            f"Question: {doc['question']}\n"
            f"Answer: {doc['answer']}\n\n"
        )

    prompt = f"""
You are an AI Helpdesk Assistant.

Answer ONLY using the information below.

Context:

{context}

User Question:
{question}

Answer:
"""

    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True,
        max_length=512
    )

    outputs = model.generate(
        **inputs,
        max_new_tokens=60,
        do_sample=False
    )

    answer = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )

    return {
        "question": question,
        "category": docs[0]["category"],
        "confidence": docs[0]["confidence"],
        "generated_answer": answer,
        "retrieved_documents": docs
    }