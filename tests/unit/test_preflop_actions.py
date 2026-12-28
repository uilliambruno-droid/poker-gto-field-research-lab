from src.poker_metrics.preflop_validator import complete_preflop_sequence


def test_incomplete_sequence_is_not_complete():
    assert not complete_preflop_sequence([])
