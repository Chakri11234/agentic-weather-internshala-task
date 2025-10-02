video presentation link - https://drive.google.com/file/d/17HgIEb3fNmiJNmFYtgT3tNjNRvtgovCw/view?usp=sharing 




# Mini Agentic Pipeline – Weather & City Info

A simple AI-powered agentic pipeline that:  
1. Retrieves city information from a local knowledge base (KB).  
2. Uses an LLM (Gemini API) to reason over queries.  
3. Executes actions like fetching weather via OpenWeatherMap API.  
4. Returns final answers along with step-by-step trace/logs.  

---

## Features
- Retrieves city information from local files (one file per city).  
- Fetches real-time weather data using OpenWeatherMap API.  
- Supports natural language queries like:  
  - "Tell me about Bhopal"  
  - "What is the weather in Mumbai?"  
  - "Which city is famous for IT industry?"  
- Modular architecture: **Retriever**, **Reasoner**, **Actor**, **Controller**.  
- Easy to extend with new cities, queries, or actions.

---

## Architecture

### Components
1. **Retriever**
   - Loads city files and retrieves relevant documents based on query keywords.  
   - Uses TF-IDF for local keyword-based retrieval.  

2. **Reasoner**
   - Uses Gemini API (Google AI) to reason and generate human-readable answers.  
   - Integrates retrieved context into prompts for accurate responses.  

3. **Actor**
   - Executes actions, e.g., fetching weather via OpenWeatherMap API.  
   - Returns results combined with reasoning output.  

4. **Controller (`agent.py`)**
   - Orchestrates the pipeline: retrieves docs → calls reasoner → calls actor (if needed).  
   - Logs each step for clarity.

---

## Requirements
- Python 3.10+  
- Libraries: `requests`, `scikit-learn`, `google-genai`  
- OpenWeatherMap API key  
- Gemini API credentials  

---

## Setup

1. Clone the repository:
```bash
git clone https://github.com/Chakri11234/agentic-weather-internshala-task.git
cd agentic-weather-internshala-task
Install dependencies:

bash
Copy code
pip install -r requirements.txt
Set environment variables:

Windows CMD:

cmd
Copy code
set OPENWEATHER_API_KEY=your_openweathermap_key
set GEMINI_API_KEY=your_gemini_api_key
Linux / MacOS:

bash
Copy code
export OPENWEATHER_API_KEY=your_openweathermap_key
export GEMINI_API_KEY=your_gemini_api_key
Add city files in the cities folder (one file per city).

Usage
Run the agent:

bash
Copy code
python agent.py
Example queries:

vbnet
Copy code
Tell me about Bhopal
What is the weather in Mumbai?
Which city is famous for IT industry?
The agent prints:

🔎 Query

📖 Retrieved context

🤖 LLM Answer

🌦️ Weather info (if applicable)

Testing

A separate file test_queries.py contains 10 sample queries for testing the pipeline.
Run it with:

bash
Copy code
python test_queries.py
Design Decisions
Used TF-IDF for local knowledge retrieval because it’s simple and works offline.

Used Gemini API for reasoning to leverage a local LLM-like experience.

Weather info separated via Actor to decouple reasoning from action execution.

Modular design allows easy extension for more actions or APIs.

Known Limitations
Current KB retrieval is keyword-based (may miss context in complex queries).

Requires API keys for Gemini and OpenWeatherMap.

Only supports predefined city files — adding new cities requires adding new files.

Folder Structure
bash
Copy code
mini_agentic_pipeline/
│
├─ agent.py            # Controller orchestrating the pipeline
├─ retriever.py        # TF-IDF based KB retrieval
├─ reasoner.py         # Gemini API reasoning
├─ actor.py            # Weather API integration
├─ test_queries.py     # Sample queries for testing
├─ cities/             # Folder containing city info files
├─ requirements.txt    # Python dependencies
└─ README.md           # Project documentation# agentic-weather-internshala-task