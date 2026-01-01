import json
from llm import groq_llm
from utils import safe_json_parse

def document_agent(state):
    doc = state["user_input"].get("document")
    if not doc:
        return state

    llm = groq_llm()
    prompt = f"""
Summarize and extract keywords.

Return JSON:
{{
  "document_summary": "...",
  "keywords": ["k1","k2"]
}}

Document:
{doc}
"""

    response = llm.invoke(prompt)
    #data = json.loads(response.content)
    data = safe_json_parse(response.content)

    return {
    "agent1_result": {
        "status": 200,
        "data": data
    }
}
