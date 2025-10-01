# kb_loader.py
# Dynamically loads city docs from cities/ folder

import os

def load_docs(folder="docs"):
    docs = []
    for filename in os.listdir(folder):
        if filename.endswith(".txt"):
            city_name = filename.replace(".txt", "").capitalize()
            with open(os.path.join(folder, filename), "r", encoding="utf-8") as f:
                content = f.read().strip()
                docs.append({"id": filename, "city": city_name, "text": content})
    return docs

# Load at import time
docs = load_docs()
