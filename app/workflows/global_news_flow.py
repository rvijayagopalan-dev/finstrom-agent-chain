# Placeholder for global_news_flow.py

# app/workflows/global_news_flow.py
from app.agents.news_agent import NewsNode
from app.agents.analysis_agent import AnalysisNode
from app.agents.decision_agent import DecisionNode

class GlobalNewsFlow:
    def __init__(self):
        self.news_node = NewsNode()
        self.analysis_node = AnalysisNode()
        self.decision_node = DecisionNode()

    def run(self, state):
        state = self.news_node.run(state)
        state = self.analysis_node.run(state)
        state = self.decision_node.run(state)
        return state

