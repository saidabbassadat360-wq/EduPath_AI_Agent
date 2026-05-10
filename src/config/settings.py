import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")
GMAIL_SENDER = os.getenv("GMAIL_SENDER")
GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD")

DEMO_MODE = False

missing_keys = []
if not OPENAI_API_KEY:
    missing_keys.append("OPENAI_API_KEY")
if not YOUTUBE_API_KEY:
    missing_keys.append("YOUTUBE_API_KEY")
if not GMAIL_SENDER:
    missing_keys.append("GMAIL_SENDER")
if not GMAIL_APP_PASSWORD:
    missing_keys.append("GMAIL_APP_PASSWORD")

if missing_keys:
    DEMO_MODE = True
else:
    DEMO_MODE = False
