from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from config import get_env

def groq_llm():
    return ChatGroq(
        model="llama-3.1-8b-instant",
        api_key=get_env("GROQ_API_KEY"),
        temperature=0
    )

def gemini_llm():
    return ChatGoogleGenerativeAI(
        model="gemini-3-flash-preview",
        api_key=get_env("GEMINI_API_KEY"),
        temperature=0
    )
