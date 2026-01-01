from typing import TypedDict, Dict, Any, List

from typing import TypedDict, Dict, Any, List, Optional

class AgentState(TypedDict, total=False):
    user_input: Dict[str, Any]
    selected_agents: List[str]
    decision_reason: str

    agent1_result: Optional[Dict[str, Any]]
    agent2_result: Optional[Dict[str, Any]]
    agent3_result: Optional[Dict[str, Any]]

    responses: Dict[str, Any]
