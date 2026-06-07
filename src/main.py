
from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI(title="Enterprise RAG")

class Question(BaseModel):
    question:str

@app.get("/health")
def health():
    return {"status":"up"}

@app.post("/ask")
def ask(q:Question):
    return {"answer":f"Sample RAG response for: {q.question}"}
