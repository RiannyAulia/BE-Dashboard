from datetime import datetime
import pytz

from database.chat_repository import ChatRepository
from services.waiting_time import calculate_waiting_hours
from services.time_utils import to_utc_aware
from services.status_engine import determine_status


WITA = pytz.timezone("Asia/Makassar")


class WaitingTableService:

    @staticmethod
    def build():
        now_wita = datetime.now(WITA)
        now_utc = to_utc_aware(now_wita)

        # Ambil semua conversation yang belum Done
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

            # Hanya tampilkan yang WAITING
            if status != "WAITING":
                continue

            waiting_hours = calculate_waiting_hours(
                last["createdAt"],
                now_utc
            )

            rows.append({
                "conversation_id": str(conv["_id"]),
                "property_name": conv.get("groupName"),
                "type_question": conv.get("type") or "GENERAL",
                "waiting_hours": waiting_hours
            })

        # Urutkan dari waiting paling lama
        rows.sort(key=lambda x: x["waiting_hours"], reverse=True)

        # Ambil top 25
        return rows[:15]