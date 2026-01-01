# Multi-Agent AI System

This project implements a multi-agent AI system using LangGraph, FastAPI, and Streamlit.
A manager agent dynamically routes user inputs to specialized agents for document processing,
question answering, and internet-based information retrieval.

The system is designed to be modular, fault-tolerant, and easy to run locally.

---

## What This Project Does

- Uses a Manager Agent to decide which agents should run
- Executes multiple agents in parallel using LangGraph
- Supports:
  - Document summarization
  - Query answering using document context
  - Internet search using DuckDuckGo
- Handles empty or invalid LLM responses using fallback logic
- Provides a Streamlit UI with a FastAPI backend

---

## Tech Stack

- Python
- FastAPI
- Streamlit
- LangGraph
- LangChain
- Groq (LLaMA 3.1 models)
- Google Gemini (preview models)
- DuckDuckGo Search

---

## Setup and Run

### 1. Install dependencies
pip install -r requirements.txt

### 2. Configure environment variables
Create a .env file (do not commit it):

GROQ_API_KEY=your_groq_api_key
GOOGLE_API_KEY=your_google_api_key

### 3. Start the backend
uvicorn app:app --reload

### 4. Start the UI
python -m streamlit run ui/streamlit_app.py

---

## Usage

- Provide a document for summarization (optional)
- Ask a query related to the document (optional)
- Provide an internet query for external information (optional)

The manager agent automatically determines which agents to execute based on the inputs provided.

---

## Notes

- The system avoids crashes due to LLM failures
- Internet results may be empty if no reliable sources are found
- The architecture allows easy replacement of LLM providers

---

## License

MIT
