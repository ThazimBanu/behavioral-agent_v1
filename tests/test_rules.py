from agent.rules import Raddrules, compute_signals

def test_rules_loading():
    rules = Raddrules()
    assert "high_risk" in rules.similarity_thresholds
    assert rules.amount_multiplier_threshold > 1.0

def test_signal_generation():
    rules = Raddrules()
    event = {
        "amount": 1000.0,
        "geo_country": "BR",
        "device_id": "new-device",
        "hour_of_day": 2
    }
    user_profile = {
        "max_amount_36m": 200.0,
        "known_devices": ["old-device"],
        "countries_seen": ["US"],
        "night_activity": False
    }

    signals = compute_signals(event, user_profile, similarity=0.2, rules=rules)
    assert "AMOUNT_ANOMALY" in signals
    assert "NEW_DEVICE" in signals
    assert "GEO_ANOMALY" in signals
