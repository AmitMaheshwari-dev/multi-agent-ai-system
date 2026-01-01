import json
from utils import safe_json_parse
from llm import gemini_llm

def query_agent(state):
    ui = state["user_input"]
    if "query" not in ui or "document" not in ui:
        return state

    llm = gemini_llm()
    prompt = f"""
Answer ONLY from the document.

Document:
{ui["document"]}

Query:
{ui["query"]}

Return JSON:
{{
  "query": "{ui["query"]}",
  "response": "answer"
}}
"""

    response = llm.invoke(prompt)
    data = safe_json_parse(response.content)

    return {
    "agent2_result": {
        "status": 200,
        "data": data
    }
}
