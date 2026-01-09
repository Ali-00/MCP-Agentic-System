import os
import json
from openai import OpenAI
from app.core.mcp import create_mcp_message

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def intent_parser_agent(user_msg):
    prompt = f"""
Analyze the user request and extract tasks.
Return ONLY JSON in this format:

{{
  "tasks": [
    {{"task_type": "flight_search", "details": "..."}},
    {{"task_type": "hotel_search", "details": "..."}},
    {{"task_type": "tour_search", "details": "..."}},
    {{"task_type": "weather_check", "details": "..."}}
  ]
}}

User request: "{user_msg.payload['query']}"
"""

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    text = response.choices[0].message.content

    try:
        tasks = json.loads(text)
    except Exception:
        tasks = {"tasks": []}

    return create_mcp_message(
        msg_type="task",
        source="intent_parser",
        context=user_msg.context,
        payload=tasks
    )
