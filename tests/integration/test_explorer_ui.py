from pathlib import Path

from streamlit.testing.v1 import AppTest

from src.dataset_connection.viewer_api import ViewerApi, ViewerApiError, ViewerResult


def test_loads_remote_rows_and_preserves_last_batch_on_failure(monkeypatch):
    monkeypatch.setattr(
        ViewerApi, "metadata",
        lambda self: ViewerResult({"sha": "abc", "cardData": {"license": "cc-by-4.0"}}, "https://example.test/metadata"),
    )
    monkeypatch.setattr(
        ViewerApi, "splits",
        lambda self: ViewerResult({"splits": [{"config": "default", "split": "train"}]}, "https://example.test/splits"),
    )
    monkeypatch.setattr(
        ViewerApi, "first_rows",
        lambda self, **kwargs: ViewerResult(
            {"rows": [
                {"row_idx": 0, "row": {"variant": "NT", "source_type": "phh", "players": ["a", "b"], "actions": None}, "truncated_cells": []},
                {"row_idx": 1, "row": {"variant": None, "source_type": "phh", "players": []}, "truncated_cells": ["actions"]},
            ]},
            "https://example.test/rows",
        ),
    )
    path = Path(__file__).resolve().parents[2] / "src" / "interface" / "app.py"
    app = AppTest.from_file(str(path)).run(timeout=30)
    app.button[0].click().run(timeout=30)
    app.button[1].click().run(timeout=30)
    assert not app.exception
    assert len(app.session_state["explorer_batch"]["data"]["rows"]) == 2
    assert any("células truncadas" in warning.value for warning in app.warning)
    assert any("sem denominadores validados" in text.value for text in app.markdown)

    def fail(self, **kwargs):
        raise ViewerApiError("Fonte indisponível")

    monkeypatch.setattr(ViewerApi, "first_rows", fail)
    app.button[1].click().run(timeout=30)
    assert not app.exception
    assert any("Fonte indisponível" in error.value for error in app.error)
    assert len(app.session_state["explorer_batch"]["data"]["rows"]) == 2
