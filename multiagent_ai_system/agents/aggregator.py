def aggregator_agent(state):
    responses = {}

    if "agent1_result" in state:
        responses["Agent1"] = state["agent1_result"]

    if "agent2_result" in state:
        responses["Agent2"] = state["agent2_result"]

    if "agent3_result" in state:
        responses["Agent3"] = state["agent3_result"]

    return {
        "responses": responses
    }
