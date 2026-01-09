from app.core.mcp import create_mcp_message

def coordinator_agent(agent_responses, session_id):
    aggregated = {}

    for msg in agent_responses:
        print("Msg payload: ",msg.payload)
        aggregated.update(msg.payload)

    return create_mcp_message(
        msg_type="response",
        source="coordinator",
        context={"session": session_id},
        payload={"final_plan": aggregated}
    )
