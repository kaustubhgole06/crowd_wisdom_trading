import requests
from loguru import logger

POLYMARKET_API = "https://gamma-api.polymarket.com"
CLOB_API = "https://clob.polymarket.com"

def get_top_markets(limit=10):
    """Fetch most active markets on Polymarket."""
    logger.info(f"Fetching top {limit} markets from Polymarket...")
    
    try:
        url = f"{POLYMARKET_API}/markets"
        response = requests.get(url, params={
            "limit": limit,
            "active": "true",
            "order": "volume24hr",
            "ascending": "false"
        }, timeout=10)
        response.raise_for_status()
        data = response.json()
        logger.info(f"Found {len(data)} markets")
        return data
    except Exception as e:
        logger.error(f"Error fetching markets: {e}")
        return []

def get_market_trades(condition_id):
    """Get recent trades for a specific market."""
    logger.info(f"Fetching trades for market {condition_id[:10]}...")
    
    try:
        url = f"{CLOB_API}/trades"
        response = requests.get(url, params={
            "market": condition_id,
            "limit": 50
        }, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data
    except Exception as e:
        logger.error(f"Error fetching trades: {e}")
        return []