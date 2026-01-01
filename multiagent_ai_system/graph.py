from langgraph.graph import StateGraph, END
from state import AgentState
from agents.manager_agent import manager_agent
from agents.document_agent import document_agent
from agents.query_agent import query_agent
from agents.internet_agent import internet_agent
from agents.aggregator import aggregator_agent

graph = StateGraph(AgentState)

graph.add_node("manager", manager_agent)
graph.add_node("agent1", document_agent)
graph.add_node("agent2", query_agent)
graph.add_node("agent3", internet_agent)
graph.add_node("aggregator", aggregator_agent)
def route(state):
    return state["selected_agents"]

graph.add_conditional_edges(
    "manager",
    route,
    {
        "Agent1": "agent1",
        "Agent2": "agent2",
        "Agent3": "agent3",
    }
)

graph.add_edge("agent1", "aggregator")
graph.add_edge("agent2", "aggregator")
graph.add_edge("agent3", "aggregator")

graph.add_edge("aggregator", END)

graph.set_entry_point("manager")
app_graph = graph.compile()
