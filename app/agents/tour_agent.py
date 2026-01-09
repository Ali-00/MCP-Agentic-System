from app.core.mcp import create_mcp_message

def tour_agent(task_msg):
    tours = [
        {"name": "Louvre Museum", "price": 40},
        {"name": "Eiffel Tower", "price": 50}
    ]

    return create_mcp_message(
        msg_type="response",
        source="tour_agent",
        context=task_msg.context,
        payload={"tours": tours}
    )
