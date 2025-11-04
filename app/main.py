# Placeholder for main.py

# app/main.py
from fastapi import FastAPI
from pydantic import BaseModel
from app.graph_builder import rag_stock_graph

app = FastAPI(title="Agentic RAG Stock Agent")

class Query(BaseModel):
    ticker: str
    question: str

@app.post('/analyze')
def analyze(q: Query):
    result = rag_stock_graph.invoke({"ticker": q.ticker, "question": q.question})
    return result

@app.get('/health')
def health():
    return {"status": "ok"}
