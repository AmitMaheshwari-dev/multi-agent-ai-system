from duckduckgo_search import DDGS
from llm import gemini_llm
from utils import safe_json_parse

def internet_agent(state):
    user_input = state.get("user_input", {})
    query = user_input.get("internet")

    if not query:
        return {}

    # ---- DuckDuckGo Search ----
    search_text = ""
    try:
        with DDGS() as ddgs:
            results = ddgs.text(query, max_results=5)
            search_text = "\n".join(
                r.get("body", "") for r in results if r.get("body")
            )
    except Exception as e:
        search_text = "No internet results could be fetched."

    if not search_text.strip():
        search_text = "No relevant internet results found."

    # ---- Gemini LLM ----
    llm = gemini_llm()
    prompt = f"""
You are an internet-connected agent.

Using ONLY the information below, answer the query.

Internet Data:
{search_text}

Query:
{query}

Return ONLY raw JSON:
{{
  "query": "{query}",
  "response": "answer",
  "source": "duckduckgo"
}}
"""

    response = llm.invoke(prompt)
    data = safe_json_parse(response.content)

    return {
        "agent3_result": {
            "status": 200,
            "data": data
        }
    }
