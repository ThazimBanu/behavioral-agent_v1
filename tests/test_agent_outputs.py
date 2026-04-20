import numpy as np
from agent.agent import BehavioralAgent

def test_high_anomaly_ato():
    agent = BehavioralAgent()

    event = {
        "amount": 4800.0,
        "merchant_mcc": 5732,
        "timestamp": "2025-01-01T03:14:00Z",
        "geo_country": "US",
        "channel": "MOBILE",
        "device_id": "new-device-123",
        "hour_of_day": 3
    }

    user_emb = np.array([[0.1, 0.2, 0.3, 0.4]])
    user_profile = {
        "max_amount_36m": 600.0,
        "known_devices": ["iphone-1"],
        "countries_seen": ["US"],
        "night_activity": False
    }

    result = agent.score(event, user_emb, user_profile)

    assert result["anomaly_score"] > 0.6
    assert "AMOUNT_ANOMALY" in result["triggered_signals"]
    assert result["category"] in ("ATO", "BEHAVIORAL_ANOMALY")
