from typing import Dict, Any
import yaml
from pathlib import Path


class Raddrules:
    def __init__(self, path: str = "config/radd_rules.yaml"):
        self._raw = yaml.safe_load(Path(path).read_text())

    @property
    def similarity_thresholds(self) -> Dict[str, float]:
        return self._raw["similarity_thresholds"]

    @property
    def amount_multiplier_threshold(self) -> float:
        return float(self._raw["amount_multiplier_threshold"])

    @property
    def signals_config(self) -> Dict[str, bool]:
        return self._raw["signals"]


def compute_signals(
    event: Dict[str, Any],
    user_profile: Dict[str, Any],
    similarity: float,
    rules: Raddrules,
) -> Dict[str, bool]:
    signals = {}

    max_amount = float(user_profile.get("max_amount_36m", 0.0))
    amount = float(event.get("amount", 0.0))
    signals["AMOUNT_ANOMALY"] = amount > max_amount * rules.amount_multiplier_threshold

    signals["NEW_DEVICE"] = (
        rules.signals_config.get("new_device", True)
        and event.get("device_id") not in user_profile.get("known_devices", [])
    )

    signals["GEO_ANOMALY"] = (
        rules.signals_config.get("geo_change", True)
        and event.get("geo_country") not in user_profile.get("countries_seen", [])
    )

    hour = int(event.get("hour_of_day", 0))
    signals["TIME_ANOMALY"] = (
        rules.signals_config.get("night_time", True)
        and (hour < 6 or hour > 23)
        and not user_profile.get("night_activity", False)
    )

    signals["BEHAVIORAL_SIMILARITY_LOW"] = (
        similarity < rules.similarity_thresholds["high_risk"]
    )

    return {k: v for k, v in signals.items() if v}
