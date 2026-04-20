from typing import Dict, Any, List
import numpy as np

from .model import encode_transaction, cosine_sim
from .rules import Raddrules, compute_signals


class BehavioralAgent:
    """
    Implements the design contract from the playbook:
    Inputs: transaction event, user embedding, device/session, velocity features, RADD rules
    Outputs: anomaly_score, triggered_signals, category, confidence, explanation
    """

    def __init__(self, rules_path: str = "config/radd_rules.yaml"):
        self.rules = Raddrules(rules_path)

    def score(
        self,
        event: Dict[str, Any],
        user_embedding: np.ndarray,
        user_profile: Dict[str, Any],
    ) -> Dict[str, Any]:
        tx_emb = encode_transaction(event)
        similarity = cosine_sim(user_embedding, tx_emb)

        triggered_signals = list(
            compute_signals(event, user_profile, similarity, self.rules).keys()
        )

        anomaly_score = 1.0 - similarity
        category, confidence = self._classify(anomaly_score, triggered_signals)

        explanation = self._build_explanation(
            event, anomaly_score, category, triggered_signals
        )

        return {
            "anomaly_score": round(anomaly_score, 4),
            "triggered_signals": triggered_signals,
            "category": category,
            "confidence": round(confidence, 3),
            "explanation": explanation,
        }

    def _classify(
        self, anomaly_score: float, signals: List[str]
    ) -> (str, float):
        if anomaly_score > 0.8 and len(signals) >= 3:
            return "ATO", 0.95
        if anomaly_score > 0.6 and len(signals) >= 2:
            return "BEHAVIORAL_ANOMALY", 0.8
        if anomaly_score < 0.3 and not signals:
            return "CLEAN", 0.9
        return "SUSPICIOUS", 0.6

    def _build_explanation(
        self,
        event: Dict[str, Any],
        anomaly_score: float,
        category: str,
        signals: List[str],
    ) -> str:
        base = (
            f"Transaction scored as {category} with anomaly_score={anomaly_score:.2f}. "
        )
        if signals:
            base += "Triggered signals: " + ", ".join(signals) + ". "
        else:
            base += "No anomaly signals triggered. "
        base += (
            f"Amount={event.get('amount')}, country={event.get('geo_country')}, "
            f"hour={event.get('hour_of_day')}."
        )
        return base
