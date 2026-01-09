# MCP-Agentic System

A **Message Context Protocol (MCP)** based agentic system for multi-task query processing using **OpenAI’s latest API**. This project demonstrates how to build modular AI agents that handle different user requests (hotels, flights, tours, weather, etc.) and return structured responses in a standardized format.

---

## Features

- **MCP-based architecture**: Standardized messages for communication between agents.
- **Multiple agents**: Hotel, Flight, Tour, Weather agents for task-specific processing.
- **Coordinator**: Aggregates responses from all agents into a final message.
- **Flexible & modular**: Add new agents without changing existing workflow.
- **Latest OpenAI SDK v1+** compatible.
- **Fully local setup**: No LangChain dependency required.
- **Pydantic v2 compatible**: Standardized message objects with JSON serialization.

---

## Folder Structure

```
mcp-agentic-system/
│
├── app/
│   ├── agents/             # Agent modules (hotel, flight, tour, weather, intent_parser)
│   ├── core/               # MCP message definitions & router
│   └── coordinator/        # Coordinator agent for aggregating responses
│
├── main.py                 # Entry point
├── requirements.txt        # Project dependencies
└── README.md               # Project documentation
```

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/mcp-agentic-system.git
cd mcp-agentic-system
```

2. Create a Python virtual environment:

```bash
python -m venv venv
source venv/Scripts/activate      # Windows
# OR
source venv/bin/activate          # macOS/Linux
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Set your OpenAI API key:

```powershell
setx OPENAI_API_KEY "your_openai_api_key_here"
```

---

## Usage

Run the system:

```bash
python main.py
```

You should see outputs from multiple agents and a **final aggregated response** in JSON format.

---

## How It Works

1. **User Query**: The system receives a user message in MCP format.
2. **Intent Parsing**: `intent_parser_agent` extracts tasks from the query.
3. **Agent Execution**: Each agent (hotel, tour, weather, etc.) receives the **full MCP message**, selects relevant tasks, and generates responses.
4. **Coordinator Aggregation**: The `coordinator_agent` collects all agent responses and produces a final MCP message.
5. **Final Response**: Returned in a standardized JSON format.

---

## Example

**User Query**:

```
"I want to stay in Paris for 3 nights, visit the Louvre, and check the weather."
```

**Final Response**:

```json
{
  "hotels": [
    {"name": "Hotel Lutetia", "price_per_night": 350},
    {"name": "Le Meurice", "price_per_night": 420}
  ],
  "tours": [
    {"name": "Louvre Museum", "price": 40},
    {"name": "Eiffel Tower", "price": 50}
  ],
  "weather": "Paris in April: 12–18°C, mild"
}
```

---

## Dependencies

- Python ≥ 3.10  
- [OpenAI Python SDK v1+](https://pypi.org/project/openai/)  
- [Pydantic v2](https://pydantic.dev/)  

---

## Notes

- Fully modular: add more agents without modifying router or coordinator.  
- MCP messages ensure **standardized communication** between agents.  
- Tested locally using **OpenAI GPT-3.5-turbo**.  

---

## License

MIT License — feel free to use and modify for personal or educational projects.

