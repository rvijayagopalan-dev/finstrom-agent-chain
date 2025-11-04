# app/agents/decision_agent.py
from langchain.chat_models import ChatOpenAI
import json
from app.utils.prompts import DECISION_PROMPT
class DecisionNode:
    def __init__(self):
        self.llm = ChatOpenAI(model='gpt-4o-mini', temperature=0)
    
    def run(self, state):
        ticker = state['ticker']
        snapshot = state.get('market_snapshot', {})
        news = state.get('news_buffer', [])
        prompt = DECISION_PROMPT.format(ticker=ticker, snapshot=snapshot, context=' '.join([n['title'] for n in news]))
        resp = self.llm.invoke(prompt)
        try:
            parsed = json.loads(resp.content[resp.content.find('{'):])
        except:
            parsed = {'action':'monitor', 'confidence':0, 'reason':'parse error'}
        state['decision'] = parsed
        return state