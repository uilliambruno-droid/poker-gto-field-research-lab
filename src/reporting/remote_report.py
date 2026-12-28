from src.dataset_connection.viewer_api import ViewerResult


def remote_availability(result: ViewerResult) -> dict:
    return {
        "source_url": result.source_url,
        "available": bool(result.data),
        "observed_keys": sorted(result.data.keys()),
    }
