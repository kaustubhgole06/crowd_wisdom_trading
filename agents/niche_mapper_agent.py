from agents.base_agent import run_agent
from loguru import logger

SYSTEM_PROMPT = """You are a prediction market analyst. 
Given a list of prediction markets, categorize each one into a niche.

Available niches:
- NBA (basketball games)
- NFL (american football)
- Politics (elections, government, policy)
- Geopolitics (wars, international relations)
- Crypto (bitcoin, ethereum, crypto prices)
- Weather (temperature, natural disasters)
- Finance (stocks, economy, interest rates)
- Entertainment (movies, tv, celebrities)
- Science (space, medicine, technology)

Return a JSON list like this:
[
  {"market": "Will Trump win?", "niche": "Politics", "confidence": 0.95},
  {"market": "Lakers vs Bulls", "niche": "NBA", "confidence": 0.99}
]

Return ONLY the JSON, nothing else."""

def map_markets_to_niches(markets: list) -> str:
    logger.info(f"Mapping {len(markets)} markets to niches...")
    
    # Format markets into a simple list for the AI
    market_list = "\n".join([
        f"- {m.get('question', m.get('title', 'Unknown'))}"
        for m in markets
    ])
    
    result = run_agent(
        system_prompt=SYSTEM_PROMPT,
        user_message=f"Categorize these prediction markets:\n{market_list}",
        tools=[],
        tool_registry={}
    )
    
    return result