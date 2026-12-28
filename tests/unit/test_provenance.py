from src.dataset_connection.provenance import build_provenance


def test_missing_license_and_version_remain_explicit():
    provenance = build_provenance("takara-ai/poker_hands", None, None, {}, 42)
    assert provenance.version is None
    assert provenance.license is None
