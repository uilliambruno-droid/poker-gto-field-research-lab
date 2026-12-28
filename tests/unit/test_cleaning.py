from src.cleaning.data_cleaner import classify_value


def test_classify_null():
    assert classify_value(None)[0] == "NULO"


def test_classify_unknown():
    assert classify_value("  ")[0] == "DESCONHECIDO"
