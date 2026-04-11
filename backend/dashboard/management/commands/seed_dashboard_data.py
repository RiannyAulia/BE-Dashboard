import random
from datetime import datetime, timedelta

import pytz
from django.core.management.base import BaseCommand

from backend.dashboard.config.runtime import APP_TIME_ZONE
from backend.dashboard.database.chat_repository import ChatRepository

WITA = pytz.timezone(APP_TIME_ZONE)
UTC = pytz.utc

PROPERTY_NAMES = [
    "Villa Ubud Asri",
    "Bali Sunset Hotel",
    "Nusa Dua Lagoon",
    "Kuta Beach Inn",
    "Seminyak Residence",
    "Canggu Wave Stay",
    "Sanur Garden Suites",
    "Jimbaran Bay Lodge",
    "Uluwatu Cliff Retreat",
    "Legian City Hotel",
]

QUESTION_TYPES = [
    "GENERAL",
    "BOOKING",
    "PAYMENT",
    "COMPLAINT",
    "TECHNICAL",
]

CS_MESSAGES = [
    "Halo, kami bantu cek kendalanya ya.",
    "Terima kasih, tim kami sedang menindaklanjuti.",
    "Mohon dibantu kirim detail tambahan.",
    "Baik, kami proses sekarang.",
    "Update sudah kami teruskan ke tim terkait.",
]

PROPERTY_MESSAGES = [
    "Mohon dibantu cek booking yang belum masuk.",
    "Pembayaran tamu belum terkonfirmasi.",
    "Ada kendala sinkronisasi channel manager.",
    "Room allotment tidak berubah di dashboard.",
    "Bisa bantu follow up issue ini hari ini?",
]

ACK_MESSAGES = [
    "ok",
    "oke",
    "thanks",
    "terima kasih",
    "siap",
    "matur suksma",
]


class Command(BaseCommand):
    help = "Seed sample conversations and messages for dashboard demo/testing"

    def add_arguments(self, parser):
        parser.add_argument(
            "--conversations",
            type=int,
            default=50,
            help="Jumlah conversation yang akan dibuat (default: 50)",
        )
        parser.add_argument(
            "--max-messages",
            type=int,
            default=8,
            help="Jumlah pesan maksimum per conversation (default: 8)",
        )
        parser.add_argument(
            "--days",
            type=int,
            default=7,
            help="Rentang hari data ke belakang (default: 7)",
        )
        parser.add_argument(
            "--reset",
            action="store_true",
            help="Hapus data conversations/messages sebelum seeding",
        )
        parser.add_argument(
            "--seed",
            type=int,
            default=42,
            help="Random seed agar hasil reproducible (default: 42)",
        )

    def handle(self, *args, **options):
        random.seed(options["seed"])

        conversations_col = ChatRepository.conversations_col()
        messages_col = ChatRepository.messages_col()

        if options["reset"]:
            conv_res = conversations_col.delete_many({})
            msg_res = messages_col.delete_many({})
            self.stdout.write(
                self.style.WARNING(
                    f"Reset selesai: conversations={conv_res.deleted_count}, messages={msg_res.deleted_count}"
                )
            )

        total_conv = max(1, options["conversations"])
        max_messages = max(2, options["max_messages"])
        days = max(1, options["days"])

        now_wita = datetime.now(WITA)
        inserted_messages = 0

        for idx in range(total_conv):
            status = random.choices(["Open", "Done"], weights=[0.7, 0.3], k=1)[0]
            group_name = random.choice(PROPERTY_NAMES)
            question_type = random.choice(QUESTION_TYPES)

            start_offset_days = random.randint(0, days)
            start_offset_hours = random.randint(0, 23)
            conv_start_wita = now_wita - timedelta(days=start_offset_days, hours=start_offset_hours)

            conversation_doc = {
                "groupName": group_name,
                "type": question_type,
                "status": status,
            }

            if status == "Done":
                closed_at_wita = conv_start_wita + timedelta(hours=random.randint(1, 48))
                if closed_at_wita > now_wita:
                    closed_at_wita = now_wita - timedelta(minutes=random.randint(5, 120))
                conversation_doc["closedAt"] = closed_at_wita.astimezone(UTC)

            conv_insert = conversations_col.insert_one(conversation_doc)
            conversation_id = conv_insert.inserted_id

            msg_count = random.randint(2, max_messages)
            message_time_wita = conv_start_wita
            for msg_idx in range(msg_count):
                sender_role = "PROPERTY TEAM" if msg_idx % 2 == 0 else "GUESTPRO TEAM"

                if msg_idx == msg_count - 1 and random.random() < 0.2:
                    text = random.choice(ACK_MESSAGES)
                    sender_role = "PROPERTY TEAM"
                else:
                    text = random.choice(PROPERTY_MESSAGES if sender_role == "PROPERTY TEAM" else CS_MESSAGES)

                message_time_wita += timedelta(minutes=random.randint(8, 240))
                if message_time_wita > now_wita:
                    message_time_wita = now_wita - timedelta(minutes=random.randint(1, 30))

                msg_doc = {
                    "conversationId": conversation_id,
                    "createdAt": message_time_wita.astimezone(UTC),
                    "sender": {"role": sender_role},
                    "content": {"text": text},
                }
                messages_col.insert_one(msg_doc)
                inserted_messages += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeding selesai: conversations={total_conv}, messages={inserted_messages}, days={days}"
            )
        )
