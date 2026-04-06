from tools.kalshi_tools import get_kalshi_markets

markets = get_kalshi_markets(limit=3)
for m in markets:
    print(m.get("title"), "-", m.get("ticker"))