# Placeholder for graph_builder.py

# app/graph_builder.py
from langgraph.graph import Graph, Node
from langgraph.prebuilt import SequentialChain
from app.agents.stock_agent import StockNode
from app.agents.news_agent import NewsNode
from app.agents.analysis_agent import AnalysisNode
from app.agents.decision_agent import DecisionNode

# Create nodes
stock_node = Node(name="stock_agent", func=StockNode().run)
news_node = Node(name="news_agent", func=NewsNode().run)
analysis_node = Node(name="analysis_agent", func=AnalysisNode().run)
decision_node = Node(name="decision_agent", func=DecisionNode().run)

# Build graph
graph = Graph()
graph.add_nodes([stock_node, news_node, analysis_node, decision_node])

# Connect nodes
graph.add_edge("stock_agent", "analysis_agent")
graph.add_edge("news_agent", "analysis_agent")
graph.add_edge("analysis_agent", "decision_agent")

graph.set_entry_point(["stock_agent", "news_agent"])

rag_stock_graph = SequentialChain(graph)
