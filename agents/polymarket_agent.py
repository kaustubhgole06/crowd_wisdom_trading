from agents.base_agent import run_agent
from tools.polymarket_tools import get_top_markets, get_market_trades
from loguru import logger

# These describe our tools to the AI so it knows how to use them
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_top_markets",
            "description": "Get the most active prediction markets on Polymarket",
            "parameters": {
                "type": "object",
                "properties": {
                    "limit": {"type": "integer", "description": "How many markets to fetch"}
                },
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_market_trades",
            "description": "Get recent trades for a specific market using its condition_id",
            "parameters": {
                "type": "object",
                "properties": {
                    "condition_id": {"type": "string", "description": "The market condition ID"}
                },
                "required": ["condition_id"]
            }
        }
    }
]

# Maps tool names to actual functions
TOOL_REGISTRY = {
    "get_top_markets": get_top_markets,
    "get_market_trades": get_market_trades
}

SYSTEM_PROMPT = """You are a Polymarket analyst. Your job is to find active prediction markets
and analyze recent trading activity. 

When analyzing traders look for:
- Wallet addresses that appear multiple times (consistent traders)
- Large trade sizes (serious traders)
- Variety of markets they trade in

Return a summary of the top markets and any notable traders you find."""

def find_polymarket_traders():
    logger.info("Starting Polymarket trader search...")
    result = run_agent(
        system_prompt=SYSTEM_PROMPT,
        user_message="Find the top 5 active Polymarket markets and analyze who is trading in them.",
        tools=TOOLS,
        tool_registry=TOOL_REGISTRY
    )
    return result