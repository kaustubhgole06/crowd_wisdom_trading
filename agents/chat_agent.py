from agents.base_agent import run_agent
from rag.vector_store import search_database
from loguru import logger

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "search_database",
            "description": "Search the database for markets and traders matching a query",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "What to search for, e.g. 'NBA markets' or 'politics traders'"
                    },
                    "n_results": {
                        "type": "integer",
                        "description": "How many results to return"
                    }
                },
                "required": ["query"]
            }
        }
    }
]

TOOL_REGISTRY = {
    "search_database": search_database
}

SYSTEM_PROMPT = """You are a prediction market trading advisor.
You have access to a database of active markets on Polymarket, 
categorized by niche (NBA, Politics, Geopolitics, Soccer etc).

Help the user understand:
- Which markets are most active right now
- Which niches have the most volume
- Which markets would be good to follow

Always search the database before answering.
Be specific and mention actual market names and volumes."""

def chat(user_message: str) -> str:
    logger.info(f"User: {user_message}")
    result = run_agent(
        system_prompt=SYSTEM_PROMPT,
        user_message=user_message,
        tools=TOOLS,
        tool_registry=TOOL_REGISTRY
    )
    return result