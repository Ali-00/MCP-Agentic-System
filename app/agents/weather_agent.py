from app.core.mcp import create_mcp_message

def weather_agent(task_msg):
    return create_mcp_message(
        msg_type="response",
        source="weather_agent",
        context=task_msg.context,
        payload={"weather": "Paris in April: 12–18°C, mild"}
    )
