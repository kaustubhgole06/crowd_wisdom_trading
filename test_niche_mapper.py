from tools.polymarket_tools import get_top_markets
from agents.niche_mapper_agent import map_markets_to_niches

# Get real markets
markets = get_top_markets(limit=10)

# Map them to niches
result = map_markets_to_niches(markets)
print(result)