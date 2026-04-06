from tools.polymarket_tools import get_top_markets
from agents.niche_mapper_agent import map_markets_to_niches
from rag.vector_store import save_markets, search_database

# Step 1: Get markets
markets = get_top_markets(limit=10)

# Step 2: Map to niches
niches = map_markets_to_niches(markets)

# Step 3: Save to database
save_markets(markets, niches)

# Step 4: Search the database
print("\n--- Searching for NBA markets ---")
results = search_database("NBA basketball games")
for r in results:
    print(r)