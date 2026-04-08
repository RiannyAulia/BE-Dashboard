from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

ACK_MESSAGES = [
    "ok", "oke", "thanks", "thank you",
    "makasih", "terima kasih", "siap", "baik", "Sudah Suksma", "Terimahkasi 🙏", "🙏", "okee", "makasih", "suksma","mewali", "suksma", "matur suksma",
    "suksma nggih", "suksma 🙏",  "oke suksma", "ok suksma",  "oke makasih", "ok makasih","siap terima kasih", "thanks", "thank you", "thankyou", "thx",
]

ACK_EMBEDDINGS = model.encode(ACK_MESSAGES, convert_to_tensor=True)

def is_acknowledgement(text: str, threshold: float = 0.75) -> bool:
    if not text or len(text.strip()) < 2:
        return True

    emb = model.encode(text, convert_to_tensor=True)
    score = util.cos_sim(emb, ACK_EMBEDDINGS).max().item()
    return score >= threshold





















# from sentence_transformers import SentenceTransformer, util

# model = SentenceTransformer("all-MiniLM-L6-v2")

# ACK_MESSAGES = [
#     "ok",
#     "oke",
#     "thanks",
#     "thank you",
#     "makasih",
#     "terima kasih",
#     "siap",
#     "baik"
# ]

# ACK_EMBEDDINGS = model.encode(
#     ACK_MESSAGES,
#     convert_to_tensor=True
# )


# def is_acknowledgement(text: str, threshold: float = 0.65) -> bool:
#     """
#     Deteksi apakah message termasuk acknowledgement.
#     Menggunakan kombinasi rule-based dan semantic similarity.
#     """

#     if not text:
#         return True

#     text_clean = text.lower().strip()

#     for ack in ACK_MESSAGES:
#         if ack in text_clean:
#             return True

#     if len(text_clean.split()) <= 2:
#         return True
#     try:
#         emb = model.encode(text_clean, convert_to_tensor=True)
#         score = util.cos_sim(emb, ACK_EMBEDDINGS).max().item()

#         return score >= threshold

#     except Exception as e:
#         print("[ACK ERROR]", e)
#         return False
