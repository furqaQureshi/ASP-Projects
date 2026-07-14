import os
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")

def get_openai_api_key():
    return OPENAI_API_KEY

def get_openai_base_url():
    return OPENAI_BASE_URL
