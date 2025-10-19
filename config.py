import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
SAFE_MODE = os.getenv("SAFE_MODE", "True") == "True"