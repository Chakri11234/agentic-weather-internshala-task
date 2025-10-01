import os
import google.generativeai as genai
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Local fallback TF-IDF reasoner
class LocalReasoner:
    def __init__(self, docs):
        self.docs = docs
        self.vectorizer = TfidfVectorizer()
        self.tfidf_matrix = self.vectorizer.fit_transform([d["text"] for d in docs])

    def reason(self, query):
        query_vec = self.vectorizer.transform([query])
        sims = cosine_similarity(query_vec, self.tfidf_matrix).flatten()
        best_idx = sims.argmax()
        return self.docs[best_idx]["text"]

# Gemini API wrapper
class GeminiReasoner:
    def __init__(self):
        api_key = os.environ.get("GEMINI_API_KEY")  # ✅ secure access
        if api_key:
            genai.configure(api_key=api_key)
            self.available = True
        else:
            self.available = False
        self.fallback = None

    def set_fallback(self, fallback_reasoner):
        self.fallback = fallback_reasoner

    def reason(self, query, context=""):
        if self.available:
            try:
                response = genai.generate_text(
                    model="gemini-prototype",
                    prompt=f"Context: {context}\nQuestion: {query}"
                )
                return response.text
            except Exception as e:
                return f"Error using Gemini API: {e}"
        elif self.fallback:
            return self.fallback.reason(query)
        else:
            return "No reasoning method available."
