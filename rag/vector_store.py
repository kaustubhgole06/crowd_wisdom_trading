import chromadb
from loguru import logger
import json

# Create a local database folder called chroma_db
client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_or_create_collection("markets_and_traders")

def save_markets(markets: list, niches: list):
    """Save markets with their niches into the database."""
    logger.info(f"Saving {len(markets)} markets to database...")
    
    try:
        # Parse niches if it's a string
        if isinstance(niches, str):
            # Remove ```json and ``` if present
            clean = niches.replace("```json", "").replace("```", "").strip()
            niche_list = json.loads(clean)
        else:
            niche_list = niches
            
        # Create a lookup dictionary
        niche_lookup = {n["market"]: n["niche"] for n in niche_list}
        
        for market in markets:
            question = market.get("question", market.get("title", "Unknown"))
            niche = niche_lookup.get(question, "Unknown")
            volume = str(market.get("volume24hr", market.get("volume", 0)))
            
            # The text we save and search through
            text = f"Market: {question}. Niche: {niche}. Volume: ${volume}"
            
            collection.upsert(
                ids=[market.get("conditionId", market.get("ticker", question))],
                documents=[text],
                metadatas=[{
                    "question": question,
                    "niche": niche,
                    "volume": volume
                }]
            )
            logger.info(f"Saved: {question[:40]} -> {niche}")
            
        return True
    except Exception as e:
        logger.error(f"Error saving markets: {e}")
        return False

def search_database(query: str, n_results=5) -> list:
    """Search the database for relevant markets."""
    logger.info(f"Searching database for: {query}")
    
    results = collection.query(
        query_texts=[query],
        n_results=n_results
    )
    
    return results["documents"][0] if results["documents"] else []