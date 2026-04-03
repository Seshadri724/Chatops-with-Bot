import os
import logging
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configuration Variables
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
ALLOWED_CHAT_IDS = [int(id.strip()) for id in os.getenv("ALLOWED_CHAT_IDS", "").split(",") if id.strip()]
K8S_NAMESPACE = os.getenv("K8S_NAMESPACE", "default")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=getattr(logging, LOG_LEVEL, logging.INFO)
)

logger = logging.getLogger("ChatOpsBot")

def validate_config():
    """Validates that all necessary configuration is present."""
    if not TELEGRAM_TOKEN:
        logger.error("TELEGRAM_TOKEN is not set in environment variables.")
        return False
    if not ALLOWED_CHAT_IDS:
        logger.warning("ALLOWED_CHAT_IDS is empty. No one will be able to use the bot.")
    return True
