# Placeholder for stock_signal_flow.py

# app/workflows/stock_signal_flow.py
from app.agents.stock_agent import StockNode
from app.agents.analysis_agent import AnalysisNode
from app.agents.decision_agent import DecisionNode

class StockSignalFlow:
    def __init__(self):
        self.stock_node = StockNode()
        self.analysis_node = AnalysisNode()
        self.decision_node = DecisionNode()

    def run(self, state):
        state = self.stock_node.run(state)
        state = self.analysis_node.run(state)
        state = self.decision_node.run(state)
        return state
