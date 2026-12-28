from src.poker_metrics.preflop_metrics import METRICS, calculate_preflop_metrics


def test_metric_names_are_available():
    assert set(METRICS) == {"RFI", "VPIP", "PFR", "LIMP", "3-BET", "FOLD_TO_3BET"}


def test_unvalidated_actions_and_flags_never_produce_a_metric():
    results = calculate_preflop_metrics([{"actions": ["p1 raise"], "vpip": True}])
    assert all(result.percentage is None for result in results)
    assert all(result.denominator is None and result.opportunities is None for result in results)
