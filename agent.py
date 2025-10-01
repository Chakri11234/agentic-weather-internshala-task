# agent.py
import os
from retriever import Retriever
from reasoner import LocalReasoner, GeminiReasoner
from actor import get_weather

# Load all city files dynamically
city_docs = []
city_folder = "C:/Users/CHAKRI/Desktop/mini_agentic_pipeline/docs"  # Folder containing city text files
for filename in os.listdir(city_folder):
    if filename.endswith(".txt"):
        city_name = filename.replace(".txt", "")
        with open(os.path.join(city_folder, filename), "r", encoding="utf-8") as f:
            city_docs.append({"text": f.read(), "city": city_name})

retriever = Retriever(city_docs)

# Setup reasoners
local_reasoner = LocalReasoner(city_docs)
gemini_reasoner = GeminiReasoner()
gemini_reasoner.set_fallback(local_reasoner)

def run_pipeline(query):
    print(f"🔎 Query: {query}")
    
    # Step 1: Retrieve relevant docs
    retrieved_docs = retriever.retrieve(query)
    if retrieved_docs:
        context = " ".join([d["text"] for d in retrieved_docs])
    else:
        context = ""
    print("📖 Retrieved context:", context or "No relevant docs found.")

    # Step 2: Reason
    answer = gemini_reasoner.reason(query, context)

    # Step 3: Check if query asks about weather
    # Step 3: Check if query asks about weather
    if "weather" in query.lower():
        city_found = None
        for doc in city_docs:
            city = doc["city"]
            if city.lower() in query.lower():
                city_found = city
                break

        if city_found:
            try:
                weather_info = get_weather(city_found)
                answer += f"\n🌦️ Weather in {city_found}: {weather_info}"
            except:
                answer += f"\n🌦️ Weather info not found for {city_found}."
        else:
            answer += f"\n🌦️ Weather info not found."


    print("🤖 Answer:", answer)
    print("-" * 60)
    return answer

# Example run
from test_queries import queries

for q in queries:
    run_pipeline(q)
    print("-" * 50)

