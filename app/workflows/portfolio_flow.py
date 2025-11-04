# Placeholder for portfolio_flow.py

# app/workflows/portfolio_flow.py
from app.agents.stock_agent import StockNode
from app.agents.news_agent import NewsNode
from app.agents.analysis_agent import AnalysisNode
from app.agents.decision_agent import DecisionNode

class PortfolioFlow:
    def __init__(self):
        self.stock_node = StockNode()
        self.news_node = NewsNode()
        self.analysis_node = AnalysisNode()
        self.decision_node = DecisionNode()

    def run(self, tickers):
        results = {}
        for ticker in tickers:
            state = {"ticker": ticker}
            state = self.stock_node.run(state)
            state = self.news_node.run(state)
            state = self.analysis_node.run(state)
            state = self.decision_node.run(state)
            results[ticker] = state
        return results