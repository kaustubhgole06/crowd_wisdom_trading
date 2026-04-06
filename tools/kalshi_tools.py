import requests
from loguru import logger

KALSHI_API = "https://trading-api.kalshi.com/trade-api/v2"

def get_kalshi_markets(limit=10):
    """Fetch active markets from Kalshi."""
    logger.info(f"Fetching top {limit} Kalshi markets...")
    
    try:
        response = requests.get(
            f"{KALSHI_API}/markets",
            params={"limit": limit, "status": "open"},
            timeout=10
        )
        response.raise_for_status()
        data = response.json()
        markets = data.get("markets", [])
        logger.info(f"Found {len(markets)} Kalshi markets")
        return markets
    except Exception as e:
        logger.error(f"Error fetching Kalshi markets: {e}")
        return []

def get_kalshi_market_history(ticker):
    """Get trade history for a specific Kalshi market."""
    logger.info(f"Fetching history for {ticker}...")
    
    try:
        response = requests.get(
            f"{KALSHI_API}/markets/{ticker}/trades",
            params={"limit": 50},
            timeout=10
        )
        response.raise_for_status()
        data = response.json()
        return data.get("trades", [])
    except Exception as e:
        logger.error(f"Error fetching market history: {e}")
        return []