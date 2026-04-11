from datetime import datetime

import pytz

from backend.dashboard.config.runtime import APP_TIME_ZONE
from backend.dashboard.database.chat_repository import ChatRepository

WITA = pytz.timezone(APP_TIME_ZONE)


class ChartService:
    @staticmethod
    def build():
        now_wita = datetime.now(WITA)
        start_today_wita = now_wita.replace(hour=0, minute=0, second=0, microsecond=0)

        start_utc = start_today_wita.astimezone(pytz.utc)
        end_utc = now_wita.astimezone(pytz.utc)

        total_chat_today = ChatRepository.messages_col().count_documents(
            {"createdAt": {"$gte": start_utc, "$lt": end_utc}}
        )

        return {
            "total_chat_today": total_chat_today,
        }
