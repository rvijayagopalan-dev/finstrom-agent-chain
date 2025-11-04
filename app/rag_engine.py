# Placeholder for rag_engine.py

# app/rag_engine.py
from app.utils.vector_utils import VectorStore
from app.utils.prompts import ANALYSIS_PROMPT
from langchain.chat_models import ChatOpenAI
import json

class RAGEngine:
    def __init__(self):
        self.vector_store = VectorStore()
        self.llm = ChatOpenAI(model='gpt-4o-mini', temperature=0)

    def run(self, ticker: str, question: str, market_snapshot: dict, docs: list):
        context = "\n".join([f"[{i}] {d['text'][:300]}" for i, d in enumerate(docs)])
        prompt = ANALYSIS_PROMPT.format(ticker=ticker, snapshot=market_snapshot, context=context)
        resp = self.llm.invoke(prompt)
        try:
            parsed = json.loads(resp.content[resp.content.find('{'):])
        except:
            parsed = {"summary":"", "action":"monitor", "confidence":0}
        return parsed
