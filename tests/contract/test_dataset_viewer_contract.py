import httpx
import pytest

from src.config import Config
from src.dataset_connection.viewer_api import ViewerApi, ViewerApiError


def test_batch_length_is_capped():
    api = ViewerApi()
    assert api.config.batch_limit <= 100


def test_rows_use_pagination_and_configured_timeout(monkeypatch):
    seen = []

    def get(url, timeout):
        seen.append((httpx.URL(url), timeout))
        return httpx.Response(
            200,
            json={"rows": [{"row_idx": 7, "row": {"variant": "X"}, "truncated_cells": []}]},
            request=httpx.Request("GET", url),
        )

    monkeypatch.setattr(httpx, "get", get)
    api = ViewerApi(Config(request_timeout=9))
    result = api.first_rows(split="test", config_name="other", offset=7, length=1)
    assert result.data["rows"][0]["row_idx"] == 7
    assert seen[0][0].path == "/rows"
    assert dict(seen[0][0].params) == {
        "dataset": "takara-ai/poker_hands", "config": "other",
        "split": "test", "offset": "7", "length": "1",
    }
    assert seen[0][1] == 9


def test_failed_request_never_returns_previous_success(monkeypatch):
    def get(url, timeout):
        if "/splits" in url:
            return httpx.Response(200, json={"splits": []}, request=httpx.Request("GET", url))
        return httpx.Response(503, request=httpx.Request("GET", url))

    monkeypatch.setattr(httpx, "get", get)
    api = ViewerApi()
    api.splits()
    with pytest.raises(ViewerApiError, match="503"):
        api.first_rows(length=1)


@pytest.mark.parametrize("offset,length", [(-1, 1), (0, 0), (0, 101)])
def test_invalid_batch_parameters_are_rejected(offset, length):
    with pytest.raises(ValueError):
        ViewerApi().first_rows(offset=offset, length=length)


def test_malformed_rows_are_rejected(monkeypatch):
    def get(url, timeout):
        return httpx.Response(200, json={"rows": [{"row": {}}]}, request=httpx.Request("GET", url))

    monkeypatch.setattr(httpx, "get", get)
    with pytest.raises(ViewerApiError, match="malformados"):
        ViewerApi().first_rows(length=1)
