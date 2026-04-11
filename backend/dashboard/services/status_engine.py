from datetime import datetime, timedelta

import pytz

from backend.dashboard.config.runtime import MAX_CONVERSATION_AGE_DAYS
from backend.dashboard.services.similarity_engine import is_acknowledgement
from backend.dashboard.services.time_utils import to_utc_aware

UTC = pytz.utc


def determine_status(conversation, last_message):
    if conversation.get("status") == "Done":
        return "IGNORE"

    created_at = last_message.get("createdAt")
    if created_at:
        now_utc = datetime.now(UTC)
        created_at_utc = to_utc_aware(created_at)

        if created_at_utc < now_utc - timedelta(days=MAX_CONVERSATION_AGE_DAYS):
            return "IGNORE"

    sender_role = last_message.get("sender", {}).get("role")
    text = last_message.get("content", {}).get("text", "")

    if sender_role == "GUESTPRO TEAM":
        return "ACTIVE"

    if sender_role == "PROPERTY TEAM":
        if is_acknowledgement(text):
            return "IGNORE"

        return "WAITING"

    return "IGNORE"
