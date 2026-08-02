from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from rag import retrieve

print("Loading FLAN-T5...")

model_name = "google/flan-t5-base"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

def generate_answer(user_question):

    results = retrieve(user_question, top_k=3)

    context = ""

    for i, r in enumerate(results, start=1):
        context += (
            f"Document {i}\n"
            f"Question: {r['question']}\n"
            f"Answer: {r['answer']}\n\n"
        )

    prompt = f"""
You are an AI Helpdesk Assistant.

Instructions:
- Answer ONLY using the information in the retrieved documents.
- Do not invent new information.
- If the answer is not available, reply:
  "I couldn't find the answer in the knowledge base."

Retrieved Documents:

{context}

User Question:
{user_question}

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

    return tokenizer.decode(outputs[0], skip_special_tokens=True)