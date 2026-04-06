from dotenv import load_dotenv
import os

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
APIFY_TOKEN = os.getenv("APIFY_TOKEN")

OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
MODEL = "openrouter/auto"