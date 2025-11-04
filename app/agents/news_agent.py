# Placeholder for news_agent.py

# app/agents/news_agent.py
class NewsNode:
    def run(self, state):
        ticker = state['ticker']
        state['news_buffer'] = [{'title': f'{ticker} headline', 'description': 'sample description'}]
        return state
