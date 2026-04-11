from datetime import datetime

import pytz

from backend.dashboard.config.runtime import APP_TIME_ZONE
from backend.dashboard.database.chat_repository import ChatRepository
from backend.dashboard.services.status_engine import determine_status
from backend.dashboard.services.time_utils import to_utc_aware
from backend.dashboard.services.waiting_time import calculate_waiting_hours

WITA = pytz.timezone(APP_TIME_ZONE)


class WaitingTableService:
    @staticmethod
    def build():
        now_wita = datetime.now(WITA)
        now_utc = to_utc_aware(now_wita)

        conversation_ids = ChatRepository.get_open_conversation_ids()
        if not conversation_ids:
            return []

        conversations = ChatRepository.get_conversations_by_ids(conversation_ids)
        last_messages = ChatRepository.get_last_messages(conversation_ids)

        rows = []

        for conv in conversations:
            last = last_messages.get(conv["_id"])
            if not last:
                continue

            status = determine_status(conv, last)
            if status != "WAITING":
                continue

            waiting_hours = calculate_waiting_hours(last["createdAt"], now_utc)
            rows.append(
                {
                    "conversation_id": str(conv["_id"]),
                    "property_name": conv.get("groupName"),
                    "type_question": conv.get("type") or "GENERAL",
                    "waiting_hours": waiting_hours,
                }
            )

        rows.sort(key=lambda x: x["waiting_hours"], reverse=True)
        return rows[:15]
