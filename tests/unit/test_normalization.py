from src.normalization.record_normalizer import normalize_record


def test_normalize_observed_fields():
    result = normalize_record({"variant": "NLHE", "game_type": "cash", "num_players": 6})
    assert result["variant"] == "NLHE"
    assert result["players"] == 6
