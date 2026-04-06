from tools.polymarket_tools import get_top_markets

markets = get_top_markets(limit=3)
for m in markets:
    print(m.get("question"), "-", m.get("volume24hr"))