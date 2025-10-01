# retriever.py
from difflib import get_close_matches

class Retriever:
    def __init__(self, docs):
        self.docs = docs

    def retrieve(self, query, top_k=2):
        texts = [doc["text"] for doc in self.docs]
        matches = get_close_matches(query, texts, n=top_k, cutoff=0.3)
        return [doc for doc in self.docs if doc["text"] in matches]
