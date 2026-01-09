from app.core.mcp import create_mcp_message

def hotel_agent(task_msg):
    hotels = [
        {"name": "Hotel Lutetia", "price_per_night": 350},
        {"name": "Le Meurice", "price_per_night": 420}
    ]

    return create_mcp_message(
        msg_type="response",
        source="hotel_agent",
        context=task_msg.context,
        payload={"hotels": hotels}
    )
