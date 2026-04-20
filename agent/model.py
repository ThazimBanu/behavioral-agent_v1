from typing import Dict, Any
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity


def encode_transaction(event: Dict[str, Any]) -> np.ndarray:
    """
    Simple feature encoder for demo purposes.
    In production, replace with a learned embedding model.
    """
    amount = float(event.get("amount", 0.0))
    hour = int(event.get("hour_of_day", 0))
    mcc = int(event.get("merchant_mcc", 0)) % 1000
    country_hash = hash(event.get("geo_country", "US")) % 1000

    vec = np.array([amount, hour, mcc, country_hash], dtype=float)
    norm = np.linalg.norm(vec) or 1.0
    return (vec / norm).reshape(1, -1)


def cosine_sim(user_embedding: np.ndarray, tx_embedding: np.ndarray) -> float:
    return float(cosine_similarity(user_embedding, tx_embedding)[0][0])
