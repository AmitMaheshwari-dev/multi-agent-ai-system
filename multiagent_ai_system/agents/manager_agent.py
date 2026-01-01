import json
from utils import safe_json_parse
from llm import groq_llm

def manager_agent(state):
    llm = groq_llm()

    prompt = f""" ... """

    response = llm.invoke(prompt)
    parsed = safe_json_parse(response.content)

    if not parsed:
        # LLM failed to return usable JSON, fallback to rule-based routing
        user_input = state.get("user_input", {})
        selected_agents = []

        if "document" in user_input:
            selected_agents.append("Agent1")
        if "document" in user_input and "query" in user_input:
            selected_agents.append("Agent2")
        if "internet" in user_input:
            selected_agents.append("Agent3")

        return {
            "selected_agents": selected_agents,
            "decision_reason": "Fallback routing applied due to empty or invalid LLM response."
        }

