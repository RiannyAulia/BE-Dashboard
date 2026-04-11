from sentence_transformers import SentenceTransformer, util

_model = None
_ack_embeddings = None

ACK_MESSAGES = [
    "ok", "oke", "thanks", "thank you",
    "makasih", "terima kasih", "siap", "baik", "Sudah Suksma", "Terimahkasi 🙏", "🙏", "okee", "makasih", "suksma", "mewali", "suksma", "matur suksma",
    "suksma nggih", "suksma 🙏", "oke suksma", "ok suksma", "oke makasih", "ok makasih", "siap terima kasih", "thanks", "thank you", "thankyou", "thx",
]


def _ensure_model():
    global _model
    global _ack_embeddings

    if _model is None:
        _model = SentenceTransformer("all-MiniLM-L6-v2")
        _ack_embeddings = _model.encode(ACK_MESSAGES, convert_to_tensor=True)



def is_acknowledgement(text: str, threshold: float = 0.75) -> bool:
    if not text or len(text.strip()) < 2:
        return True

    _ensure_model()

    emb = _model.encode(text, convert_to_tensor=True)
    score = util.cos_sim(emb, _ack_embeddings).max().item()
    return score >= threshold
