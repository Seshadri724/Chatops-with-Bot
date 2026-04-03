from telegram.ext import filters
from config import ALLOWED_CHAT_IDS, logger

# Filter for authorized chat IDs
AUTHORIZED_FILTER = filters.Chat(chat_id=ALLOWED_CHAT_IDS)

def is_authorized(chat_id: int) -> bool:
    """Check if a chat_id is in the authorized list."""
    authorized = chat_id in ALLOWED_CHAT_IDS
    if not authorized:
        logger.warning(f"Unauthorized access attempt from Chat ID: {chat_id}")
    return authorized
