from src.dataset_connection.viewer_api import ViewerApi


def test_remote_client_uses_configured_timeout():
    api = ViewerApi()
    assert api.config.request_timeout >= 1
