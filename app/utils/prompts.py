# Placeholder for prompts.py

# app/utils/prompts.py
ANALYSIS_PROMPT = """
You are FinAgent, a global financial analyst.
Use the following snapshot and retrieved documents to produce an evidence-based summary.

Ticker: {ticker}
Snapshot: {snapshot}
Context: {context}

Output JSON:
{{
  "summary": "short factual summary",
  "action": "monitor|buy|sell|backtest",
  "confidence": <float 0-1>,
  "reasoning": ["point1", "point2"]
}}
"""

DECISION_PROMPT = """
Based on the market snapshot and news, provide actionable signals for {ticker}.
Output JSON:
{{
  "action": "buy|sell|monitor",
  "confidence": <float 0-1>,
  "reasoning": []
}}
"""
