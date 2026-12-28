from src.validation.errors import DataState


def test_available_state():
    assert DataState.AVAILABLE.value == "DISPONÍVEL"
