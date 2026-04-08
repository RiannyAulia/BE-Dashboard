from datetime import datetime
import pytz

from database.chat_repository import ChatRepository

WITA = pytz.timezone("Asia/Makassar")


class ChartService:

    @staticmethod
    def build():
        now_wita = datetime.now(WITA)
        start_today_wita = now_wita.replace(
            hour=0, minute=0, second=0, microsecond=0
        )

        start_utc = start_today_wita.astimezone(pytz.utc)
        end_utc = now_wita.astimezone(pytz.utc)

        total_chat_today = ChatRepository.messages_col().count_documents({
            "createdAt": {"$gte": start_utc, "$lt": end_utc}
        })

        pipeline = [
            {"$match": {"createdAt": {"$gte": start_utc, "$lt": end_utc}}},
            {
                "$group": {
                    "_id": "$conversationId",
                    "count": {"$sum": 1}
                }
            }
        ]

        return {
            "total_chat_today": total_chat_today
        }
