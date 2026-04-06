import json
import os
from loguru import logger
from datetime import datetime

FEEDBACK_FILE = "feedback_log.json"

def log_outcome(market: str, niche: str, followed: bool, was_correct: bool):
    """Record whether following a market prediction was correct."""
    logs = _load()
    
    entry = {
        "market": market,
        "niche": niche,
        "followed": followed,
        "was_correct": was_correct,
        "timestamp": datetime.now().isoformat()
    }
    
    if niche not in logs:
        logs[niche] = {"total": 0, "correct": 0, "entries": []}
    
    logs[niche]["total"] += 1
    if was_correct:
        logs[niche]["correct"] += 1
    logs[niche]["entries"].append(entry)
    
    _save(logs)
    accuracy = logs[niche]["correct"] / logs[niche]["total"] * 100
    logger.info(f"Logged outcome for {niche}: accuracy now {accuracy:.1f}%")

def get_best_niches() -> list:
    """Return niches ranked by accuracy."""
    logs = _load()
    
    rankings = []
    for niche, data in logs.items():
        if data["total"] > 0:
            accuracy = data["correct"] / data["total"] * 100
            rankings.append({
                "niche": niche,
                "accuracy": accuracy,
                "total_followed": data["total"]
            })
    
    rankings.sort(key=lambda x: x["accuracy"], reverse=True)
    return rankings

def get_niche_score(niche: str) -> float:
    """Get accuracy score for a specific niche. Returns 0.5 if no data."""
    logs = _load()
    data = logs.get(niche, {})
    total = data.get("total", 0)
    if total == 0:
        return 0.5
    return data.get("correct", 0) / total

def _load():
    if os.path.exists(FEEDBACK_FILE):
        with open(FEEDBACK_FILE) as f:
            return json.load(f)
    return {}

def _save(data):
    with open(FEEDBACK_FILE, "w") as f:
        json.dump(data, f, indent=2)