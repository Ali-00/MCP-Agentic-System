from app.core.mcp import create_mcp_message

def flight_agent(task_msg):
    flights = [
        {"from": "NYC", "to": "Paris", "price": 550},
        {"from": "NYC", "to": "Paris", "price": 620}
    ]

    return create_mcp_message(
        msg_type="response",
        source="flight_agent",
        context=task_msg.context,
        payload={"flights": flights}
    )
