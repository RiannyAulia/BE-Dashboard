from backend.dashboard.database.mongo import get_db


class ChatRepository:
    @staticmethod
    def conversations_col():
        return get_db().conversations

    @staticmethod
    def messages_col():
        return get_db().messages

    @staticmethod
    def get_today_conversation_ids(start_utc, end_utc):
        pipeline = [
            {
                "$match": {
                    "createdAt": {"$gte": start_utc, "$lt": end_utc}
                }
            },
            {
                "$group": {
                    "_id": "$conversationId"
                }
            }
        ]

        return [
            row["_id"]
            for row in ChatRepository.messages_col().aggregate(pipeline)
        ]

    @staticmethod
    def get_conversations_by_ids(conversation_ids):
        if not conversation_ids:
            return []

        return list(
            ChatRepository.conversations_col().find(
                {"_id": {"$in": conversation_ids}},
                {"_id": 1, "groupName": 1, "type": 1, "status": 1}
            )
        )

    @staticmethod
    def get_last_messages(conversation_ids):
        if not conversation_ids:
            return {}

        pipeline = [
            {"$match": {"conversationId": {"$in": conversation_ids}}},
            {"$sort": {"createdAt": -1}},
            {
                "$group": {
                    "_id": "$conversationId",
                    "last": {"$first": "$$ROOT"}
                }
            }
        ]

        return {
            row["_id"]: row["last"]
            for row in ChatRepository.messages_col().aggregate(pipeline)
        }

    @staticmethod
    def get_resolved_today(start_utc, end_utc):
        return ChatRepository.conversations_col().count_documents({
            "status": "Done",
            "closedAt": {"$gte": start_utc, "$lt": end_utc}
        })

    @staticmethod
    def get_open_conversation_ids():
        return [
            row["_id"]
            for row in ChatRepository.conversations_col().find(
                {"status": {"$ne": "Done"}},
                {"_id": 1}
            )
        ]
