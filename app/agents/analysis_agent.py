# Placeholder for analysis_agent.py

# app/agents/analysis_agent.py
from app.rag_engine import RAGEngine
class AnalysisNode:
    def __init__(self):
        self.engine = RAGEngine()

    def run(self, state):
        ticker = state['ticker']
        snapshot = state.get('market_snapshot', {})
        docs = state.get('news_buffer', [])
        analysis = self.engine.run(ticker, 'Summarize news and market data', snapshot, docs)
        state['analysis'] = analysis
        return state
