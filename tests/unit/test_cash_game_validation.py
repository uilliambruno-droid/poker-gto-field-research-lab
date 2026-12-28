from src.validation.eligibility import is_unambiguous_cash_game


def test_accepts_explicit_cash_game():
    assert is_unambiguous_cash_game({"game_type": "cash"})


def test_rejects_unknown_tournament():
    assert not is_unambiguous_cash_game({"game_type": "tournament"})
