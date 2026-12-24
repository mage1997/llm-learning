"""A tiny FastAPI app used by tests."""
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Ask(BaseModel):
    question: str

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/echo")
def echo(body: Ask):
    return {"question": body.question}
