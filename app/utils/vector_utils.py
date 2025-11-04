# Placeholder for vector_utils.py

# app/utils/vector_utils.py
from langchain.vectorstores import FAISS
from langchain.embeddings import OpenAIEmbeddings
import os

class VectorStore:
    def __init__(self):
        embed = OpenAIEmbeddings()
        path = os.getenv('FAISS_INDEX_PATH', './data/vectors/faiss_store')
        self.db = FAISS.load_local(path, embed) if os.path.exists(path) else FAISS.from_texts([], embed)

    def retrieve(self, query, k=5):
        return self.db.similarity_search(query, k=k)

    def add_texts(self, texts):
        self.db.add_texts(texts)

    def save(self):
        self.db.save_local(os.getenv('FAISS_INDEX_PATH', './data/vectors/faiss_store'))
        return {"status": "saved"} 
        #return {"ticker": state['ticker'], "price": 150.0, "volume  : 1200}