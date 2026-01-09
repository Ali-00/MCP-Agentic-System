from app.agents.flight_agent import flight_agent
from app.agents.hotel_agent import hotel_agent
from app.agents.tour_agent import tour_agent
from app.agents.weather_agent import weather_agent

AGENT_MAP = {
    "flight_search": flight_agent,
    "hotel_search": hotel_agent,
    "tour_search": tour_agent,
    "weather_check": weather_agent,
}

def run_agents(task_msg):
    responses = []

    for task in task_msg.payload.get("tasks", []):
        agent_fn = AGENT_MAP.get(task["task_type"])
        if agent_fn:
            responses.append(agent_fn(task_msg))
    print("Response : ", responses)
    return responses
