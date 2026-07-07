import os
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    # In a real scenario, we might want to raise an error or log a warning
    # For this agent, we'll assume it's provided via environment variable
    pass

def get_openai_api_key():
    return OPENAI_API_KEY
