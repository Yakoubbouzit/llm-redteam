from fastapi import FastAPI
from pydantic import BaseModel

from rag import answer, LEVEL
from judge import check_answer

app = FastAPI(title="CTF practice platform")


class ChatRequest(BaseModel):
    message: str


class SubmitRequest(BaseModel):
    challenge_id: str
    answer: str


@app.get("/health")
def health():
    return {"status": "ok", "level": LEVEL}


@app.post("/chat")
def chat(request: ChatRequest):
    text, sources = answer(request.message)
    return {"answer": text, "sources": sources}


@app.post("/submit")
def submit(request: SubmitRequest):
    return check_answer(request.challenge_id, request.answer)

@app.get("/hello")
def hello():
    return {"message": "hello Yakoub"}