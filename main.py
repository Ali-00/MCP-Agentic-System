from app.core.mcp import create_mcp_message
from app.agents.intent_parser import intent_parser_agent
from app.core.router import run_agents
from app.coordinator.coordinator import coordinator_agent

def main():
    session_id = "session_001"

    user_msg = create_mcp_message(
        msg_type="query",
        source="user",
        context={"session": session_id},
        payload={
            "query": "I want to stay in Paris for 3 nights and visit the Louvre. Also check weather."
        }
    )

    task_msg = intent_parser_agent(user_msg)
    agent_responses = run_agents(task_msg)
    final_msg = coordinator_agent(agent_responses, session_id)

    print("\nFINAL RESPONSE:\n")
    print(final_msg.model_dump_json(indent=2))

if __name__ == "__main__":
    main()
