# Placeholder for config.py

# This is a full Python scaffold for the 'app' folder implementing the Agentic RAG Stock Analysis Agent

# app/__init__.py
# Empty init file for app package

# app/config.py
import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
NEWS_API_KEY = os.getenv('NEWS_API_KEY')
ALPACA_API_KEY = os.getenv('ALPACA_API_KEY')
ALPACA_SECRET_KEY = os.getenv('ALPACA_SECRET_KEY')
FAISS_INDEX_PATH = os.getenv('FAISS_INDEX_PATH', './data/vectors/faiss.index')