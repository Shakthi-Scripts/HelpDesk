from fastapi import FastAPI
from pydantic import BaseModel

from app.generator import generate_answer

app = FastAPI(
    title="Helpdesk RAG Chatbot",
    version="1.0.0"
)


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "Helpdesk RAG API is running."
    }


@app.post("/ask")
def ask(request: QuestionRequest):
    return generate_answer(request.question)