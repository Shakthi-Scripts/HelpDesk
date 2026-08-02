from fastapi import FastAPI
from pydantic import BaseModel
from app.generator import generate_answer

app = FastAPI(
    title="Helpdesk RAG Chatbot",
    description="AI-powered Helpdesk using FAISS + Sentence Transformers + FLAN-T5",
    version="1.0"
)


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def root():
    return {
        "status": "running",
        "message": "Helpdesk RAG API is running successfully"
    }


@app.post("/ask")
def ask(request: QuestionRequest):

    response = generate_answer(request.question)

    return response