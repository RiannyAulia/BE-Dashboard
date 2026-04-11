from datetime import datetime

import pytz

from backend.dashboard.database.chat_repository import ChatRepository
from backend.dashboard.config.runtime import APP_TIME_ZONE
from backend.dashboard.services.status_engine import determine_status
from backend.dashboard.services.time_utils import to_utc_aware
from backend.dashboard.services.waiting_time import calculate_waiting_hours

WITA = pytz.timezone(APP_TIME_ZONE)


class KPIService:
    @staticmethod
    def calculate():
        now_wita = datetime.now(WITA)
        now_utc = to_utc_aware(now_wita)

        conversation_ids = ChatRepository.get_open_conversation_ids()

        conversations = ChatRepository.get_conversations_by_ids(conversation_ids)
        last_messages = ChatRepository.get_last_messages(conversation_ids)

        active = 0
        waiting = 0
        waiting_hours = []

        for conv in conversations:
            last = last_messages.get(conv["_id"])
            if not last:
                continue

            status = determine_status(conv, last)

            if status == "ACTIVE":
                active += 1
            elif status == "WAITING":
                waiting += 1
                waiting_hours.append(
                    calculate_waiting_hours(last["createdAt"], now_utc)
                )

        avg_waiting = round(sum(waiting_hours) / len(waiting_hours), 2) if waiting_hours else 0

        start_today_wita = now_wita.replace(hour=0, minute=0, second=0, microsecond=0)
        start_today_utc = to_utc_aware(start_today_wita)

        resolved_today = ChatRepository.get_resolved_today(start_today_utc, now_utc)

        return {
            "active_conversations": active,
            "waiting_conversations": waiting,
            "avg_waiting_time": avg_waiting,
            "resolved_today": resolved_today,
        }
