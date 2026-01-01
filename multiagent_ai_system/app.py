from fastapi import FastAPI
from graph import app_graph

app = FastAPI(title="AI Agents System")

@app.post("/process")
def process(payload: dict):
    state = {
        "user_input": payload,
        "selected_agents": [],
        "decision_reason": "",
        "responses": {}
    }

    result = app_graph.invoke(state)

    return {
        "manager_agent": {
            "decision": result["decision_reason"],
            "selected_agents": result["selected_agents"]
        },
        "agent_responses": result["responses"]
    }
